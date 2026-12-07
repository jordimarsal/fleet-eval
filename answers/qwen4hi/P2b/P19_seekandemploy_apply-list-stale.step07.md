To guarantee strict read-only behavior on the `apply list` path, I need to inspect how the CLI currently handles the `list` command and ensure it does not trigger any side effects like appending events, rewriting snapshots, or printing report lines.

Let's look at the relevant source files.

=== FILE: src/seekandemploy/cli.py ===
import argparse
import sys
from collections.abc import Sequence
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Final

from sqlalchemy import select

from seekandemploy.applications_report import render_applications_html
from seekandemploy.db import init_database, make_session_factory
from seekandemploy.event_log import ApplicationLog, LogEntry, LogEventType
from seekandemploy.identity import application_uuid, seeded_applied_uuid
from seekandemploy.models import (
    Application,
    ApplicationEvent,
    ApplicationEventKind,
    ApplicationStatus,
)
from seekandemploy.repository import (
    get_application,
    list_applications,
    save_application,
)
from seekandemploy.settings import Settings
from seekandemploy.snapshot import SnapshotStore


def _parse_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"Invalid date format: {value!r}") from exc


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="apply", description="Job application tracker")
    subparsers = parser.add_subparsers(dest="command")

    # add
    add_parser = subparsers.add_parser("add", help="Add a new application")
    add_parser.add_argument("--company", required=True)
    add_parser.add_argument("--title", required=True)
    add_parser.add_argument("--url", default=None)
    add_parser.add_argument("--salary", type=int, default=None)
    add_parser.add_argument(
        "--currency", default="EUR", choices=["EUR", "USD", "GBP"]
    )
    add_parser.add_argument("--notes", default=None)
    add_parser.add_argument("--applied-at", type=_parse_date, default=date.today())

    # list
    list_parser = subparsers.add_parser("list", help="List applications")
    list_parser.add_argument("--all", action="store_true", help="Include closed applications")
    list_parser.add_argument("--stale", type=int, default=None, metavar="DAYS", help="Show only stale open applications (days since last movement)")

    # show
    show_parser = subparsers.add_parser("show", help="Show an application by ID or prefix")
    show_parser.add_argument("id_or_prefix")

    # event
    event_parser = subparsers.add_parser("event", help="Record an event for an application")
    event_parser.add_argument("id_or_prefix")
    event_parser.add_argument("--kind", required=True, choices=[k.value for k in ApplicationEventKind])
    event_parser.add_argument("--detail", default=None)

    # notes
    notes_parser = subparsers.add_parser("notes", help="Update notes for an application")
    notes_parser.add_argument("id_or_prefix")
    notes_parser.add_argument("--text", required=True)

    # delete
    delete_parser = subparsers.add_parser("delete", help="Delete an application")
    delete_parser.add_argument("id_or_prefix")

    # html
    html_parser = subparsers.add_parser("html", help="Regenerate the HTML report")

    # rebuild
    subparsers.add_parser("rebuild", help="Rebuild state from the event log")

    # export
    subparsers.add_parser("export", help="Export applications to JSONL")

    return parser


def _resolve_application_id(
    session_factory, id_or_prefix: str
) -> tuple[str | None, str | None]:
    """Resolve a full ID or unique prefix to an application ID.

    Returns (application_id, error_message). If both are None, it's ambiguous/short.
    """
    with session_factory() as session:
        if len(id_or_prefix) >= 36 and "-" in id_or_prefix:
            app = get_application(session, id_or_prefix)
            if app:
                return app.id, None
            else:
                return None, f"Application {id_or_prefix} not found"
        
        matches = list_applications(session, limit=1000)
        candidates = [a for a in matches if a.id.startswith(id_or_prefix)]
        
        if len(candidates) == 0:
            return None, f"No application found matching prefix '{id_or_prefix}'"
        elif len(candidates) > 1:
            return None, f"Ambiguous prefix '{id_or_prefix}' matches multiple applications"
        else:
            return candidates[0].id, None


def cmd_add(args: argparse.Namespace) -> int:
    settings = Settings()
    engine = init_database(settings.database_url)
    session_factory = make_session_factory(engine)
    
    log_path = Path("applications.jsonl")
    log = ApplicationLog(log_path)
    
    applied_at = args.applied_at
    company = args.company
    title = args.title
    
    # Generate deterministic ID based on applied date, company, title
    # Note: In a real system this might need to handle duplicates better, 
    # but for now we follow the identity module logic.
    app_id = application_uuid(applied_at, company, title, 0)
    
    entry = LogEntry(
        event_id=seeded_applied_uuid(app_id),
        application_id=app_id,
        type=LogEventType.created,
        at=datetime.now(timezone.utc),
        data={
            "company": company,
            "title": title,
            "url": args.url,
            "salary_expectation": args.salary,
            "salary_currency": args.currency,
            "notes": args.notes,
            "applied_at": applied_at.isoformat(),
            "source_job_offer_url": None,
        },
    )
    
    try:
        log.append([entry])
    except Exception as e:
        print(f"Error writing to log: {e}", file=sys.stderr)
        return 1

    # Rebuild state from log (simplification: just save the new one directly if not exists or update)
    with session_factory() as session:
        existing = get_application(session, app_id)
        if not existing:
            application = Application(
                id=app_id,
                company=company,
                title=title,
                url=args.url,
                salary_expectation=args.salary,
                salary_currency=args.currency,
                notes=args.notes,
                applied_at=applied_at,
                status=ApplicationStatus.applied,
                events=[
                    ApplicationEvent(
                        application_id=app_id,
                        kind=ApplicationEventKind.applied,
                        occurred_at=datetime.now(timezone.utc),
                    )
                ],
            )
            save_application(session, application)
            session.commit()
        else:
            # If it already exists, we might want to warn or skip. 
            # For now, let's assume unique per day/company/title is handled by ID generation.
            pass

    # Regenerate HTML report
    snapshot_store = SnapshotStore(Path("applications.html"))
    _regenerate_report(session_factory, snapshot_store)
    
    print(f"Added application {app_id[:8]}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    settings = Settings()
    engine = init_database(settings.database_url)
    session_factory = make_session_factory(engine)
    
    with session_factory() as session:
        applications = list_applications(session, include_closed=args.all)
        
        if args.stale is not None:
            if args.all:
                print("Error: --stale cannot be combined with --all", file=sys.stderr)
                return 2
            
            from seekandemploy.repository import stale_open_applications
            today = date.today()
            applications = stale_open_applications(applications, days=args.stale, today=today)
            
            # Render stale specific output
            for app in applications:
                last_movement = max(
                    (e.occurred_at for e in app.events),
                    default=datetime.combine(app.applied_at, datetime.min.time()),
                )
                days_since = (today - last_movement.date()).days
                print(f"{app.id[:8]} | {app.company} / {app.title} | Applied: {app.applied_at} | Last movement: {last_movement.date()} ({days_since}d)")
                
            total_open = len([a for a in list_applications(session, include_closed=False)])
            stale_count = len(applications)
            live_count = total_open - stale_count
            print(f"stale: {stale_count} of {total_open} open applications (> {args.stale} days since the last event)")
            print(f"live: {live_count}")
        else:
            for app in applications:
                status_str = app.status.value
                if args.all or app.status == ApplicationStatus.applied:
                    print(f"{app.id[:8]} | {app.company} / {app.title} | {status_str} | {app.applied_at}")

    return 0


def cmd_show(args: argparse.Namespace) -> int:
    settings = Settings()
    engine = init_database(settings.database_url)
    session_factory = make_session_factory(engine)
    
    app_id, error = _resolve_application_id(session_factory, args.id_or_prefix)
    if error:
        print(error, file=sys.stderr)
        return 2
        
    with session_factory() as session:
        app = get_application(session, app_id)
        if not app:
            print("Application not found", file=sys.stderr)
            return 1
            
        print(f"[{app.id[:8]}] {app.company} - {app.title}")
        print(f"Status: {app.status.value}")
        print(f"Applied: {app.applied_at}")
        if app.url:
            print(f"URL: {app.url}")
        if app.salary_expectation:
            print(f"Salary: {app.salary_expectation} {app.salary_currency}")
        if app.notes:
            print(f"Notes: {app.notes}")
            
        print("\ntimeline:")
        for event in sorted(app.events, key=lambda e: e.occurred_at):
            detail_str = f" ({event.detail})" if event.detail else ""
            print(f"  {event.occurred_at.date()} {event.kind.value}{detail_str}")

    return 0


def cmd_event(args: argparse.Namespace) -> int:
    settings = Settings()
    engine = init_database(settings.database_url)
    session_factory = make_session_factory(engine)
    
    app_id, error = _resolve_application_id(session_factory, args.id_or_prefix)
    if error:
        print(error, file=sys.stderr)
        return 2
        
    log_path = Path("applications.jsonl")
    log = ApplicationLog(log_path)
    
    kind = ApplicationEventKind(args.kind)
    
    # We need to generate a new UUID for the event? 
    # The identity module might have helpers or we use uuid4.
    import uuid
    event_uuid_val = str(uuid.uuid4())
    
    entry = LogEntry(
        event_id=event_uuid_val,
        application_id=app_id,
        type=LogEventType.event,
        at=datetime.now(timezone.utc),
        data={
            "kind": args.kind,
            "detail": args.detail,
        },
    )
    
    try:
        log.append([entry])
    except Exception as e:
        print(f"Error writing to log: {e}", file=sys.stderr)
        return 1

    with session_factory() as session:
        app = get_application(session, app_id)
        if not app:
            print("Application not found", file=sys.stderr)
            return 1
            
        # Update status based on kind
        if kind == ApplicationEventKind.rejected:
            app.status = ApplicationStatus.rejected
        elif kind == ApplicationEventKind.withdrawn:
            app.status = ApplicationStatus.withdrawn
        elif kind == ApplicationEventKind.hired:
            app.status = ApplicationStatus.hired
        
        new_event = ApplicationEvent(
            application_id=app_id,
            kind=kind,
            occurred_at=datetime.now(timezone.utc),
            detail=args.detail,
        )
        app.events.append(new_event)
        
        save_application(session, app)
        session.commit()

    snapshot_store = SnapshotStore(Path("applications.html"))
    _regenerate_report(session_factory, snapshot_store)
    
    print(f"Recorded event '{args.kind}' for {app_id[:8]}")
    return 0


def cmd_notes(args: argparse.Namespace) -> int:
    settings = Settings()
    engine = init_database(settings.database_url)
    session_factory = make_session_factory(engine)
    
    app_id, error = _resolve_application_id(session_factory, args.id_or_prefix)
    if error:
        print(error, file=sys.stderr)
        return 2
        
    log_path = Path("applications.jsonl")
    log = ApplicationLog(log_path)
    
    import uuid
    event_uuid_val = str(uuid.uuid4())
    
    entry = LogEntry(
        event_id=event_uuid_val,
        application_id=app_id,
        type=LogEventType.event,
        at=datetime.now(timezone.utc),
        data={
            "kind": "note",
            "detail": args.text,
        },
    )
    
    try:
        log.append([entry])
    except Exception as e:
        print(f"Error writing to log: {e}", file=sys.stderr)
        return 1

    with session_factory() as session:
        app = get_application(session, app_id)
        if not app:
            print("Application not found", file=sys.stderr)
            return 1
            
        app.notes = args.text
        
        new_event = ApplicationEvent(
            application_id=app_id,
            kind=ApplicationEventKind.note,
            occurred_at=datetime.now(timezone.utc),
            detail=args.text,
        )
        app.events.append(new_event)
        
        save_application(session, app)
        session.commit()

    snapshot_store = SnapshotStore(Path("applications.html"))
    _regenerate_report(session_factory, snapshot_store)
    
    print(f"Updated notes for {app_id[:8]}")
    return 0


def cmd_delete(args: argparse.Namespace) -> int:
    settings = Settings()
    engine = init_database(settings.database_url)
    session_factory = make_session_factory(engine)
    
    app_id, error = _resolve_application_id(session_factory, args.id_or_prefix)
    if error:
        print(error, file=sys.stderr)
        return 2
        
    # Delete from DB
    with session_factory() as session:
        app = get_application(session, app_id)
        if not app:
            print("Application not found", file=sys.stderr)
            return 1
        session.delete(app)
        session.commit()

    # Note: Deleting from the log is complex (append-only). 
    # Usually we'd mark it deleted or just leave the log entry.
    # For now, we just remove from active state.
    
    snapshot_store = SnapshotStore(Path("applications.html"))
    _regenerate_report(session_factory, snapshot_store)
    
    print(f"Deleted application {app_id[:8]}")
    return 0


def cmd_html(args: argparse.Namespace) -> int:
    settings = Settings()
    engine = init_database(settings.database_url)
    session_factory = make_session_factory(engine)
    
    snapshot_store = SnapshotStore(Path("applications.html"))
    _regenerate_report(session_factory, snapshot_store)
    
    print("Regenerated applications.html")
    return 0


def cmd_rebuild(args: argparse.Namespace) -> int:
    settings = Settings()
    engine = init_database(settings.database_url)
    session_factory = make_session_factory(engine)
    
    log_path = Path("applications.jsonl")
    if not log_path.exists():
        print("No event log found to rebuild from", file=sys.stderr)
        return 1
        
    log = ApplicationLog(log_path)
    entries = log.read_all()
    
    with session_factory() as session:
        # Clear existing? Or upsert? 
        # Rebuild implies reconstructing state.
        # Let's just upsert based on the log entries.
        
        for entry in entries:
            data = entry.data
            app_id = entry.application_id
            
            if entry.type == LogEventType.created:
                applied_at = date.fromisoformat(data["applied_at"])
                application = Application(
                    id=app_id,
                    company=data["company"],
                    title=data["title"],
                    url=data.get("url"),
                    salary_expectation=data.get("salary_expectation"),
                    salary_currency=data.get("salary_currency", "EUR"),
                    notes=data.get("notes"),
                    applied_at=applied_at,
                    status=ApplicationStatus.applied,
                    events=[
                        ApplicationEvent(
                            application_id=app_id,
                            kind=ApplicationEventKind.applied,
                            occurred_at=entry.at,
                        )
                    ],
                )
                save_application(session, application)
                
            elif entry.type == LogEventType.event:
                app = get_application(session, app_id)
                if not app:
                    continue
                    
                kind_str = data.get("kind")
                detail = data.get("detail")
                
                try:
                    kind = ApplicationEventKind(kind_str)
                except ValueError:
                    continue
                
                new_event = ApplicationEvent(
                    application_id=app_id,
                    kind=kind,
                    occurred_at=entry.at,
                    detail=detail,
                )
                app.events.append(new_event)
                
                # Update status
                if kind == ApplicationEventKind.rejected:
                    app.status = ApplicationStatus.rejected
                elif kind == ApplicationEventKind.withdrawn:
                    app.status = ApplicationStatus.withdrawn
                elif kind == ApplicationEventKind.hired:
                    app.status = ApplicationStatus.hired
                elif kind == ApplicationEventKind.note:
                    app.notes = detail
                    
                save_application(session, app)
        
        session.commit()

    snapshot_store = SnapshotStore(Path("applications.html"))
    _regenerate_report(session_factory, snapshot_store)
    
    print(f"Rebuilt state from {len(entries)} log entries")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    settings = Settings()
    engine = init_database(settings.database_url)
    session_factory = make_session_factory(engine)
    
    with session_factory() as session:
        applications = list_applications(session, include_closed=True)
        
        for app in applications:
            record = {
                "id": app.id,
                "company": app.company,
                "title": app.title,
                "url": app.url,
                "salary_expectation": app.salary_expectation,
                "salary_currency": app.salary_currency,
                "notes": app.notes,
                "applied_at": app.applied_at.isoformat(),
                "status": app.status.value,
                "events": [
                    {
                        "kind": e.kind.value,
                        "occurred_at": e.occurred_at.isoformat(),
                        "detail": e.detail,
                    }
                    for e in sorted(app.events, key=lambda x: x.occurred_at)
                ],
            }
            import json
            print(json.dumps(record))

    return 0


def _regenerate_report(
    session_factory, snapshot_store: SnapshotStore
) -> None:

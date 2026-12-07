"""P2 sandbox: worktree per repo, còpia de fitxers de l'executor, tests reals.

Flux per tasca:
  1. checkout net del pre_ref
  2. copiar els fitxers que l'executor va lliurar
  3. copiar els tests (i fixtures) que el post_ref va afegir/tocar
  4. córrer els tests de la feature → % verds = nota del planner
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
# S5443: /tmp/opencode és un directori per usuari (0755, propietari jordi) creat per
# l'entorn de l'agent, no un directori compartit; el sandbox es crea a més amb 0700
# i només hi viuen worktrees git — no hi ha cap frontera de privilegis a protegir.
SANDBOX = Path("/tmp/opencode/P2-sandbox")  # NOSONAR
VENV = ".venv"
TEST_PAT = re.compile(
    r"(?:(?:^|/)(?:tests?|__tests__)/|(?:\.test\.|\.spec\.|test_[^/]+\.py$|_test\.[a-z]+$))", re.I)
# Dues regex sense alternativa: S5850 demana agrupar l'alternativa i S6395
# penalitza el grup redundant (deadlock); un predicate les combina netament.
FIXTURE_DIR = re.compile(r"fixtures?/", re.I)
CONFTEST = re.compile(r"conftest\.py$", re.I)


def is_fixture(path: str) -> bool:
    """Fixtures i conftest: mai compten com a tests executables."""
    return bool(FIXTURE_DIR.search(path) or CONFTEST.search(path))


def sh(cmd: list[str], cwd: Path, timeout: int = 300) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or "") if isinstance(e.stdout, str) else ""
        err = (e.stderr or "") if isinstance(e.stderr, str) else ""
        return subprocess.CompletedProcess(cmd, 124, out + "\n[TIMEOUT]", err)


def ensure_worktree(repo_name: str, ref: str) -> Path:
    """Worktree net del repo al ref donat (un per repo, reutilitzat).

    Auto-reparació: si el worktree ha perdut el .git (prunable) o el checkout no
    respon, esborra'l i el torna a crear. Un worktree trencat aquí = tots els
    tests del repo fallen amb errors de col·lecció = nota 0 falsa (passat a la
    bateria P2b del 2026-12-06: qwen4 0.8% per sandboxes morts).
    """
    src = Path.home() / "Documents/CV/projects" / repo_name
    dst = SANDBOX / repo_name

    def _healthy(d: Path) -> bool:
        if not d.exists():
            return False
        return sh(["git", "rev-parse", "--git-dir"], cwd=d).returncode == 0

    if dst.exists() and not _healthy(dst):
        # l'ordre importa: primer esborrar el directori, DESPRES prune (el prune
        # no neta registres de directoris que encara existeixen) — si no, el
        # worktree add xoca amb el registre stale ("already registered")
        shutil.rmtree(dst, ignore_errors=True)
        sh(["git", "worktree", "prune", "--expire", "now"], cwd=src)
    if not dst.exists():
        SANDBOX.mkdir(parents=True, exist_ok=True, mode=0o700)
        r = sh(["git", "worktree", "add", "--force", "--detach", str(dst), ref], cwd=src)
        if r.returncode != 0:
            raise RuntimeError(f"worktree add {repo_name}: {r.stderr[-300:]}")
    # reset net al ref
    r = sh(["git", "checkout", "-f", ref], cwd=dst)
    if r.returncode != 0:
        raise RuntimeError(f"checkout {repo_name} {ref}: {r.stderr[-300:]}")
    sh(["git", "clean", "-fdx", "-e", "node_modules", "-e", VENV], cwd=dst)
    return dst


def install_deps(wt: Path, repo_name: str = "") -> None:
    """Instal·la deps una vegada per worktree (uv per Python, npm per Node).

    Falla BRUSC si després d'instal·lar l'entorn no existeix: un pytest/npx
    caigut al python del sistema dona errors de col·lecció = nota 0 falsa.
    """
    tag = repo_name or wt.name
    if (wt / "pyproject.toml").exists():
        if not (wt / VENV).exists():
            r = sh(["uv", "sync", "--frozen"], cwd=wt, timeout=600)
            if r.returncode != 0:
                r = sh(["uv", "sync"], cwd=wt, timeout=600)
            if r.returncode != 0 or not (wt / VENV).exists():
                raise RuntimeError(f"install_deps[{tag}]: uv sync va fallar: {r.stderr[-300:]}")
    if (wt / "package.json").exists():
        if not (wt / "node_modules").exists():
            r = sh(["npm", "install", "--no-audit", "--no-fund"], cwd=wt, timeout=600)
            # NO exigim node_modules: un package.json sense dependencies no el crea
            # (dev-lab és node:test sense deps i aquí va fer fallar tota una bateria)
            if r.returncode != 0:
                raise RuntimeError(f"install_deps[{tag}]: npm install va fallar: {r.stderr[-300:]}")


def py_cmd(wt: Path, args: list[str]) -> list[str]:
    venv = wt / VENV / "bin" / "python"
    return [str(venv)] + args if venv.exists() else ["python3"] + args


def test_files_at(repo: Path, ref: str) -> list[str]:
    """Fitxers de test (i fixtures) que el ref conté — per copiar-los al sandbox."""
    r = sh(["git", "ls-tree", "-r", "--name-only", ref], cwd=repo)
    out = []
    for p in r.stdout.splitlines():
        if TEST_PAT.search(p) or is_fixture(p):
            out.append(p)
    return out


def _count(text: str, *patterns: str) -> int:
    """Primer patro que casa a text (0 si cap hi casa)."""
    for pat in patterns:
        m = re.search(pat, text)
        if m:
            return int(m.group(1))
    return 0


def _tail(r: subprocess.CompletedProcess) -> str:
    """Ultims 3000 caracters de stdout (+stderr) del runner."""
    return (r.stdout + ("\n[stderr]\n" + r.stderr if r.stderr else ""))[-3000:]


def _py_verdict(wt: Path, py: list[str]) -> tuple[int, int, str]:
    """(verds, total, sortida) del runner Python (pytest)."""
    cmd = py_cmd(wt, ["-m", "pytest", "-q", "--no-header", "--tb=no"] + py)
    r = sh(cmd, cwd=wt, timeout=300)
    # quantificadors possessius (Python 3.11+): mateixos comptes, sense backtracking
    passed = _count(r.stdout, r"(\d++) passed")
    failed = _count(r.stdout, r"(\d++) failed")
    err = _count(r.stdout, r"(\d++) error")
    return passed, passed + failed + err, _tail(r)


def _js_cmd(wt: Path, js: list[str]) -> list[str]:
    """Runner JS: vitest si hi ha config, node:test si no."""
    configs = ("vitest.config.ts", "vitest.config.mts", "vitest.config.js")
    if any((wt / name).exists() for name in configs):
        return ["npx", "vitest", "run", "--reporter=default"] + js
    return ["node", "--test"] + js


def _js_verdict(wt: Path, js: list[str], py_total: int) -> tuple[int, int, str]:
    """(verds, total, sortida) del runner JS. py_total: total ja comptat a Python."""
    r = sh(_js_cmd(wt, js), cwd=wt, timeout=300)
    passed = _count(r.stdout, r"Tests\s+(\d++)\s+passed", r"(\d++)\s+passed")
    failed = _count(r.stdout, r"Tests\s+(\d++)\s+failed", r"(\d++)\s+failed")
    # node:test format: "# pass 3"
    if not passed and not failed:
        passed = _count(r.stdout, r"#\s+pass\s+(\d++)")
        failed = _count(r.stdout, r"#\s+fail\s+(\d++)")
    chunk = _tail(r)
    # si vitest no va arrencar (startup error) i no hi ha comptes, marca 0/0 com a error
    if not (py_total or passed or failed) and (
            "Startup Error" in r.stdout or r.returncode not in (0, 1)):
        chunk += f"\n[vitest failed to start: rc={r.returncode}]"
    return passed, passed + failed, chunk


def run_tests(wt: Path, files: list[str]) -> tuple[int, int, str]:
    """Córrer els tests donats. Retorna (verds, total, output)."""
    if not files:
        return 0, 0, "(no test files)"
    # separem per runner (sense snapshots, fixtures ni conftest com a tests executables)
    runnable = [f for f in files
                if not f.endswith((".snap", ".json")) and not f.endswith("conftest.py")]
    py = [f for f in runnable if f.endswith(".py")]
    js = [f for f in runnable if not f.endswith(".py")]
    verds = total = 0
    out_parts = []
    if py:
        p, total_py, chunk = _py_verdict(wt, py)
        verds += p
        total += total_py
        out_parts.append(chunk)
    if js:
        p, total_js, chunk = _js_verdict(wt, js, total)
        verds += p
        total += total_js
        out_parts.append(chunk)
    return verds, total, "\n".join(out_parts)


def parse_executor_files(text: str) -> dict[str, str]:
    """Parseja la sortida de l'executor.

    Suporta dos formats (els models varien):
      A) === FILE: path === \\n <contingut> \\n === END FILE ===   (el demanat)
      B) === FILE: path === \\n ```lang \\n <contingut> \\n ``` \\n següent FILE
         (el que realment emeten: sense END, amb fences markdown)
    També neteja fences de ``` que emboliquin el contingut.
    """
    files: dict[str, str] = {}
    # separa per marcadors de FILE (o END FILE com a tall); \s*+ possessiu: la cua
    # d'espais no es desfà (mateix match, sense backtracking superlineal).
    # S8786: el patró és lineal (la classe no pot casar '=' i el separador és
    # literal), però l'analitzador d'aquesta versió el marca de forma inconsistent:
    # el mateix patró passa net en altres fitxers del projecte.
    parts = re.split(r"===\s*FILE:\s*([^=]+)===", text)  # NOSONAR
    # parts[0] = prosa abans del primer FILE; després (path, body, path, body, ...)
    for i in range(1, len(parts), 2):
        path = parts[i].strip().lstrip("/")
        body = parts[i + 1] if i + 1 < len(parts) else ""
        # talla al següent END FILE si hi és
        body = re.split(r"===\s*END FILE\s*===", body)[0]
        # treu fences markdown ``` al voltant del contingut
        body = body.strip()
        body = re.sub(r"^```[\w]*\n", "", body)
        body = re.sub(r"\n```$", "", body)
        if path and not path.startswith("..") and body:
            files[path] = body
    return files


def apply_files(wt: Path, files: dict[str, str]) -> int:
    """Escriu els fitxers de l'executor al worktree. Retorna n escrits."""
    n = 0
    for rel, content in files.items():
        p = wt / rel
        try:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8")
            n += 1
        except (OSError, ValueError):
            continue
    return n


def copy_tests(wt: Path, repo: Path, ref: str) -> list[str]:
    """Copia els tests del ref al worktree (i retorna els paths copiats)."""
    files = test_files_at(repo, ref)
    for rel in files:
        r = sh(["git", "show", f"{ref}:{rel}"], cwd=repo)
        if r.returncode != 0:
            continue
        p = wt / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(r.stdout, encoding="utf-8")
    return files

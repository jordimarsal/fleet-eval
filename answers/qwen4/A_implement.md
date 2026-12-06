```python
"""Exponential back-off retry policy with optional jitter."""
from __future__ import annotations

import random


class RetryPolicy:
    """Computes delays using geometric back-off capped at *cap*.

    Parameters
    ----------
    base:
        Initial delay in seconds. Must be non-negative.
    factor:
        Multiplicative growth factor applied per attempt. Must be >= 1.0.
    cap:
        Maximum delay in seconds. Must be positive.
    jitter:
        Fractional jitter range in [0, 1]. When > 0 the raw delay is
        multiplied by ``uniform(1 - jitter, 1 + jitter)``. The result is
        clamped to ``[0, cap]`` so that even extreme jitter never exceeds
        the ceiling.
    seed:
        Optional seed for deterministic jitter via :mod:`random.Random`.
    """

    def __init__(
        self,
        *,
        base: float,
        factor: float,
        cap: float,
        jitter: float = 0.0,
        seed: int | None = None,
    ) -> None:
        if base < 0:
            raise ValueError("base must be non-negative")
        if factor < 1.0:
            raise ValueError("factor must be >= 1.0")
        if cap <= 0:
            raise ValueError("cap must be positive")
        if not (0.0 <= jitter <= 1.0):
            raise ValueError("jitter must be between 0 and 1")
        self._base = base
        self._factor = factor
        self._cap = cap
        self._jitter = jitter
        self._rng = random.Random(seed)

    # ------------------------------------------------------------------
    # Public helpers
    # ------------------------------------------------------------------

    def _raw_delay(self, attempt: int) -> float:
        """Return the delay *before* jitter is applied."""
        if self._factor == 0.0:
            return self._base if attempt == 0 else 0.0
        raw = self._base * self._factor ** attempt
        # Guard against OverflowError for very large exponents.
        if raw > self._cap or raw != raw:  # NaN check as extra safety
            return self._cap
        return min(raw, self._cap)

    def _apply_jitter(self, value: float) -> float:
        """Apply bounded multiplicative jitter and clamp to ``[0, cap]``."""
        if self._jitter == 0.0:
            return value
        multiplier = self._rng.uniform(1.0 - self._jitter, 1.0 + self._jitter)
        return max(0.0, min(value * multiplier, self._cap))

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def delay(self, attempt: int) -> float:
        """Return the (possibly jittered) delay for *attempt*.

        Raises :class:`ValueError` when *attempt* is negative.
        """
        if attempt < 0:
            raise ValueError("attempt must be non-negative")
        raw = self._raw_delay(attempt)
        return self._apply_jitter(raw)

    def schedule(self, attempts: int) -> list[float]:
        """Return a list of delays for attempts ``0 .. attempts-1``.

        An empty list is returned when *attempts* is zero.
        Raises :class:`ValueError` when *attempts* is negative.
        """
        if attempts < 0:
            raise ValueError("attempts must be non-negative")
        return [self.delay(i) for i in range(attempts)]

    def total(self, attempts: int) -> float:
        """Return the sum of all delays produced by :meth:`schedule`."""
        return sum(self.schedule(attempts))
```
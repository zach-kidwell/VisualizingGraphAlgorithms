from __future__ import annotations

import math
import random
import time

from pydantic import BaseModel, Field


class ShorStep(BaseModel):
    step: int
    title: str
    value: str
    notes: str


class ShorMetrics(BaseModel):
    input_number: int
    base: int | None = None
    period: int | None = None
    factors: list[int] = Field(default_factory=list)
    attempts: int = 0
    runtime_ms: float = 0
    simulated: bool = True
    success: bool = False


class ShorRun(BaseModel):
    n: int
    steps: list[ShorStep]
    metrics: ShorMetrics


def simulate_shor(n: int, base: int | None = None, seed: int | None = None) -> ShorRun:
    if n < 3:
        raise ValueError("N must be at least 3.")
    if n % 2 == 0:
        return _trivial_even_result(n)

    started_at = time.perf_counter()
    rng = random.Random(seed)
    steps: list[ShorStep] = [
        ShorStep(
            step=0,
            title="Initialize",
            value=f"N = {n}",
            notes="Shor's algorithm factors an odd composite integer by reducing factoring to period finding.",
        )
    ]

    candidates = [base] if base else list(range(2, n - 1))
    if base is None:
        rng.shuffle(candidates)

    attempts = 0
    last_base: int | None = None
    last_period: int | None = None

    for candidate in candidates:
        if candidate is None or candidate <= 1 or candidate >= n:
            continue
        attempts += 1
        last_base = candidate
        gcd_value = math.gcd(candidate, n)
        steps.append(
            ShorStep(
                step=len(steps),
                title="Choose base",
                value=f"a = {candidate}, gcd(a, N) = {gcd_value}",
                notes="If gcd(a, N) is greater than 1, that gcd already reveals a non-trivial factor.",
            )
        )
        if 1 < gcd_value < n:
            return _finish(n, steps, started_at, candidate, None, sorted([gcd_value, n // gcd_value]), attempts)

        period = _period(candidate, n)
        last_period = period
        steps.append(
            ShorStep(
                step=len(steps),
                title="Find period",
                value=f"r = {period}" if period else "No period found",
                notes="A real quantum implementation estimates this period with quantum phase estimation. This app simulates the period classically for small inputs.",
            )
        )
        if period is None or period % 2 == 1:
            steps.append(
                ShorStep(
                    step=len(steps),
                    title="Retry condition",
                    value="Period is missing or odd",
                    notes="The factor extraction step requires an even period, so this base is not useful.",
                )
            )
            continue

        half_power = pow(candidate, period // 2, n)
        if half_power == n - 1:
            steps.append(
                ShorStep(
                    step=len(steps),
                    title="Retry condition",
                    value=f"a^(r/2) mod N = {half_power}",
                    notes="When a^(r/2) is congruent to -1 mod N, the gcd formulas produce trivial factors.",
                )
            )
            continue

        factor_a = math.gcd(half_power - 1, n)
        factor_b = math.gcd(half_power + 1, n)
        factors = sorted({factor for factor in [factor_a, factor_b] if 1 < factor < n})
        steps.append(
            ShorStep(
                step=len(steps),
                title="Extract factors",
                value=f"gcd({half_power} - 1, {n}) = {factor_a}; gcd({half_power} + 1, {n}) = {factor_b}",
                notes="Non-trivial gcd values reveal factors of N.",
            )
        )
        if factors:
            if len(factors) == 1 and n % factors[0] == 0:
                factors = sorted([factors[0], n // factors[0]])
            return _finish(n, steps, started_at, candidate, period, factors, attempts)

    steps.append(
        ShorStep(
            step=len(steps),
            title="No factors found",
            value=f"attempts = {attempts}",
            notes="No useful base was found. Try omitting the fixed base, or use a small odd composite such as 15, 21, 33, or 35.",
        )
    )
    return ShorRun(
        n=n,
        steps=steps,
        metrics=ShorMetrics(
            input_number=n,
            base=last_base,
            period=last_period,
            attempts=attempts,
            runtime_ms=round((time.perf_counter() - started_at) * 1000, 3),
        ),
    )


def _period(base: int, modulus: int) -> int | None:
    value = 1
    for period in range(1, modulus * 2):
        value = (value * base) % modulus
        if value == 1:
            return period
    return None


def _finish(
    n: int,
    steps: list[ShorStep],
    started_at: float,
    base: int | None,
    period: int | None,
    factors: list[int],
    attempts: int,
) -> ShorRun:
    steps.append(
        ShorStep(
            step=len(steps),
            title="Result",
            value=" x ".join(str(factor) for factor in factors),
            notes="The simulation found non-trivial factors of the input integer.",
        )
    )
    return ShorRun(
        n=n,
        steps=steps,
        metrics=ShorMetrics(
            input_number=n,
            base=base,
            period=period,
            factors=factors,
            attempts=attempts,
            runtime_ms=round((time.perf_counter() - started_at) * 1000, 3),
            success=True,
        ),
    )


def _trivial_even_result(n: int) -> ShorRun:
    return ShorRun(
        n=n,
        steps=[
            ShorStep(step=0, title="Initialize", value=f"N = {n}", notes="The input is even, so it can be factored without period finding."),
            ShorStep(step=1, title="Result", value=f"2 x {n // 2}", notes="Even inputs have 2 as an immediate non-trivial factor."),
        ],
        metrics=ShorMetrics(input_number=n, factors=[2, n // 2], success=True),
    )

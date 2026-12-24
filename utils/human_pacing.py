# -*- coding: utf-8 -*-
"""Human-like pacing helpers for browser automation.

Tune in conf.py:
    HUMAN_STEP_DELAY = (4.0, 5.0)      # seconds per UI step
    HUMAN_TYPING_DELAY = (0.04, 0.10)  # seconds per typed character
Set either tuple to (0, 0) to disable that kind of delay.
"""
from __future__ import annotations

import asyncio
import random

try:
    from conf import HUMAN_STEP_DELAY
except ImportError:
    HUMAN_STEP_DELAY = (4.0, 5.0)

try:
    from conf import HUMAN_TYPING_DELAY
except ImportError:
    HUMAN_TYPING_DELAY = (0.04, 0.10)


def _normalize(value, fallback: tuple[float, float]) -> tuple[float, float]:
    try:
        low, high = value
        low, high = max(0.0, float(low)), max(0.0, float(high))
        if high < low:
            low, high = high, low
        return low, high
    except (TypeError, ValueError):
        return fallback


async def pause(min_seconds: float | None = None, max_seconds: float | None = None) -> None:
    """Sleep a random amount to space out UI actions.

    Explicit bounds override the configured range for this call. If the
    configured step delay is disabled ((0, 0)), the call returns immediately.
    """
    low, high = _normalize(HUMAN_STEP_DELAY, (4.0, 5.0))
    if high <= 0:
        return
    if min_seconds is not None:
        low = max(0.0, float(min_seconds))
    if max_seconds is not None:
        high = max(0.0, float(max_seconds))
    if high < low:
        low, high = high, low
    if high > 0:
        await asyncio.sleep(random.uniform(low, high))


def typing_delay_ms() -> int:
    """Per-character delay (milliseconds) for locator/keyboard typing."""
    low, high = _normalize(HUMAN_TYPING_DELAY, (0.04, 0.10))
    if high <= 0:
        return 0
    return max(1, int(random.uniform(low, high) * 1000))

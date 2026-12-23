from __future__ import annotations

import enum

import skia


class SKFilterMode(enum.Enum):
    """Mirrors SkiaSharp's SKFilterMode; values line up with skia.FilterMode so
    the two enums convert into each other without a lookup table."""

    Linear = skia.FilterMode.kLinear

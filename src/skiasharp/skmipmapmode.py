from __future__ import annotations

import enum

import skia


class SKMipmapMode(enum.Enum):
    """Mirrors SkiaSharp's SKMipmapMode; values equal skia.MipmapMode so
    conversion to/from skia-python is the identity."""

    Linear = skia.MipmapMode.kLinear

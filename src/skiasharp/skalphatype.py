from __future__ import annotations

import enum

import skia


class SKAlphaType(enum.Enum):
    """Mirrors SkiaSharp.SKAlphaType; values equal skia.AlphaType constants
    so conversion to/from skia-python is a no-op."""

    Unknown = skia.AlphaType.kUnknown_AlphaType
    Opaque = skia.AlphaType.kOpaque_AlphaType
    Premul = skia.AlphaType.kPremul_AlphaType
    Unpremul = skia.AlphaType.kUnpremul_AlphaType

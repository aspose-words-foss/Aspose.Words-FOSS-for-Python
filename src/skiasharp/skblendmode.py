from __future__ import annotations

import enum

import skia


class SKBlendMode(enum.Enum):
    """Python counterpart of SkiaSharp.SKBlendMode.

    Only the blend mode(s) the ported project actually references are
    listed. Each member's value is the matching skia-python constant, so
    converting between this enum and skia-python (for example when
    building an SKPaint) is the identity, not a lookup table.
    """

    SrcOver = skia.BlendMode.kSrcOver

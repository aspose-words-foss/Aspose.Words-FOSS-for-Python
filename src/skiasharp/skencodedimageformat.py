from __future__ import annotations

import enum

import skia


class SKEncodedImageFormat(enum.Enum):
    """Mirrors SkiaSharp.SKEncodedImageFormat.

    Only the formats the project touches are present. Element names keep the
    exact SkiaSharp spelling (not snake_case), per the package convention for
    enums; each value equals the matching skia-python constant so conversion
    to/from skia-python is a no-op.
    """

    Png = skia.EncodedImageFormat.kPNG
    Jpeg = skia.EncodedImageFormat.kJPEG
    Webp = skia.EncodedImageFormat.kWEBP

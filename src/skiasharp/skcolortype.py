"""SkiaSharp.SKColorType — the pixel storage format in a Skia bitmap.

Each member stores the same ``skia.ColorType`` constant as its counterpart
in skia-python, so the mapping is identical. The members' names remain the same,
as in SkiaSharp (without converting to snake_case) — this is the only exception to
the package's general rule: enums are carried over from C# more often than everything else is.
"""

from __future__ import annotations

import enum

import skia


class SKColorType(enum.Enum):
    """Counterpart of SkiaSharp.SKColorType — the pixel color storage format."""

    Unknown = skia.ColorType.kUnknown_ColorType
    Alpha8 = skia.ColorType.kAlpha_8_ColorType
    Rgb565 = skia.ColorType.kRGB_565_ColorType
    Argb4444 = skia.ColorType.kARGB_4444_ColorType
    Rgba8888 = skia.ColorType.kRGBA_8888_ColorType
    Bgra8888 = skia.ColorType.kBGRA_8888_ColorType
    Gray8 = skia.ColorType.kGray_8_ColorType
    RgbaF16 = skia.ColorType.kRGBA_F16_ColorType

    @property
    def native(self):
        """The skia-python constant equal to this member's value.

        Matches ``.value`` — the property is given for consistency with the other
        types of the package, which return their native object precisely through ``native``.
        """
        return self.value

"""SkiaSharp.SKCanvas, wrapping skia.Canvas.

SKCanvas owns no native memory of its own (the bitmap or surface it draws
into does), so unlike SKNativeObject it needs no dispose/using support -
it sits directly on SKObject, same as SkiaSharp itself.
"""
from __future__ import annotations

from typing import TYPE_CHECKING, Optional

import skia

from skiasharp.skobject import SKObject

if TYPE_CHECKING:
    from skiasharp.skbitmap import SKBitmap
    from skiasharp.skcolor import SKColor
    from skiasharp.skpaint import SKPaint
    from skiasharp.skrect import SKRect


class SKCanvas(SKObject):
    """Wraps skia.Canvas the way SkiaSharp wraps SkCanvas."""

    def __init__(self, bitmap: Optional["SKBitmap"] = None, *, _native=None):
        """SKCanvas(SKBitmap): draw straight into a bitmap's pixels, mirroring
        SkiaSharp's SKCanvas(SKBitmap) constructor. _native lets a sibling
        (or this module itself) wrap an already-built skia.Canvas instead.
        """
        if _native is not None:
            self._native = _native
        elif bitmap is not None:
            self._native = skia.Canvas(bitmap.native)
        else:
            raise TypeError("SKCanvas() requires either a bitmap or _native=")

    @property
    def native(self):
        return self._native

    def clear(self, color: Optional["SKColor"] = None) -> None:
        """Clear(); Clear(SKColor). Called with no argument, SkiaSharp fills
        with transparent black (0x00000000); this mirrors that default
        rather than leaving the canvas untouched.
        """
        from skiasharp.skcolor import SKColor

        if color is None:
            color = SKColor(0)
        self._native.clear(color.native)

    def draw_bitmap(
        self,
        bitmap: "SKBitmap",
        x_or_src,
        y_or_dst=None,
        paint: Optional["SKPaint"] = None,
    ) -> None:
        """DrawBitmap(bitmap, x, y, paint); DrawBitmap(bitmap, src, dst, paint).

        The two SkiaSharp overloads are told apart by the second argument:
        an SKRect selects the source/destination-rect overload
        (skia.Canvas.drawBitmapRect), anything else is read as the plain
        (x, y) placement overload (skia.Canvas.drawBitmap).
        """
        from skiasharp.skrect import SKRect

        native_paint = paint.native if paint is not None else None
        if isinstance(x_or_src, SKRect):
            src = x_or_src
            dst = y_or_dst
            self._native.drawBitmapRect(bitmap.native, src.native, dst.native, native_paint)
        else:
            x = x_or_src
            y = y_or_dst
            self._native.drawBitmap(bitmap.native, x, y, native_paint)

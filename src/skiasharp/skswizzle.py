"""Python stand-in for SkiaSharp.SKSwizzle.

SKSwizzle has no counterpart in skia-python: its one member,
``SwapRedBlue``, works on a raw pixel buffer that SkiaSharp addresses
through an ``IntPtr``. Python has no such pointer type, so the buffer
itself replaces it -- the same substitution ``SKBitmap.InstallPixels``
makes for the same reason (see the package guide).
"""

from __future__ import annotations


class SKSwizzle:
    """Static helper class; SkiaSharp never constructs an SKSwizzle."""

    def __new__(cls, *args, **kwargs):
        raise TypeError("SKSwizzle is a static class and cannot be instantiated")

    @staticmethod
    def swap_red_blue(pixels, count: int) -> None:
        """Swap the R and B byte of each of the first `count` 4-byte pixels, in place.

        SkiaSharp's overload takes an ``IntPtr`` to the pixel buffer; Python
        has no such pointer type, so `pixels` is the writable buffer itself
        (`bytearray`, or a `memoryview` over one, positioned at the row/pixel
        the caller wants swapped) and the swap happens in place, exactly as
        SkiaSharp mutates the memory behind the pointer. `count` counts
        pixels, not bytes; row padding beyond `count` pixels is left alone,
        so a caller with `rowBytes` larger than the row width passes a slice
        that stops at the row's pixel data.
        """
        if count <= 0:
            return
        view = memoryview(pixels)
        if view.ndim != 1 or view.format != "B":
            view = view.cast("B")
        for i in range(count):
            base = i * 4
            r = view[base]
            view[base] = view[base + 2]
            view[base + 2] = r

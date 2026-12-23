from __future__ import annotations

import math

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal import bitmappal
    from skiasharp import SKAlphaType
    from skiasharp import SKBitmap
    from skiasharp import SKColorType
    from skiasharp import SKImageInfo
else:
    bitmappal = _lazy_import(globals(), 'bitmappal', 'aspose.foundation.skia.images.pal', 'bitmappal')
    SKAlphaType = _lazy_import(globals(), 'SKAlphaType', 'skiasharp', 'SKAlphaType')
    SKBitmap = _lazy_import(globals(), 'SKBitmap', 'skiasharp', 'SKBitmap')
    SKColorType = _lazy_import(globals(), 'SKColorType', 'skiasharp', 'SKColorType')
    SKImageInfo = _lazy_import(globals(), 'SKImageInfo', 'skiasharp', 'SKImageInfo')


def _double_to_int32(value: float) -> int:
    # C# (int) cast of a double: truncates toward zero, saturates, and NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


class Grayscale:
    def __init__(self, cr: float, cg: float, cb: float) -> None:
        self.__red_coefficient: float = cr
        self.__green_coefficient: float = cg
        self.__blue_coefficient: float = cb

    def apply(self, sourceBitmap: SKBitmap) -> SKBitmap:
        sourceBitmap = bitmappal.BitmapPal.convert_to_default_color_type(sourceBitmap)
        info = SKImageInfo(sourceBitmap.width, sourceBitmap.height, SKColorType.Gray8, SKAlphaType.Opaque)
        destination = SKBitmap(info)
        # Do the job.
        self.process_filter(sourceBitmap, destination, info)
        return destination

    def process_filter(self, sourceImage: SKBitmap, destinationImage: SKBitmap, info: SKImageInfo) -> None:
        rc = _double_to_int32(0x10000 * self.__red_coefficient)
        gc = _double_to_int32(0x10000 * self.__green_coefficient)
        bc = _double_to_int32(0x10000 * self.__blue_coefficient)

        gray_data = bytearray(destinationImage.width * destinationImage.height)
        src_pixels = sourceImage.pixels
        # Do the job.
        for i in range(len(src_pixels)):
            c = src_pixels[i]
            gray_data[i] = ((rc * c.red + gc * c.green + bc * c.blue) >> 16) & 0xFF

        # GCHandle.Alloc(grayData, Pinned) is the bytearray itself; Free() does nothing.
        destinationImage.install_pixels(info, memoryview(gray_data), info.row_bytes, lambda addr, ctx: None)

    @staticmethod
    def RMY() -> Grayscale:
        return Grayscale(0.5000, 0.4190, 0.0810)
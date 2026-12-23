from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
    from aspose.foundation.skia.images.pal.graphics.encoder.bmp import bmpconstants
    from aspose.foundation.images import imageutil
else:
    bmpconstants = _lazy_import(globals(), 'bmpconstants', 'aspose.foundation.skia.images.pal.graphics.encoder.bmp', 'bmpconstants')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')


class BmpMetadata:
    def __init__(self, input: BitmapPal) -> None:
        self.bmpVersion: str = bmpconstants.BmpConstants.VERSION_3
        self.width: int = input.width
        self.height: int = input.height
        self.bitsPerPixel: int = 24
        self.compression: int = bmpconstants.BmpConstants.BI_RGB
        self.imageSize: int = 0
        self.xPixelsPerMeter: int = imageutil.dpi_to_ppm(input.horizontal_resolution)
        self.yPixelsPerMeter: int = imageutil.dpi_to_ppm(input.vertical_resolution)
        self.colorsUsed: int = 0
        self.colorsImportant: int = 0
        self.redMask: int = 0x00ff0000
        self.greenMask: int = 0x0000ff00
        self.blueMask: int = 0x000000ff
        self.alphaMask: int = 0xff000000
        self.colorSpace: int = 0
        self.redX: float = 0.0
        self.redY: float = 0.0
        self.redZ: float = 0.0
        self.greenX: float = 0.0
        self.greenY: float = 0.0
        self.greenZ: float = 0.0
        self.blueX: float = 0.0
        self.blueY: float = 0.0
        self.blueZ: float = 0.0
        self.gammaRed: int = 0
        self.gammaGreen: int = 0
        self.gammaBlue: int = 0
        self.intent: int = 0
        self.palette: list[int] = None
        self.paletteSize: int = 0
        self.red: int = 0
        self.green: int = 0
        self.blue: int = 0
from __future__ import annotations
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
    from aspose.foundation.skia.images.pal.graphics.encoder.bmp.bmpconstants import BmpConstants
    from aspose.foundation.skia.images.pal.graphics.encoder.bmp.bmpmetadata import BmpMetadata
    from dotnet.drawing import Rectangle
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.foundation.skia.images.pal.graphics.imagestreamwriter import ImageStreamWriter
    from skiasharp import SKBitmap
    from skiasharp import SKColor
else:
    BitmapPal = _lazy_import(globals(), 'BitmapPal', 'aspose.foundation.skia.images.pal.bitmappal', 'BitmapPal')
    BmpConstants = _lazy_import(globals(), 'BmpConstants', 'aspose.foundation.skia.images.pal.graphics.encoder.bmp.bmpconstants', 'BmpConstants')
    BmpMetadata = _lazy_import(globals(), 'BmpMetadata', 'aspose.foundation.skia.images.pal.graphics.encoder.bmp.bmpmetadata', 'BmpMetadata')
    Rectangle = _lazy_import(globals(), 'Rectangle', 'dotnet.drawing', 'Rectangle')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    ImageStreamWriter = _lazy_import(globals(), 'ImageStreamWriter', 'aspose.foundation.skia.images.pal.graphics.imagestreamwriter', 'ImageStreamWriter')


class BmpImageWriter:
    def __init__(self) -> None:
        self.__src_pixels: list[SKColor] = None
        self.__image: SKBitmap = None
        self.__stream: ImageStreamWriter = None
        self.__w: int = 0
        self.__h: int = 0
        self.__compression_type: int = 0
        self.__is_top_down: bool = False
        self.__bpixels: list[int] = None

    @staticmethod
    def __index(xs: list, i: int) -> int:
        # C# array indexing: 0 <= i < length; a negative i is not counted from the end.
        if not 0 <= i < len(xs):
            raise IndexOutOfRangeException()
        return i

    def flush(self) -> None:
        self.__stream.flush()

    def get_pixels(self, offsetX: int, offsetY: int, width: int, height: int, pixels: list[int]) -> None:
        dstIndex = 0
        for y in range(height):
            for x in range(width):
                srcIndex = (y + offsetY) * self.__image.width + (x + offsetX)
                srcPixels = self.src_pixels
                argbColor = srcPixels[self.__index(srcPixels, srcIndex)]
                pixels[self.__index(pixels, dstIndex)] = argbColor.red  # r
                dstIndex += 1
                pixels[self.__index(pixels, dstIndex)] = argbColor.green  # g
                dstIndex += 1
                pixels[self.__index(pixels, dstIndex)] = argbColor.blue  # b
                dstIndex += 1

    def set_output(self, output: typing.IO[bytes]) -> None:
        if output is None:
            raise ArgumentException("output == null!")
        self.__stream = ImageStreamWriter(False, output)

    @property
    def src_pixels(self) -> list[SKColor]:
        if self.__src_pixels is None:
            self.__src_pixels = self.__image.pixels
        return self.__src_pixels

    def write(self, image: BitmapPal) -> None:
        if image is None:
            raise ArgumentException("Image cannot be null")

        self.__image = image.get_native_bitmap()

        if self.__image.color_type != BitmapPal.DefaultColorType:
            raise ArgumentException("ARGB_8888 is supported only.")

        # Default is using 24 bits per pixel.
        bitsPerPixel = 24
        numBands = 3  # Despite Android's Bitmap.Config.ARGB_8888
        self.__compression_type = BmpConstants.BI_RGB  # Atm uncompressed BI_RGB is supported ONLY
        paletteEntries = 0

        sourceRegion = Rectangle(0, 0, self.__image.width, self.__image.height)

        bmpImageMetadata = BmpMetadata(image)

        scaleX = 1
        scaleY = 1

        minX = 0
        minY = 0

        # C# integer division and % truncate toward zero; Python's // and % floor.
        num = sourceRegion.width + scaleX - 1
        self.__w = num // scaleX if num >= 0 else -((-num) // scaleX)
        num = sourceRegion.height + scaleY - 1
        self.__h = num // scaleY if num >= 0 else -((-num) // scaleY)
        xOffset = sourceRegion.x % scaleX if sourceRegion.x >= 0 else -((-sourceRegion.x) % scaleX)
        yOffset = sourceRegion.y % scaleY if sourceRegion.y >= 0 else -((-sourceRegion.y) % scaleY)

        # Number of bytes that a scanline for the image written out will have.
        destScanlineBytes = self.__w * numBands
        xPelsPerMeter = bmpImageMetadata.xPixelsPerMeter
        yPelsPerMeter = bmpImageMetadata.yPixelsPerMeter
        colorsUsed = bmpImageMetadata.colorsUsed if bmpImageMetadata.colorsUsed > 0 else paletteEntries
        colorsImportant = paletteEntries

        # Calculate padding for each scanline
        padding = destScanlineBytes % 4 if destScanlineBytes >= 0 else -((-destScanlineBytes) % 4)
        if padding != 0:
            padding = 4 - padding

        # FileHeader is 14 bytes, BitmapHeader is 40 bytes,
        # add palette size and that is where the data will begin
        offset = 54 + paletteEntries * 4

        imageSize = (destScanlineBytes + padding) * self.__h
        # actual writing of image data
        fileSize = imageSize + offset
        headerSize = 40

        self.__is_top_down = False

        self.write_file_header(fileSize, offset)
        self.write_info_header(headerSize, bitsPerPixel)

        # compression
        self.__stream.write_int(self.__compression_type)

        # imageSize
        self.__stream.write_int(imageSize)

        # xPelsPerMeter
        self.__stream.write_int(xPelsPerMeter)

        # yPelsPerMeter
        self.__stream.write_int(yPelsPerMeter)

        # Colors Used
        self.__stream.write_int(colorsUsed)

        # Colors Important
        self.__stream.write_int(colorsImportant)

        # Writing of actual image data
        scanlineBytes = self.__w * numBands

        # Buffer for up to 8 rows of pixels
        pixels = [0] * (scanlineBytes * scaleX)

        # Also create a buffer to hold one line of the data
        # to be written to the file, so we can use array writes.
        self.__bpixels = [0] * destScanlineBytes

        for i in range(self.__h):
            row = minY + i

            if not self.__is_top_down:
                row = minY + self.__h - i - 1

            srcRect = Rectangle(minX * scaleX + xOffset, row * scaleY + yOffset, (self.__w - 1) * scaleX + 1, 1)
            self.get_pixels(srcRect.x, srcRect.y, srcRect.width, srcRect.height, pixels)
            self.write_pixels(0, scanlineBytes, bitsPerPixel, pixels, padding, numBands)

        self.flush()

    def write_file_header(self, fileSize: int, offset: int) -> None:
        # magic value
        self.__stream.write_byte(ord('B'))
        self.__stream.write_byte(ord('M'))

        # File size
        self.__stream.write_int(fileSize)

        # reserved1 and reserved2
        self.__stream.write_int(0)

        # offset to image data
        self.__stream.write_int(offset)

    def write_info_header(self, headerSize: int, bitsPerPixel: int) -> None:
        # size of header
        self.__stream.write_int(headerSize)

        # width
        self.__stream.write_int(self.__w)

        # height
        if self.__is_top_down:
            self.__stream.write_int(-self.__h)
        else:
            self.__stream.write_int(self.__h)

        # number of planes
        self.__stream.write_short(1)

        # Bits Per Pixel
        self.__stream.write_short(bitsPerPixel)

    def write_pixels(self, l: int, scanlineBytes: int, bitsPerPixel: int, pixels: list[int], padding: int, numBands: int) -> None:
        bpixels = self.__bpixels
        k = 0
        if bitsPerPixel == 24:
            # RGB case only
            if numBands == 3:
                for _ in range(0, scanlineBytes, 3):
                    # Since BMP needs BGR format
                    bpixels[self.__index(bpixels, k)] = pixels[self.__index(pixels, l + 2)]
                    k += 1
                    bpixels[self.__index(bpixels, k)] = pixels[self.__index(pixels, l + 1)]
                    k += 1
                    bpixels[self.__index(bpixels, k)] = pixels[self.__index(pixels, l)]
                    k += 1
                    l += 3
                self.__stream.write(bpixels, 0, scanlineBytes)

        # Write out the padding
        if self.__compression_type == BmpConstants.BI_RGB or self.__compression_type == BmpConstants.BI_BITFIELDS:
            for k in range(padding):
                self.__stream.write_byte(0)
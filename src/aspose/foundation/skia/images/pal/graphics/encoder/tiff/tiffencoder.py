from __future__ import annotations
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics import tiffcustomstream
    from aspose.foundation.skia.images.pal.graphics import tiffdummyerrorhandler
    from bitmiracle_libtiff import Compression
    from bitmiracle_libtiff import PlanarConfig
    from bitmiracle_libtiff import Tiff
    from bitmiracle_libtiff import TiffTag
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from skiasharp import SKBitmap
    from skiasharp import SKColorType
    from skiasharp import SKSwizzle
    from aspose.foundation.skia.images.pal.graphics.encoder.tiff.tiffencoderoptions import TiffEncoderOptions
else:
    tiffcustomstream = _lazy_import(globals(), 'tiffcustomstream', 'aspose.foundation.skia.images.pal.graphics', 'tiffcustomstream')
    tiffdummyerrorhandler = _lazy_import(globals(), 'tiffdummyerrorhandler', 'aspose.foundation.skia.images.pal.graphics', 'tiffdummyerrorhandler')
    Compression = _lazy_import(globals(), 'Compression', 'bitmiracle_libtiff', 'Compression')
    PlanarConfig = _lazy_import(globals(), 'PlanarConfig', 'bitmiracle_libtiff', 'PlanarConfig')
    Tiff = _lazy_import(globals(), 'Tiff', 'bitmiracle_libtiff', 'Tiff')
    TiffTag = _lazy_import(globals(), 'TiffTag', 'bitmiracle_libtiff', 'TiffTag')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    SKBitmap = _lazy_import(globals(), 'SKBitmap', 'skiasharp', 'SKBitmap')
    SKColorType = _lazy_import(globals(), 'SKColorType', 'skiasharp', 'SKColorType')
    SKSwizzle = _lazy_import(globals(), 'SKSwizzle', 'skiasharp', 'SKSwizzle')


class TiffEncoder:
    def __init__(self, output: typing.IO[bytes], options: TiffEncoderOptions) -> None:
        if output is None:
            raise ArgumentNullException("Output not set")

        if options is None:
            raise ArgumentNullException("options == null")

        self.__options: TiffEncoderOptions = options
        self.__page_number: int = 0

        # The BitMiracle.LibTiff library can output error messages to the console.
        # The current code attempts to avoid such behavior, but it is better to suppress the default error handler
        # (null cannot be used because it would use the default handler in that case).
        Tiff.set_error_handler(tiffdummyerrorhandler.TiffDummyErrorHandler())

        # Needs to use our custom TiffStream implementation to prevent BitMiracle.LibTiff from closing the stream
        # when the work is completed.
        self.__tiff: Tiff = Tiff.client_open(
            "in-memory", "w", None, tiffcustomstream.TiffCustomStream(output)
        )

    @staticmethod
    def convert_to_1_bpp(image: SKBitmap) -> list[int]:
        width = image.width
        height = image.height
        stride = (image.width + 7) // 8
        pixels = image.get_pixels()

        # This method converts a byte array to a bit array, and
        # byte array must contain only values 0 and 255 (so the image is already Bitonal).
        result = [0] * (stride * height)

        for y in range(height):
            for x in range(width):
                # Calculate the index in the pixels array and get the grayscale value
                gray_index = y * width + x
                gray_value = pixels[gray_index]

                # Calculate the index in the result array
                result_index = y * stride + x // 8
                # Create a mask for setting the bit
                mask = (0x80 >> (x % 8)) & 0xFF

                # Set the bit if the grayscale value is byte.MaxValue
                if gray_value == 255:
                    result[result_index] |= mask

        return result

    @staticmethod
    def convert_to_rgba(image: SKBitmap) -> list[int]:
        if image.color_type == SKColorType.Rgba8888:
            return TiffEncoder.create_image_data(image.get_pixels(), image.info.bytes_size)

        if image.color_type == SKColorType.Bgra8888:
            # BGRA -> RGBA
            pixels = image.get_pixels()
            SKSwizzle.swap_red_blue(pixels, image.width * image.height)
            return TiffEncoder.create_image_data(pixels, image.info.bytes_size)

        # This part of the method will be rarely executed, because Skia always loads images as Bgra8888, Gray8 or Alpha8.
        # So it could be invoked only for Grayscale image encoded as Tiff RGB image.
        # Perhaps in the future, this part could be optimized by using custom color channel conversion.
        with SKBitmap(image.width, image.height, SKColorType.Rgba8888, image.alpha_type) as tmp:
            if image.copy_to(tmp, SKColorType.Rgba8888):
                return TiffEncoder.create_image_data(tmp.get_pixels(), tmp.info.bytes_size)
            else:
                raise ArgumentOutOfRangeException("Not supported ColorType.")

    @staticmethod
    def create_image_data(ptr: int, size: int) -> list[int]:
        data = [0] * size
        # Marshal.Copy(ptr, data, 0, size)
        data[0:size] = list(ptr[:size])
        return data

    def dispose(self) -> None:
        if self.__tiff is not None:
            self.__tiff.dispose()

    def write(self, image: SKBitmap) -> None:
        if image is None:
            raise ArgumentNullException("image == null")

        if self.__page_number != 0:
            self.__tiff.write_directory()
            self.__tiff.create_directory()

        self.__tiff.set_directory(self.__page_number)

        self.__tiff.set_field(TiffTag.IMAGEWIDTH, [image.width])
        self.__tiff.set_field(TiffTag.IMAGELENGTH, [image.height])

        # FILLORDER, ORIENTATION and RESOLUTIONUNIT are optional and not set here,
        # as in the C# source; some TIFF readers may require them.

        self.__tiff.set_field(TiffTag.PHOTOMETRIC, [self.__options.photometric])
        self.__tiff.set_field(TiffTag.COMPRESSION, [self.__options.compression])
        self.__tiff.set_field(TiffTag.XRESOLUTION, [self.__options.x_resolution])
        self.__tiff.set_field(TiffTag.YRESOLUTION, [self.__options.y_resolution])

        compression = self.__options.compression
        if compression in (Compression.NONE, Compression.LZW):
            self.__tiff.set_field(TiffTag.PLANARCONFIG, [PlanarConfig.CONTIG])
            self.__tiff.set_field(TiffTag.BITSPERSAMPLE, [8])
            self.__tiff.set_field(TiffTag.SAMPLESPERPIXEL, [4])

            stride = image.width * 4
            data = TiffEncoder.convert_to_rgba(image)
        elif compression in (Compression.CCITTFAX3, Compression.CCITTFAX4, Compression.CCITTRLE):

            if compression == Compression.CCITTFAX4:
                self.__tiff.set_field(TiffTag.GROUP4OPTIONS, [0])

            if compression == Compression.CCITTFAX3:
                self.__tiff.set_field(TiffTag.GROUP3OPTIONS, [1])

            self.__tiff.set_field(TiffTag.SAMPLESPERPIXEL, [1])

            stride = (image.width + 7) // 8
            data = TiffEncoder.convert_to_1_bpp(image)
        else:
            # TODO: Compression.JPEG is not used yet; its C# draft is not carried over.
            raise ArgumentException("Tiff compression not supported.")

        offset = 0
        for i in range(image.height):
            success = self.__tiff.write_scanline(data, offset, i, 0)
            if not success:
                raise ArgumentException("LibTiff write error!")

            offset += stride

        # short++ is unchecked in C#: 32767 wraps to -32768
        self.__page_number = ((self.__page_number + 1 + 0x8000) & 0xFFFF) - 0x8000

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()

from __future__ import annotations
import typing
from typing import overload

from bitmiracle_libtiff import Orientation
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from bitmiracle_libtiff import ExtraSample
    from bitmiracle_libtiff import Tiff
    from bitmiracle_libtiff import TiffRgbaImage
    from bitmiracle_libtiff import TiffTag
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from skiasharp import SKAlphaType
    from skiasharp import SKBitmap
    from skiasharp import SKColorType
    from skiasharp import SKImageInfo
    from aspose.foundation.skia.images.pal.graphics.tiffcustomstream import TiffCustomStream
    from aspose.foundation.skia.images.pal.graphics.tiffdummyerrorhandler import TiffDummyErrorHandler
else:
    ExtraSample = _lazy_import(globals(), 'ExtraSample', 'bitmiracle_libtiff', 'ExtraSample')
    Tiff = _lazy_import(globals(), 'Tiff', 'bitmiracle_libtiff', 'Tiff')
    TiffRgbaImage = _lazy_import(globals(), 'TiffRgbaImage', 'bitmiracle_libtiff', 'TiffRgbaImage')
    TiffTag = _lazy_import(globals(), 'TiffTag', 'bitmiracle_libtiff', 'TiffTag')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    SKAlphaType = _lazy_import(globals(), 'SKAlphaType', 'skiasharp', 'SKAlphaType')
    SKBitmap = _lazy_import(globals(), 'SKBitmap', 'skiasharp', 'SKBitmap')
    SKColorType = _lazy_import(globals(), 'SKColorType', 'skiasharp', 'SKColorType')
    SKImageInfo = _lazy_import(globals(), 'SKImageInfo', 'skiasharp', 'SKImageInfo')
    TiffCustomStream = _lazy_import(globals(), 'TiffCustomStream', 'aspose.foundation.skia.images.pal.graphics.tiffcustomstream', 'TiffCustomStream')
    TiffDummyErrorHandler = _lazy_import(globals(), 'TiffDummyErrorHandler', 'aspose.foundation.skia.images.pal.graphics.tiffdummyerrorhandler', 'TiffDummyErrorHandler')


class TiffDecoder:
    def __init__(self, stream: typing.IO[bytes]) -> None:
        if stream is None:
            raise ArgumentNullException("Stream not set!")

        # The BitMiracle.LibTiff library can output error messages to the console.
        # The current code attempts to avoid such behavior, but it is better to suppress the default error handler
        # (None cannot be used because it would use the default handler in that case).
        Tiff.set_error_handler(TiffDummyErrorHandler())

        # Needs to use our custom TiffStream implementation to prevent BitMiracle.LibTiff from closing the stream
        # when the work is completed.
        self.__tiff: Tiff = Tiff.client_open("in-memory", "r", None, TiffCustomStream(stream))
        self.__page_count: int = self.__tiff.number_of_directories()

    def dispose(self) -> None:
        if self.__tiff is not None:
            self.__tiff.dispose()

    @overload
    def get_native_bitmap(self) -> SKBitmap: ...
    @overload
    def get_native_bitmap(self, pageIndex: int, /) -> SKBitmap: ...
    def get_native_bitmap(self, pageIndex: int = ..., /) -> SKBitmap:
        if pageIndex is ...:
            pageIndex = 0
        ok, error_msg = self.__tiff.rgba_image_ok()
        if ok:
            self.__tiff.set_directory(pageIndex)

            width = self.__tiff.get_field(TiffTag.IMAGEWIDTH)[0].to_int()
            height = self.__tiff.get_field(TiffTag.IMAGELENGTH)[0].to_int()
            orientation = Orientation(self.__tiff.get_field_defaulted(TiffTag.ORIENTATION)[0].to_int())
            extra_sample = ExtraSample(self.__tiff.get_field_defaulted(TiffTag.EXTRASAMPLES)[0].to_int())

            bitmap = SKBitmap()
            info = SKImageInfo(
                width,
                height,
                SKColorType.Rgba8888,
                SKAlphaType.Opaque if extra_sample == ExtraSample.UNASSALPHA else SKAlphaType.Premul,
            )

            raster = bytearray(4 * width * height)
            bitmap.install_pixels(info, memoryview(raster), info.row_bytes, lambda addr, ctx: None)

            tiff_rgba_image, error_msg = TiffRgbaImage.create(self.__tiff, False)
            if tiff_rgba_image is not None:
                tiff_rgba_image.req_orientation = orientation
                if tiff_rgba_image.get_raster(
                    raster,
                    (height - tiff_rgba_image.height) * width,
                    width,
                    tiff_rgba_image.height,
                ):
                    return bitmap

        message = error_msg if error_msg is not None else "Not a valid TIFF image."
        raise ArgumentException(f"Exeption during Tiff decoding: {message}")

    @property
    def page_count(self) -> int:
        return self.__page_count

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()

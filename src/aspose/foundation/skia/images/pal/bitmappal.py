from __future__ import annotations
from aspose.foundation.skia.images.pal.bitmappal_partial_part_1 import BitmapPal_partial_part_1

import typing
from typing import overload

from dotnet.exceptions import Exception
from skiasharp import SKColorType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import File
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from dotnet.drawing import Rectangle
    from skiasharp import SKAlphaType
    from skiasharp import SKBitmap
    from skiasharp import SKBlendMode
    from skiasharp import SKCanvas
    from skiasharp import SKColor
    from skiasharp import SKPaint
    from aspose.foundation.skia.system.drawing.imaging.pixelformat import PixelFormat
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.images.imagesizecore import ImageSizeCore
    from aspose.foundation.images.pal.cantcreatebitmapexception import CantCreateBitmapException
    from aspose.foundation.skia.images.pal.graphicsqualityoptions import GraphicsQualityOptions
    from aspose.foundation.base import imageconstants
else:
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    Rectangle = _lazy_import(globals(), 'Rectangle', 'dotnet.drawing', 'Rectangle')
    SKAlphaType = _lazy_import(globals(), 'SKAlphaType', 'skiasharp', 'SKAlphaType')
    SKBitmap = _lazy_import(globals(), 'SKBitmap', 'skiasharp', 'SKBitmap')
    SKBlendMode = _lazy_import(globals(), 'SKBlendMode', 'skiasharp', 'SKBlendMode')
    SKCanvas = _lazy_import(globals(), 'SKCanvas', 'skiasharp', 'SKCanvas')
    SKColor = _lazy_import(globals(), 'SKColor', 'skiasharp', 'SKColor')
    SKPaint = _lazy_import(globals(), 'SKPaint', 'skiasharp', 'SKPaint')
    PixelFormat = _lazy_import(globals(), 'PixelFormat', 'aspose.foundation.skia.system.drawing.imaging.pixelformat', 'PixelFormat')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    ImageSizeCore = _lazy_import(globals(), 'ImageSizeCore', 'aspose.foundation.images.imagesizecore', 'ImageSizeCore')
    CantCreateBitmapException = _lazy_import(globals(), 'CantCreateBitmapException', 'aspose.foundation.images.pal.cantcreatebitmapexception', 'CantCreateBitmapException')
    GraphicsQualityOptions = _lazy_import(globals(), 'GraphicsQualityOptions', 'aspose.foundation.skia.images.pal.graphicsqualityoptions', 'GraphicsQualityOptions')
    imageconstants = _lazy_import(globals(), 'imageconstants', 'aspose.foundation.base', 'imageconstants')


class BitmapPal(BitmapPal_partial_part_1):
    DefaultColorType: SKColorType = SKColorType.Rgba8888

    @classmethod
    def _static_init(cls) -> None:
        bmp = SKBitmap(10, 10)
        try:
            cls.DefaultColorType = bmp.color_type
        finally:
            bmp.dispose()

    @overload
    def __init__(self, width: int, height: int, /) -> None: ...
    @overload
    def __init__(self, width: int, height: int, hRes: float, vRes: float, /) -> None: ...
    @overload
    def __init__(self, width: int, height: int, hRes: float, vRes: float, pixelFormatCore: PixelFormat, /) -> None: ...
    @overload
    def __init__(self, width: int, height: int, pixelFormat: PixelFormat, bytes: list[int], palette: list[DrColor], /) -> None: ...
    @overload
    def __init__(self, imageBytes: list[int], /) -> None: ...
    @overload
    def __init__(self, imageStream: typing.IO[bytes], /) -> None: ...
    @overload
    def __init__(self, imageStream: typing.IO[bytes], emulateRasterOperations: bool, /) -> None: ...
    @overload
    def __init__(self, image: SKBitmap, /) -> None: ...
    @overload
    def __init__(self, image: SKBitmap, hRes: float, vRes: float, /) -> None: ...
    @overload
    def __init__(self, width: int, height: int, hRes: float, vRes: float, pixelFormat: SKColorType, /) -> None: ...
    def __init__(self, width: int | list[int] | typing.IO[bytes] | SKBitmap, height: int | bool | float = ..., hRes: float | PixelFormat = ..., vRes: float | list[int] = ..., pixelFormatCore: PixelFormat | list[DrColor] | SKColorType = ..., /) -> None:
        from aspose.foundation.images import imageutil
        from aspose.foundation.skia.images.pal import bitmapcorepal
        self.__bitmap = None
        self.__image_type = FileFormat.Unknown
        self.__is_original_resolution_zero = False
        self.__image_size = None
        self.__was_cmyk_or_ycck = False

        if isinstance(width, SKBitmap):
            if height is ...:
                self.__init__(width, imageconstants.StandardResolution, imageconstants.StandardResolution)
                return
            image = width
            h_res = height
            v_res = hRes
            self.set_bitmap_internal(image, FileFormat.Bmp, ImageSizeCore.create_with_resolution(image.width, image.height, h_res, v_res))
            return

        if isinstance(width, list):
            self.__init__(MemoryStream(width))
            return

        if not isinstance(width, int):
            image_stream = width
            emulate_raster_operations = True if height is ... else height
            image_type = imageutil.get_image_type(image_stream)
            if image_type == FileFormat.Unknown and imageutil.is_dib(image_stream):
                reader = BinaryReader(image_stream)
                dib_length = ((streams.length(image_stream) + 2**31) & 0xFFFFFFFF) - 2**31
                image_bytes = imageutil.prepend_bmp_header(reader, dib_length)
                image_type = imageutil.get_image_type(image_bytes)
                image_stream.close()
                image_stream = MemoryStream(image_bytes)

            if not imageutil.is_image(image_type):
                raise CantCreateBitmapException("Parameter is not valid. FileFormat=" + image_type.name)

            self.__was_cmyk_or_ycck = imageutil.is_cmyk_or_ycck(image_stream)

            image_size = imageutil.get_image_size(image_stream, image_type)
            buffered_image, is_down_sampled = bitmapcorepal.BitmapCorePal.image_from_stream(image_stream, image_type, emulate_raster_operations)
            if is_down_sampled:
                resolution = 0.0 if imageutil.is_metafile(image_type) else imageconstants.StandardResolution
                image_size = ImageSizeCore.create_with_resolution(buffered_image.width, buffered_image.height, resolution, resolution)

            self.set_bitmap_internal(buffered_image, image_type, image_size)
            self.set_is_original_resolution_zero(image_size, image_type)
            return

        # width is an int from here on
        if isinstance(hRes, PixelFormat):
            bytes_ = vRes
            palette = pixelFormatCore
            try:
                stride = len(bytes_) // height
                result = SKBitmap(width, height, BitmapPal.DefaultColorType, SKAlphaType.Premul)
                pixels = bitmapcorepal.BitmapCorePal.to_sk_rgba_pixels(bytes_, stride, width, height)
                result.pixels = pixels
                size = ImageSizeCore.create_with_resolution(width, height, imageconstants.StandardResolution, imageconstants.StandardResolution)
                self.set_bitmap(result, FileFormat.Bmp, size)
            except Exception as original_exception:
                raise CantCreateBitmapException(original_exception)
            return

        if hRes is ...:
            self.__init__(width, height, imageconstants.StandardResolution, imageconstants.StandardResolution)
            return

        if isinstance(pixelFormatCore, PixelFormat):
            self.__init__(width, height, hRes, vRes, bitmapcorepal.BitmapCorePal.get_bitmap_type(pixelFormatCore))
            return

        if pixelFormatCore is ...:
            self.__init__(width, height, hRes, vRes, BitmapPal.DefaultColorType)
            return

        image = None
        try:
            image = SKBitmap(width, height, pixelFormatCore, SKAlphaType.Premul)
            canvas = SKCanvas(image)
            try:
                canvas.clear()
            finally:
                canvas.dispose()
        except Exception as original_exception:
            raise CantCreateBitmapException(original_exception)
        self.set_bitmap_internal(image, FileFormat.Bmp, ImageSizeCore.create_with_resolution(width, height, hRes, vRes))

    def convert_to(self, bitmap: SKBitmap, bounds: Rectangle, colorType: SKColorType, disposeOriginal: bool) -> SKBitmap:
        from aspose.foundation.skia.images.pal import bitmapcorepal
        new_bitmap = SKBitmap(bitmap.width, bitmap.height, colorType, SKAlphaType.Premul)
        bitmapcorepal.draw_image(bitmap, bounds, new_bitmap, bounds)
        if disposeOriginal:
            bitmap.dispose()
        return new_bitmap

    def convert_to_32_bpp_argb(self) -> BitmapPal:
        if self.__bitmap.color_type == BitmapPal.DefaultColorType:
            return self
        new_bitmap = self.convert_to(self.__bitmap, self.get_bounds(), BitmapPal.DefaultColorType, False)
        converted = BitmapPal(new_bitmap)
        return converted

    @staticmethod
    def copy_to_default_color_type(src: SKBitmap) -> SKBitmap:
        if src.color_type == BitmapPal.DefaultColorType and not src.info.is_opaque:
            return src.copy()

        res = None
        if src.can_copy_to(BitmapPal.DefaultColorType) and not src.info.is_opaque:
            res = src.copy(BitmapPal.DefaultColorType)

        if res is not None:
            return res

        result = SKBitmap(src.width, src.height, BitmapPal.DefaultColorType, SKAlphaType.Unpremul)
        g = SKCanvas(result)
        try:
            p = SKPaint()
            try:
                GraphicsQualityOptions.apply_default(p)
                g.draw_bitmap(src, 0, 0, p)
            finally:
                p.dispose()
        finally:
            g.dispose()
        return result

    def draw_image(self, srcRect: Rectangle, dstBitmap: BitmapPal, dstRect: Rectangle) -> None:
        from aspose.foundation.skia.images.pal import bitmapcorepal
        bitmapcorepal.draw_image(self.__bitmap, srcRect, dstBitmap.__bitmap, dstRect)

    def get_bounds(self) -> Rectangle:
        return Rectangle(0, 0, self.__bitmap.width, self.__bitmap.height)

    def get_native_bitmap(self) -> SKBitmap:
        return self.__bitmap

    def get_pixel(self, x: int, y: int) -> int:
        p = self.__bitmap.get_pixel(x, y)
        return DrColor(p.alpha, p.red, p.green, p.blue).to_argb()

    @property
    def has_alpha_channel(self) -> bool:
        from aspose.foundation.skia.images.pal import bitmapcorepal
        return bitmapcorepal.image_has_alpha_channel(self.__bitmap)

    @property
    def height(self) -> int:
        return self.__bitmap.height

    @property
    def horizontal_resolution(self) -> float:
        return imageconstants.StandardResolution if self.__is_original_resolution_zero else self.__image_size.horizontal_resolution

    @staticmethod
    def image_has_alpha_channel(imageBytes: list[int]) -> bool:
        from aspose.foundation.images import imageutil
        from aspose.foundation.skia.images.pal import bitmapcorepal
        if imageutil.is_metafile(imageutil.get_image_type(imageBytes)):
            return True
        bmp = SKBitmap.decode(imageBytes)
        try:
            return bitmapcorepal.image_has_alpha_channel(bmp)
        finally:
            bmp.dispose()

    @property
    def image_type(self) -> FileFormat:
        return self.__image_type

    @image_type.setter
    def image_type(self, value: FileFormat) -> None:
        self.__image_type = value

    def is_cmyk_pixel_format(self) -> bool:
        return self.__was_cmyk_or_ycck

    @overload
    @staticmethod
    def load_native_image(fileName: str, /) -> SKBitmap: ...
    @overload
    @staticmethod
    def load_native_image(stream: typing.IO[bytes], /) -> SKBitmap: ...
    @staticmethod
    def load_native_image(fileName: str | typing.IO[bytes], /) -> SKBitmap:
        if isinstance(fileName, str):
            with File.open_read(fileName) as stream:
                return BitmapPal.load_native_image(stream)
        bitmap = BitmapPal(fileName)
        return bitmap.get_native_bitmap()

    @staticmethod
    def mono_bmp_fix(imageBytes: list[int]) -> list[int]:
        return imageBytes

    def remove_transparency(self, backgroundColor: DrColor) -> None:
        from aspose.foundation.skia.images.pal import bitmapcorepal
        if backgroundColor is None or DrColor.op_equality(backgroundColor, DrColor.Empty):
            backgroundColor = DrColor.White

        bitmap = BitmapPal(self.width, self.height, self.horizontal_resolution, self.vertical_resolution, self.__bitmap.color_type)

        rect = self.get_bounds()
        bitmapcorepal.draw_image(self.__bitmap, rect, bitmap.__bitmap, rect, backgroundColor)

        self.__bitmap.dispose()
        self.__bitmap = bitmap.__bitmap
        bitmap.__bitmap = None

    @staticmethod
    def resize_canvas(input: SKBitmap, imageSize: ImageSizeCore) -> SKBitmap:
        w_out = imageSize.width
        h_out = imageSize.height
        w_in = input.width
        h_in = input.height
        left = w_out - w_in // 2
        top = h_out - h_in // 2
        if left > 0:
            left -= 1

        output = SKBitmap(w_out, h_out, BitmapPal.DefaultColorType, SKAlphaType.Premul)
        g = SKCanvas(output)
        try:
            g.clear()
            paint = SKPaint()
            try:
                GraphicsQualityOptions.apply_default(paint)
                paint.blend_mode = SKBlendMode.SrcOver
                g.draw_bitmap(input, left, top, paint)
            finally:
                paint.dispose()
        finally:
            g.dispose()
        return output

    def set_bitmap(self, bitmap: SKBitmap, imageType: FileFormat, imageSize: ImageSizeCore) -> None:
        self.__bitmap = bitmap
        self.__image_type = imageType
        self.__image_size = imageSize

    def set_bitmap_internal(self, bitmap: SKBitmap, imageType: FileFormat, imageSize: ImageSizeCore) -> None:
        if bitmap.width < imageSize.width or bitmap.height < imageSize.height:
            bitmap = BitmapPal.resize_canvas(bitmap, imageSize)
        self.set_bitmap(bitmap, imageType, imageSize)

    def set_is_original_resolution_zero(self, imageSize: ImageSizeCore, imageType: FileFormat) -> None:
        from aspose.foundation.images import imageutil
        self.__is_original_resolution_zero = imageutil.is_metafile(imageType) or imageSize.is_original_resolution_zero

    @overload
    def set_pixel(self, x: int, y: int, color: DrColor, /) -> None: ...
    @overload
    def set_pixel(self, x: int, y: int, color: int, /) -> None: ...
    @overload
    def set_pixel(self, x: int, y: int, color: SKColor, /) -> None: ...
    def set_pixel(self, x: int, y: int, color: DrColor | int | SKColor, /) -> None:
        if isinstance(color, DrColor):
            self.set_pixel(x, y, color.to_argb())
        elif isinstance(color, SKColor):
            self.__bitmap.set_pixel(x, y, color)
        else:
            self.set_pixel(x, y, SKColor(color & 0xFFFFFFFF))

    def set_standard_resolution_if_original_resolution_was_zero(self) -> None:
        if self.__is_original_resolution_zero:
            self.__image_size = ImageSizeCore.create_with_resolution(self.__bitmap.width, self.__bitmap.height, imageconstants.StandardResolution, imageconstants.StandardResolution)
            self.__is_original_resolution_zero = False

    @property
    def vertical_resolution(self) -> float:
        return imageconstants.StandardResolution if self.__is_original_resolution_zero else self.__image_size.vertical_resolution

    @property
    def width(self) -> int:
        return self.__bitmap.width

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()


BitmapPal._static_init()

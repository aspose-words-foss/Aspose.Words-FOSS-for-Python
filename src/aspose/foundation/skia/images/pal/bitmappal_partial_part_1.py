from __future__ import annotations

import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.skia.images.pal.bitmapdatapal import BitmapDataPal
    from aspose.foundation.base.colormodel import ColorModel
    from aspose.foundation.drawing.drpixels import DrPixels
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.images.imagebinarizationmethodcore import ImageBinarizationMethodCore
    from aspose.foundation.skia.system.drawing.imaging.pixelformat import PixelFormat
    from aspose.foundation.images.tiffcompressioncore import TiffCompressionCore
    from dotnet.drawing import Rectangle
    from dotnet.drawing import Size
    from dotnet.exceptions import InvalidOperationException
    from skiasharp import SKBitmap
    from skiasharp import SKColorType
    from skiasharp import SKImage
    from skiasharp import SKRectI
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    BitmapDataPal = _lazy_import(globals(), 'BitmapDataPal', 'aspose.foundation.skia.images.pal.bitmapdatapal', 'BitmapDataPal')
    ColorModel = _lazy_import(globals(), 'ColorModel', 'aspose.foundation.base.colormodel', 'ColorModel')
    DrPixels = _lazy_import(globals(), 'DrPixels', 'aspose.foundation.drawing.drpixels', 'DrPixels')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    ImageBinarizationMethodCore = _lazy_import(globals(), 'ImageBinarizationMethodCore', 'aspose.foundation.images.imagebinarizationmethodcore', 'ImageBinarizationMethodCore')
    PixelFormat = _lazy_import(globals(), 'PixelFormat', 'aspose.foundation.skia.system.drawing.imaging.pixelformat', 'PixelFormat')
    TiffCompressionCore = _lazy_import(globals(), 'TiffCompressionCore', 'aspose.foundation.images.tiffcompressioncore', 'TiffCompressionCore')
    Rectangle = _lazy_import(globals(), 'Rectangle', 'dotnet.drawing', 'Rectangle')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    SKBitmap = _lazy_import(globals(), 'SKBitmap', 'skiasharp', 'SKBitmap')
    SKColorType = _lazy_import(globals(), 'SKColorType', 'skiasharp', 'SKColorType')
    SKImage = _lazy_import(globals(), 'SKImage', 'skiasharp', 'SKImage')
    SKRectI = _lazy_import(globals(), 'SKRectI', 'skiasharp', 'SKRectI')


class BitmapPal_partial_part_1:

    def close(self) -> None:
        if self._BitmapPal__bitmap is not None:
            self._BitmapPal__bitmap.dispose()
            self._BitmapPal__bitmap = None

    def convert_to_bitonal(self) -> None:
        from aspose.foundation.skia.images.bitonalconverter import BitonalConverter
        bitonal_converter = BitonalConverter()
        self._BitmapPal__bitmap = bitonal_converter.convert_to_bitonal(self._BitmapPal__bitmap)

    @overload
    def convert_to_default_color_type(self) -> None: ...
    @overload
    def convert_to_default_color_type(src: SKBitmap, /) -> SKBitmap: ...
    def convert_to_default_color_type(self, src: SKBitmap = ..., /) -> None | SKBitmap:
        from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
        if isinstance(self, BitmapPal):
            self._BitmapPal__bitmap = BitmapPal.convert_to_default_color_type(self._BitmapPal__bitmap)
            return None
        bitmap = self
        if bitmap.color_type == BitmapPal.DefaultColorType and not bitmap.info.is_opaque:
            return bitmap
        with bitmap:
            return BitmapPal.copy_to_default_color_type(bitmap)

    @overload
    def dispose(self) -> None: ...
    @overload
    def dispose(self, disposing: bool, /) -> None: ...
    def dispose(self, disposing: bool = ..., /) -> None:
        self.close()

    def get_32_bpp_argb_pixels(self) -> DrPixels:
        with self.convert_to_32_bpp_argb() as converted:
            return converted.get_pixels(False)

    def get_parsing_color_model(self) -> ColorModel:
        from aspose.foundation.skia.images.pal.bitmapcorepal import BitmapCorePal
        return BitmapCorePal.get_color_model(self._BitmapPal__bitmap.color_type)

    def get_pixels(self, isConvertTo1Bpp: bool) -> DrPixels:
        from aspose.foundation.skia.images.pal.bitmapcorepal import BitmapCorePal
        if isConvertTo1Bpp:
            from aspose.foundation.skia.images.bitonalconverter import BitonalConverter
            bitonal_converter = BitonalConverter()
            color_values = bitonal_converter.convert_to_bitonal_bytes(self._BitmapPal__bitmap)
            return DrPixels(color_values, None, False, ColorModel.GrayScale, 1, None)
        model = BitmapCorePal.get_color_model(self._BitmapPal__bitmap.color_type)
        if model == ColorModel.Rgb:
            return BitmapCorePal.parse_rgb(self._BitmapPal__bitmap, False)
        if model == ColorModel.Indexed:
            return BitmapCorePal.parse_indexed(self._BitmapPal__bitmap)
        if model == ColorModel.GrayScale:
            return BitmapCorePal.parse_gray_scale(self._BitmapPal__bitmap)
        raise InvalidOperationException("Unknown color space.")

    def is_32_bpp_argb_pixel_format(self) -> bool:
        return self._BitmapPal__bitmap.color_type == SKColorType.Bgra8888

    def lock_bits(self) -> BitmapDataPal:
        self.convert_to_default_color_type()
        return BitmapDataPal(self._BitmapPal__bitmap)

    def positively_crop(self, srcRect: Rectangle) -> "BitmapPal":
        from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
        if (srcRect.location.is_empty
                and mathutil.are_equal(self._BitmapPal__bitmap.width, srcRect.width)
                and mathutil.are_equal(self._BitmapPal__bitmap.height, srcRect.height)):
            return BitmapPal(self._BitmapPal__bitmap.copy())

        self.convert_to_default_color_type()

        crop_area = SKRectI(srcRect.left, srcRect.top, srcRect.right, srcRect.bottom)
        cropped_bitmap = SKBitmap(crop_area.width, crop_area.height)
        result = self._BitmapPal__bitmap.extract_subset(cropped_bitmap, crop_area)

        dst_bitmap = BitmapPal(cropped_bitmap)
        dst_bitmap.image_type = (FileFormat.Png if self.image_type == FileFormat.Gif
                                 else self.image_type)
        return dst_bitmap

    @overload
    def save(self, fileName: str, imageType: FileFormat, /) -> None: ...
    @overload
    def save(self, stream: typing.IO[bytes], imageType: FileFormat, /) -> None: ...
    def save(self, fileName: str | typing.IO[bytes], imageType: FileFormat, /) -> None:
        if isinstance(fileName, str):
            with open(fileName, "wb") as file_stream:
                self.save(file_stream, imageType)
            return
        stream = fileName
        if imageType == FileFormat.Tiff:
            self.save_tiff(stream, TiffCompressionCore.Lzw,
                           ImageBinarizationMethodCore.Threshold, 128)
        elif imageType == FileFormat.Png:
            self.save_png(stream)
        elif imageType == FileFormat.Jpeg:
            self.save_jpeg(stream, 80)
        elif imageType == FileFormat.Bmp:
            self.save_bmp(stream)
        else:
            raise InvalidOperationException("Cannot save in this image format.")

    def save_bmp(self, stream: typing.IO[bytes]) -> None:
        from aspose.foundation.skia.images.pal.graphics import imagewriterhelper
        imagewriterhelper.save_bmp_core(self, stream)

    def save_gif(self, stream: typing.IO[bytes]) -> None:
        from aspose.foundation.skia.images.pal.graphics import imagewriterhelper
        imagewriterhelper.save_gif_core(self, stream)

    def save_jpeg(self, stream: typing.IO[bytes], jpegQuality: int) -> None:
        from aspose.foundation.skia.images.pal.graphics import imagewriterhelper
        self.set_standard_resolution_if_original_resolution_was_zero()
        imagewriterhelper.save_jpeg_core(self, stream, jpegQuality)

    @staticmethod
    def save_native_image_for_word_97(image: SKBitmap, stream: typing.IO[bytes]) -> None:
        from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
        img = image
        bitmap = BitmapPal(img)
        bitmap.save_png(stream)

    def save_png(self, stream: typing.IO[bytes]) -> None:
        from aspose.foundation.skia.images.pal.graphics import imagewriterhelper
        self.set_standard_resolution_if_original_resolution_was_zero()
        imagewriterhelper.save_png_core(self, stream)

    @overload
    def save_tiff(self, stream: typing.IO[bytes], compression: TiffCompressionCore, binarizationMethod: ImageBinarizationMethodCore, threshold: int, /) -> None: ...
    @overload
    def save_tiff(self, stream: typing.IO[bytes], compression: TiffCompressionCore, binarizationMethod: ImageBinarizationMethodCore, threshold: int, pixelFormat: PixelFormat, /) -> None: ...
    def save_tiff(self, stream: typing.IO[bytes], compression: TiffCompressionCore, binarizationMethod: ImageBinarizationMethodCore, threshold: int, pixelFormat: PixelFormat = ..., /) -> None:
        from aspose.foundation.skia.images.pal.graphics import imagewriterhelper
        if pixelFormat is ...:
            pixelFormat = PixelFormat.Format32bppArgb
        imagewriterhelper.save_tiff_core(self, stream, compression, binarizationMethod, threshold)

    def save_web_p(self, stream: typing.IO[bytes]) -> None:
        from aspose.foundation.skia.images.pal.graphics import imagewriterhelper
        self.set_standard_resolution_if_original_resolution_was_zero()
        imagewriterhelper.save_web_p_core(self, stream)

    def scale(self, cropRect: Rectangle, dstSize: Size, hRes: float, vRes: float) -> "BitmapPal":
        from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
        from aspose.foundation.skia.images.pal.bitmapcorepal import BitmapCorePal
        src_rect = Rectangle.intersect(self.get_bounds(), cropRect)

        image = SKImage.from_bitmap(self._BitmapPal__bitmap)
        try:
            cropped_image = image.subset(SKRectI(src_rect.left, src_rect.top,
                                                 src_rect.right, src_rect.bottom))
            try:
                bmp = SKBitmap.from_image(cropped_image)
            finally:
                cropped_image.dispose()
        finally:
            image.dispose()

        bmp = BitmapCorePal.get_scaled_instance(bmp, dstSize.width, dstSize.height)
        return BitmapPal(bmp, hRes, vRes)
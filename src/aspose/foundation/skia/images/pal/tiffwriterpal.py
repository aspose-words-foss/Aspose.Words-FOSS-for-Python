from __future__ import annotations
import math
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from bitmiracle_libtiff import Compression
    from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
    from aspose.foundation.skia.images.bitonalconverter import BitonalConverter
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import NotImplementedException
    from aspose.foundation.images.filters.floydsteinbergcolordithering import FloydSteinbergColorDithering
    from aspose.foundation.skia.images.filters.grayscale import Grayscale
    from aspose.foundation.images.imagebinarizationmethodcore import ImageBinarizationMethodCore
    from aspose.foundation.skia.system.drawing.imaging.pixelformat import PixelFormat
    from skiasharp import SKBitmap
    from aspose.foundation.images.tiffcompressioncore import TiffCompressionCore
    from aspose.foundation.skia.images.pal.graphics.encoder.tiff.tiffencoder import TiffEncoder
    from aspose.foundation.skia.images.pal.graphics.encoder.tiff.tiffencoderoptions import TiffEncoderOptions
else:
    Compression = _lazy_import(globals(), 'Compression', 'bitmiracle_libtiff', 'Compression')
    BitmapPal = _lazy_import(globals(), 'BitmapPal', 'aspose.foundation.skia.images.pal.bitmappal', 'BitmapPal')
    BitonalConverter = _lazy_import(globals(), 'BitonalConverter', 'aspose.foundation.skia.images.bitonalconverter', 'BitonalConverter')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    FloydSteinbergColorDithering = _lazy_import(globals(), 'FloydSteinbergColorDithering', 'aspose.foundation.images.filters.floydsteinbergcolordithering', 'FloydSteinbergColorDithering')
    Grayscale = _lazy_import(globals(), 'Grayscale', 'aspose.foundation.skia.images.filters.grayscale', 'Grayscale')
    ImageBinarizationMethodCore = _lazy_import(globals(), 'ImageBinarizationMethodCore', 'aspose.foundation.images.imagebinarizationmethodcore', 'ImageBinarizationMethodCore')
    TiffCompressionCore = _lazy_import(globals(), 'TiffCompressionCore', 'aspose.foundation.images.tiffcompressioncore', 'TiffCompressionCore')
    TiffEncoder = _lazy_import(globals(), 'TiffEncoder', 'aspose.foundation.skia.images.pal.graphics.encoder.tiff.tiffencoder', 'TiffEncoder')
    TiffEncoderOptions = _lazy_import(globals(), 'TiffEncoderOptions', 'aspose.foundation.skia.images.pal.graphics.encoder.tiff.tiffencoderoptions', 'TiffEncoderOptions')


def _cast_to_int32(value: float) -> int:
    # A C# (int) cast of a double: truncates toward zero, saturates, NaN gives 0.
    if math.isnan(value):
        return 0
    return math.trunc(min(2147483647.0, max(-2147483648.0, value)))


class TiffWriterPal:
    def __init__(self) -> None:
        self.__stream: typing.IO[bytes] = None
        self.__compression: TiffCompressionCore = TiffCompressionCore(0)
        self.__binarization_method: ImageBinarizationMethodCore = ImageBinarizationMethodCore(0)
        self.__threshold: int = 0
        self.__first_frame: SKBitmap = None
        self.__tiff_encoder: TiffEncoder = None

    def convert_to_1_bpp_if_required(self, bitmap: BitmapPal, compression: TiffCompressionCore, binarizationMethod: ImageBinarizationMethodCore) -> SKBitmap:
        if compression in (TiffCompressionCore.Ccitt3, TiffCompressionCore.Ccitt4, TiffCompressionCore.Rle):
            bitmap = self.get_bitmap_depending_from_method(binarizationMethod, bitmap)
        # Other compression types doesn't require binarization.
        return bitmap.get_native_bitmap()

    def create_encoder_options(self, frame: BitmapPal) -> TiffEncoderOptions:
        options = TiffEncoderOptions()
        options.x_resolution = _cast_to_int32(frame.horizontal_resolution)
        options.y_resolution = _cast_to_int32(frame.vertical_resolution)
        options.compression = self.get_encoder_value_for_tiff_compression(self.__compression)
        return options

    def dispose(self) -> None:
        if self.__tiff_encoder is not None:
            self.__tiff_encoder.dispose()

    def flush_multiframe(self) -> None:
        # Not implemented yet.
        pass

    @staticmethod
    def get_bitmap_depending_from_method(binarizationMethod: ImageBinarizationMethodCore, bitmap: BitmapPal) -> BitmapPal:
        if binarizationMethod == ImageBinarizationMethodCore.Threshold:
            with bitmap:
                # Color inversion is required.
                bitonal_bitmap = BitonalConverter().convert_to_bitonal(bitmap.get_native_bitmap(), True)
                result = BitmapPal(bitonal_bitmap, bitmap.horizontal_resolution, bitmap.vertical_resolution)
        elif binarizationMethod == ImageBinarizationMethodCore.FloydSteinbergDithering:
            with bitmap:
                buffered_image = TiffWriterPal.get_dithered_image(bitmap.get_native_bitmap())
                result = BitmapPal(buffered_image)
        else:
            raise ArgumentException("Parameter name: " + "binarizationMethod")
        return result

    @staticmethod
    def get_dithered_image(bitmap: SKBitmap) -> SKBitmap:
        # Source image has to be converted to grayscale first,
        # then dithering algorithm should be applied.
        # Grayscale accepts 24 or 32 bpp images only.
        # Convert to such format if needed.
        # Get grayscale image.
        with bitmap:
            gray_scale = Grayscale.RMY().apply(bitmap)

            # Binarize image using Floyd-Steinberg dithering algorithm.
            result = FloydSteinbergColorDithering().apply(gray_scale)
            return result

    @staticmethod
    def get_encoder_value_for_tiff_compression(compression: TiffCompressionCore) -> Compression:
        if compression == TiffCompressionCore.None_:
            return Compression.NONE
        if compression == TiffCompressionCore.Rle:
            return Compression.CCITTRLE
        if compression == TiffCompressionCore.Lzw:
            return Compression.LZW
        if compression == TiffCompressionCore.Ccitt3:
            return Compression.CCITTFAX3
        if compression == TiffCompressionCore.Ccitt4:
            return Compression.CCITTFAX4
        if compression == TiffCompressionCore.Jpeg:
            return Compression.JPEG
        raise ArgumentException("compression: " + TiffCompressionCore(compression).name)

    def invert_color_model(self, bitmap: BitmapPal) -> BitmapPal:
        raise NotImplementedException()

    def save_first_frame(self, stream: typing.IO[bytes], compression: TiffCompressionCore, binarizationMethod: ImageBinarizationMethodCore, threshold: int, pixelFormat: PixelFormat, bitmap: BitmapPal, isMultiframe: bool) -> None:
        self.__stream = stream
        self.__compression = compression
        self.__binarization_method = binarizationMethod
        self.__threshold = threshold
        self.__first_frame = self.convert_to_1_bpp_if_required(bitmap, self.__compression, binarizationMethod)

        options = self.create_encoder_options(bitmap)
        self.__tiff_encoder = TiffEncoder(stream, options)

        self.__tiff_encoder.write(self.__first_frame)

    def save_intermediate_frame(self, frame: BitmapPal) -> None:
        frame_to_save = self.convert_to_1_bpp_if_required(frame, self.__compression, self.__binarization_method)
        self.__tiff_encoder.write(frame_to_save)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()

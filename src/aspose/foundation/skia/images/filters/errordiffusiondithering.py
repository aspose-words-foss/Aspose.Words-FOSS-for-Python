from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.bitonalconverter import BitonalConverter
    from aspose.foundation.io.bitwriter import BitWriter
    from dotnet.exceptions import ArgumentException
    from skiasharp import SKBitmap
    from skiasharp import SKColorType
else:
    BitonalConverter = _lazy_import(globals(), 'BitonalConverter', 'aspose.foundation.skia.images.bitonalconverter', 'BitonalConverter')
    BitWriter = _lazy_import(globals(), 'BitWriter', 'aspose.foundation.io.bitwriter', 'BitWriter')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    SKColorType = _lazy_import(globals(), 'SKColorType', 'skiasharp', 'SKColorType')


class ErrorDiffusionDithering:
    def __init__(self) -> None:
        self._x: int = 0
        self._y: int = 0
        self._width: int = 0
        self._height: int = 0
        self._stride: int = 0
        self.__threshold: int = 128

    def apply(self, sourceImage: SKBitmap) -> SKBitmap:
        self.check_source_format(sourceImage.color_type)

        # Prepare source data.
        self.prepare_source_data(sourceImage)
        bytes = sourceImage.bytes

        # Prepare destination image bytes and BitWriter associated with it.
        # C# integer division truncates toward zero and % takes the sign of
        # the dividend: both are worked on the magnitude and given the sign back.
        source_width = sourceImage.width
        sign = -1 if source_width < 0 else 1
        width_quotient = sign * (abs(source_width) // 8)
        width_remainder = sign * (abs(source_width) % 8)
        dest_data_stride = width_quotient + (1 if width_remainder > 0 else 0)
        dest_bytes = [0] * (self._height * dest_data_stride)
        writer = BitWriter(dest_bytes)

        # ptr only counts up from 0, so it is never a negative index
        ptr = 0
        offset = self._stride - self._width

        # Do the job:
        # For each line
        self._y = 0
        while self._y < self._height:
            writer.byte_index = self._y * dest_data_stride
            # For each pixel
            self._x = 0
            while self._x < self._width:
                self.process_pixel(bytes, writer, ptr)
                self._x += 1
                ptr += 1
            ptr += offset
            self._y += 1

        return BitonalConverter.create_bitmap_from_1_bpp_bytes(
            dest_bytes, sourceImage.width, sourceImage.height)

    @staticmethod
    def check_source_format(pixelFormat: SKColorType) -> None:
        if pixelFormat == SKColorType.Gray8:
            return

        raise ArgumentException("Unsupported pixel format")

    def diffuse(self, error: int, bytes: list[int], ptr: int) -> None:
        # abstract in C#: each subclass supplies the error diffusion
        raise NotImplementedError

    def prepare_source_data(self, sourceImage: SKBitmap) -> None:
        # get image size
        self._width = sourceImage.width
        self._height = sourceImage.height
        self._stride = self._width

    def process_pixel(self, bytes: list[int], writer: BitWriter, ptr: int) -> None:
        # pixel value
        v = bytes[ptr] & 0xFF
        # error value, set on both branches below

        # fill the next destination pixel
        if v >= (self.__threshold & 0xFF):
            bytes[ptr] = 255
            error = v - 255
        else:
            bytes[ptr] = 0
            error = v

        # Set correct bit in result 1bpp image.
        if (bytes[ptr] & 0xFF) == 255:
            writer.write_one_in_current_bit()
        writer.move_to_next_bit()

        # do error diffusion
        self.diffuse(error, bytes, ptr)

    @property
    def threshold_value(self) -> int:
        return self.__threshold

    @threshold_value.setter
    def threshold_value(self, value: int) -> None:
        self.__threshold = value
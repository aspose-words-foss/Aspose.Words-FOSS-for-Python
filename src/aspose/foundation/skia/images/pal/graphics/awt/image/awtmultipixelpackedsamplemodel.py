from __future__ import annotations
from typing import overload

from aspose.foundation.skia.images.pal.graphics.awt.image.awtsamplemodel import AwtSampleModel
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer import AwtDataBuffer
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferbyte import AwtDataBufferByte
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferushort import AwtDataBufferUShort
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferint import AwtDataBufferInt
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
else:
    AwtDataBuffer = _lazy_import(globals(), 'AwtDataBuffer', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer', 'AwtDataBuffer')
    AwtDataBufferType = _lazy_import(globals(), 'AwtDataBufferType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype', 'AwtDataBufferType')
    AwtDataBufferByte = _lazy_import(globals(), 'AwtDataBufferByte', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferbyte', 'AwtDataBufferByte')
    AwtDataBufferUShort = _lazy_import(globals(), 'AwtDataBufferUShort', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferushort', 'AwtDataBufferUShort')
    AwtDataBufferInt = _lazy_import(globals(), 'AwtDataBufferInt', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferint', 'AwtDataBufferInt')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


def _idiv(a: int, b: int) -> int:
    """C# integer division: truncates toward zero."""
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


class AwtMultiPixelPackedSampleModel(AwtSampleModel):

    @overload
    def __init__(self, dataType: AwtDataBufferType, w: int, h: int, numberOfBits: int, /) -> None: ...
    @overload
    def __init__(self, dataType: AwtDataBufferType, w: int, h: int, numberOfBits: int, scanlineStride: int, dataBitOffset: int, /) -> None: ...
    def __init__(self, dataType: AwtDataBufferType, w: int, h: int, numberOfBits: int, scanlineStride: int = ..., dataBitOffset: int = ..., /) -> None:
        if scanlineStride is ...:
            size = AwtDataBuffer.get_data_type_size(dataType)
            scanlineStride = _idiv(w * numberOfBits + size - 1, size)
        if dataBitOffset is ...:
            dataBitOffset = 0

        AwtSampleModel.__init__(self, dataType, w, h, 1)
        if dataType not in (AwtDataBufferType.Byte, AwtDataBufferType.Ushort, AwtDataBufferType.Int):
            raise ArgumentException("Unsupported data type " + dataType.name)

        self._data_type = dataType
        self.__pixel_bit_stride = numberOfBits
        self.__scanline_stride = scanlineStride
        self.__data_bit_offset = dataBitOffset
        self.__data_element_size = AwtDataBuffer.get_data_type_size(dataType)
        self.__pixels_per_data_element = _idiv(self.__data_element_size, numberOfBits)
        if self.__pixels_per_data_element * numberOfBits != self.__data_element_size:
            raise InvalidOperationException(
                "MultiPixelPackedSampleModel does not allow pixels to span data element boundaries")

        self.__bit_mask = (1 << numberOfBits) - 1

    def create_compatible_sample_model(self, w: int, h: int) -> AwtSampleModel:
        return AwtMultiPixelPackedSampleModel(self._data_type, w, h, self.__pixel_bit_stride)

    def create_data_buffer(self) -> AwtDataBuffer:
        data_buffer = None

        size = self.__scanline_stride * self._height
        if self._data_type == AwtDataBufferType.Byte:
            data_buffer = AwtDataBufferByte(size + _idiv(self.__data_bit_offset + 7, 8))
        elif self._data_type == AwtDataBufferType.Ushort:
            data_buffer = AwtDataBufferUShort(size + _idiv(self.__data_bit_offset + 15, 16))
        elif self._data_type == AwtDataBufferType.Int:
            data_buffer = AwtDataBufferInt(size + _idiv(self.__data_bit_offset + 31, 32))
        return data_buffer

    def create_subset_sample_model(self, bands: list[int]) -> AwtSampleModel:
        if bands is not None and len(bands) != 1:
            raise ArgumentException("MultiPixelPackedSampleModel has only one band.")

        return self.create_compatible_sample_model(self._width, self._height)

    @property
    def data_bit_offset(self) -> int:
        return self.__data_bit_offset

    def get_data_elements(self, x: int, y: int, obj: object, data: AwtDataBuffer) -> object:
        if x < 0 or y < 0 or x >= self._width or y >= self._height:
            raise ArgumentOutOfRangeException("Coordinate out of bounds!")

        buffer_type = self.transfer_type
        bitnum = self.__data_bit_offset + x * self.__pixel_bit_stride
        shift = self.__data_element_size - (bitnum & (self.__data_element_size - 1)) - self.__pixel_bit_stride

        if buffer_type == AwtDataBufferType.Byte:
            if obj is None:
                bdata = [0]
            else:
                bdata = obj
            element = data.get_elem(y * self.__scanline_stride + _idiv(bitnum, self.__data_element_size))
            bdata[0] = (((element >> shift) & self.__bit_mask) & 0xFF)
            obj = bdata
        elif buffer_type == AwtDataBufferType.Ushort:
            if obj is None:
                sdata = [0]
            else:
                sdata = obj
            element = data.get_elem(y * self.__scanline_stride + _idiv(bitnum, self.__data_element_size))
            value = (element >> shift) & self.__bit_mask
            sdata[0] = ((value + 2 ** 15) & 0xFFFF) - 2 ** 15
            obj = sdata
        elif buffer_type == AwtDataBufferType.Int:
            if obj is None:
                idata = [0]
            else:
                idata = obj
            element = data.get_elem(y * self.__scanline_stride + _idiv(bitnum, self.__data_element_size))
            idata[0] = (element >> shift) & self.__bit_mask
            obj = idata

        return obj

    def get_offset(self, x: int, y: int) -> int:
        offset = y * self.__scanline_stride
        offset += _idiv(x * self.__pixel_bit_stride + self.__data_bit_offset, self.__data_element_size)
        return offset

    def get_pixel(self, x: int, y: int, iArray: list[int], data: AwtDataBuffer) -> list[int]:
        if x < 0 or y < 0 or x >= self._width or y >= self._height:
            raise ArgumentOutOfRangeException("Coordinate out of bounds!")

        if iArray is not None:
            pixels = iArray
        else:
            pixels = [0] * self._num_bands

        bitnum = self.__data_bit_offset + x * self.__pixel_bit_stride
        element = data.get_elem(y * self.__scanline_stride + _idiv(bitnum, self.__data_element_size))
        shift = self.__data_element_size - (bitnum & (self.__data_element_size - 1)) - self.__pixel_bit_stride
        pixels[0] = (element >> shift) & self.__bit_mask
        return pixels

    def get_sample(self, x: int, y: int, b: int, data: AwtDataBuffer) -> int:
        # 'b' must be 0
        if x < 0 or y < 0 or x >= self._width or y >= self._height or b != 0:
            raise ArgumentOutOfRangeException("Coordinate out of bounds!")

        bitnum = self.__data_bit_offset + x * self.__pixel_bit_stride
        element = data.get_elem(y * self.__scanline_stride + _idiv(bitnum, self.__data_element_size))
        shift = self.__data_element_size - (bitnum & (self.__data_element_size - 1)) - self.__pixel_bit_stride
        return (element >> shift) & self.__bit_mask

    def get_sample_size(self, band: int) -> int:
        return self.__pixel_bit_stride

    @property
    def num_data_elements(self) -> int:
        return 1

    @property
    def pixel_bit_stride(self) -> int:
        return self.__pixel_bit_stride

    @property
    def sample_size(self) -> list[int]:
        sample_size = [self.__pixel_bit_stride]
        return sample_size

    @property
    def scanline_stride(self) -> int:
        return self.__scanline_stride

    def set_sample(self, x: int, y: int, b: int, s: int, data: AwtDataBuffer) -> None:
        # 'b' must be 0
        if x < 0 or y < 0 or x >= self._width or y >= self._height or b != 0:
            raise ArgumentOutOfRangeException("Coordinate out of bounds!")

        bitnum = self.__data_bit_offset + x * self.__pixel_bit_stride
        index = y * self.__scanline_stride + _idiv(bitnum, self.__data_element_size)
        shift = self.__data_element_size - (bitnum & (self.__data_element_size - 1)) - self.__pixel_bit_stride
        element = data.get_elem(index)
        element &= ~(self.__bit_mask << shift)
        element |= (s & self.__bit_mask) << shift
        data.set_elem(index, element)

    @property
    def transfer_type(self) -> AwtDataBufferType:
        if self.__pixel_bit_stride > 16:
            return AwtDataBufferType.Int
        elif self.__pixel_bit_stride > 8:
            return AwtDataBufferType.Ushort
        else:
            return AwtDataBufferType.Byte
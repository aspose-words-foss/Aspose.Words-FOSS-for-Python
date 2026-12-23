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
    from dotnet.exceptions import IndexOutOfRangeException
else:
    AwtDataBuffer = _lazy_import(globals(), 'AwtDataBuffer', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer', 'AwtDataBuffer')
    AwtDataBufferType = _lazy_import(globals(), 'AwtDataBufferType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype', 'AwtDataBufferType')
    AwtDataBufferByte = _lazy_import(globals(), 'AwtDataBufferByte', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferbyte', 'AwtDataBufferByte')
    AwtDataBufferUShort = _lazy_import(globals(), 'AwtDataBufferUShort', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferushort', 'AwtDataBufferUShort')
    AwtDataBufferInt = _lazy_import(globals(), 'AwtDataBufferInt', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferint', 'AwtDataBufferInt')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


def _int32(value: int) -> int:
    return ((value + 2**31) & 0xFFFFFFFF) - 2**31


def _int16(value: int) -> int:
    return ((value + 2**15) & 0xFFFF) - 2**15


def _element(items: list[int], index: int) -> int:
    if not 0 <= index < len(items):
        raise IndexOutOfRangeException()
    return items[index]


class AwtSinglePixelPackedSampleModel(AwtSampleModel):

    @overload
    def __init__(self, dataType: AwtDataBufferType, w: int, h: int, bitMasks: list[int], /) -> None: ...
    @overload
    def __init__(self, dataType: AwtDataBufferType, w: int, h: int, scanlineStride: int, bitMasks: list[int], /) -> None: ...
    def __init__(self, dataType: AwtDataBufferType, w: int, h: int, bitMasks: list[int] | int, bitMasks_5: list[int] = ..., /) -> None:
        if bitMasks_5 is ...:
            scanline_stride = w
            masks = bitMasks
        else:
            scanline_stride = bitMasks
            masks = bitMasks_5

        if dataType != AwtDataBufferType.Byte and dataType != AwtDataBufferType.Ushort and dataType != AwtDataBufferType.Int:
            raise ArgumentException("Unsupported data type " + dataType.name)

        super().__init__(dataType, w, h, len(masks))

        self._data_type = dataType
        self.__bit_masks: list[int] = list(masks)
        self.__scanline_stride: int = scanline_stride

        self.__bit_offsets: list[int] = [0] * self._num_bands
        self.__bit_sizes: list[int] = [0] * self._num_bands

        max_mask = _int32((1 << AwtDataBuffer.get_data_type_size(dataType)) - 1)

        self.__max_bit_size: int = 0
        for i in range(self._num_bands):
            bit_offset = 0
            bit_size = 0
            self.__bit_masks[i] &= max_mask
            mask = self.__bit_masks[i]
            if mask != 0:
                while (mask & 1) == 0:
                    mask = mask >> 1
                    bit_offset += 1
                while (mask & 1) == 1:
                    mask = mask >> 1
                    bit_size += 1
                if mask != 0:
                    raise ArgumentException(f"Mask {masks[i]} must be contiguous")
            self.__bit_offsets[i] = bit_offset
            self.__bit_sizes[i] = bit_size
            if bit_size > self.__max_bit_size:
                self.__max_bit_size = bit_size

    @property
    def buffer_size(self) -> int:
        return self.__scanline_stride * (self._height - 1) + self._width

    def create_data_buffer(self) -> AwtDataBuffer:
        data_buffer = None

        size = _int32(self.buffer_size)
        if self._data_type == AwtDataBufferType.Byte:
            data_buffer = AwtDataBufferByte(size)
        elif self._data_type == AwtDataBufferType.Ushort:
            data_buffer = AwtDataBufferUShort(size)
        elif self._data_type == AwtDataBufferType.Int:
            data_buffer = AwtDataBufferInt(size)
        else:
            raise ArgumentException("Unexpected data type")
        return data_buffer

    def create_subset_sample_model(self, bands: list[int]) -> AwtSampleModel:
        if len(bands) > self._num_bands:
            raise ArgumentException(f"There are only {self._num_bands} bands")

        new_bit_masks = [0] * len(bands)
        for i in range(len(bands)):
            new_bit_masks[i] = _element(self.__bit_masks, bands[i])

        return AwtSinglePixelPackedSampleModel(self._data_type, self._width, self._height, self.__scanline_stride, new_bit_masks)

    def get_data_elements(self, x: int, y: int, obj: object, data: AwtDataBuffer) -> object:
        if (x < 0) or (y < 0) or (x >= self._width) or (y >= self._height):
            raise ArgumentOutOfRangeException("Coordinate out of bounds!")

        kind = self.transfer_type

        if kind == AwtDataBufferType.Byte:
            if obj is None:
                bdata = [0]
            else:
                bdata = obj
            bdata[0] = data.get_elem(y * self.__scanline_stride + x) & 0xFF
            obj = bdata
        elif kind == AwtDataBufferType.Ushort:
            if obj is None:
                sdata = [0]
            else:
                sdata = obj
            sdata[0] = _int16(data.get_elem(y * self.__scanline_stride + x))
            obj = sdata
        elif kind == AwtDataBufferType.Int:
            if obj is None:
                idata = [0]
            else:
                idata = obj
            idata[0] = data.get_elem(y * self.__scanline_stride + x)
            obj = idata
        else:
            raise ArgumentException("Unexpected data type")

        return obj

    def get_offset(self, x: int, y: int) -> int:
        offset = y * self.__scanline_stride + x
        return offset

    def get_sample(self, x: int, y: int, b: int, data: AwtDataBuffer) -> int:
        if (x < 0) or (y < 0) or (x >= self._width) or (y >= self._height):
            raise ArgumentOutOfRangeException("Coordinate out of bounds!")

        sample = data.get_elem(y * self.__scanline_stride + x)
        mask = _element(self.__bit_masks, b)
        offset = _element(self.__bit_offsets, b)
        return (sample & mask) >> (offset & 31)

    def get_sample_size(self, band: int) -> int:
        return _element(self.__bit_sizes, band)

    @property
    def num_data_elements(self) -> int:
        return 1

    @property
    def sample_size(self) -> list[int]:
        return list(self.__bit_sizes)

    @property
    def scanline_stride(self) -> int:
        return self.__scanline_stride

    def set_sample(self, x: int, y: int, b: int, s: int, data: AwtDataBuffer) -> None:
        if (x < 0) or (y < 0) or (x >= self._width) or (y >= self._height):
            raise ArgumentOutOfRangeException("Coordinate out of bounds!")

        index = y * self.__scanline_stride + x
        mask = _element(self.__bit_masks, b)
        offset = _element(self.__bit_offsets, b)
        value = data.get_elem(index)
        value &= ~mask
        value |= _int32(s << (offset & 31)) & mask
        data.set_elem(index, value)
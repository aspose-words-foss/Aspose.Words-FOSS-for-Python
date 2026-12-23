from __future__ import annotations
from typing import overload

from aspose.foundation.skia.images.pal.graphics.awt.image.awtsamplemodel import AwtSampleModel
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer import AwtDataBuffer
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferbyte import AwtDataBufferByte
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferushort import AwtDataBufferUShort
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffershort import AwtDataBufferShort
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferint import AwtDataBufferInt
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferfloat import AwtDataBufferFloat
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferdouble import AwtDataBufferDouble
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    AwtDataBuffer = _lazy_import(globals(), 'AwtDataBuffer', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer', 'AwtDataBuffer')
    AwtDataBufferType = _lazy_import(globals(), 'AwtDataBufferType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype', 'AwtDataBufferType')
    AwtDataBufferByte = _lazy_import(globals(), 'AwtDataBufferByte', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferbyte', 'AwtDataBufferByte')
    AwtDataBufferUShort = _lazy_import(globals(), 'AwtDataBufferUShort', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferushort', 'AwtDataBufferUShort')
    AwtDataBufferShort = _lazy_import(globals(), 'AwtDataBufferShort', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffershort', 'AwtDataBufferShort')
    AwtDataBufferInt = _lazy_import(globals(), 'AwtDataBufferInt', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferint', 'AwtDataBufferInt')
    AwtDataBufferFloat = _lazy_import(globals(), 'AwtDataBufferFloat', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferfloat', 'AwtDataBufferFloat')
    AwtDataBufferDouble = _lazy_import(globals(), 'AwtDataBufferDouble', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabufferdouble', 'AwtDataBufferDouble')


def _at(xs, i):
    if not 0 <= i < len(xs):
        raise IndexOutOfRangeException()
    return xs[i]


def _cs_div(a: int, b: int) -> int:
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b > 0) else -q


class AwtComponentSampleModel(AwtSampleModel):
    @overload
    def __init__(self, dataType: AwtDataBufferType, w: int, h: int, pixelStride: int, scanlineStride: int, bankIndices: list[int], bandOffsets: list[int], /) -> None: ...
    @overload
    def __init__(self, dataType: AwtDataBufferType, w: int, h: int, pixelStride: int, scanlineStride: int, bandOffsets: list[int], /) -> None: ...
    def __init__(self, dataType: AwtDataBufferType, w: int, h: int, pixelStride: int, scanlineStride: int, bankIndices: list[int], bandOffsets: list[int] = ..., /) -> None:
        if bandOffsets is ...:
            # six-argument form: the sixth argument is the band offsets
            super().__init__(dataType, w, h, len(bankIndices))
            self._num_banks = 1
            self._data_type = dataType
            self._pixel_stride = pixelStride
            self._scanline_stride = scanlineStride
            self._band_offsets = list(bankIndices)
            self._num_bands = len(self._band_offsets)
            if pixelStride < 0:
                raise ArgumentException("Pixel stride must be >= 0")
            if scanlineStride < 0:
                raise ArgumentException("Scanline stride must be >= 0")
            if self._num_bands < 1:
                raise ArgumentException("Must have at least one band.")
            if (dataType < AwtDataBufferType.Byte) or (dataType > AwtDataBufferType.Double):
                raise ArgumentException("Unsupported dataType.")
            self._bank_indices = [0] * self._num_bands
        else:
            super().__init__(dataType, w, h, len(bandOffsets))
            self._num_banks = 1
            self._data_type = dataType
            self._pixel_stride = pixelStride
            self._scanline_stride = scanlineStride
            self._band_offsets = list(bandOffsets)
            self._bank_indices = list(bankIndices)
            self._num_bands = 1
            if pixelStride < 0:
                raise ArgumentException("Pixel stride must be >= 0")
            # TODO - bug 4296691 - remove this check
            if scanlineStride < 0:
                raise ArgumentException("Scanline stride must be >= 0")
            if (dataType < AwtDataBufferType.Byte) or (dataType > AwtDataBufferType.Double):
                raise ArgumentException("Unsupported dataType.")
            max_bank = _at(self._bank_indices, 0)
            if max_bank < 0:
                raise ArgumentException(f"Index of bank 0 is less than 0 ({max_bank})")
            for i in range(1, len(self._bank_indices)):
                if self._bank_indices[i] > max_bank:
                    max_bank = self._bank_indices[i]
                elif self._bank_indices[i] < 0:
                    raise ArgumentException(f"Index of bank {i} is less than 0 ({max_bank})")
            self._num_banks = max_bank + 1
            self._num_bands = len(self._band_offsets)
            if len(self._band_offsets) != len(self._bank_indices):
                raise ArgumentException("Length of bandOffsets must equal Length of bankIndices.")

    @property
    def band_offsets(self) -> list[int]:
        return self._band_offsets

    @property
    def bank_indices(self) -> list[int]:
        return self._bank_indices

    def create_data_buffer(self) -> AwtDataBuffer:
        data_buffer = None
        size = self.get_buffer_size()
        if self._data_type == AwtDataBufferType.Byte:
            data_buffer = AwtDataBufferByte(size, self._num_banks)
        elif self._data_type == AwtDataBufferType.Ushort:
            data_buffer = AwtDataBufferUShort(size, self._num_banks)
        elif self._data_type == AwtDataBufferType.Short:
            data_buffer = AwtDataBufferShort(size, self._num_banks)
        elif self._data_type == AwtDataBufferType.Int:
            data_buffer = AwtDataBufferInt(size, self._num_banks)
        elif self._data_type == AwtDataBufferType.Float:
            data_buffer = AwtDataBufferFloat(size, self._num_banks)
        elif self._data_type == AwtDataBufferType.Double:
            data_buffer = AwtDataBufferDouble(size, self._num_banks)
        else:
            raise ArgumentException("Unexpected data type.")
        return data_buffer

    def create_subset_sample_model(self, bands: list[int]) -> AwtSampleModel:
        if len(bands) > len(self._bank_indices):
            raise ArgumentException(f"There are only {len(self._bank_indices)} bands")
        new_bank_indices = [0] * len(bands)
        new_band_offsets = [0] * len(bands)
        for i in range(len(bands)):
            new_bank_indices[i] = _at(self._bank_indices, bands[i])
            new_band_offsets[i] = _at(self._band_offsets, bands[i])
        return AwtComponentSampleModel(self._data_type, self._width, self._height, self._pixel_stride, self._scanline_stride, new_bank_indices, new_band_offsets)

    def get_buffer_size(self) -> int:
        max_band_off = _at(self._band_offsets, 0)
        for i in range(1, len(self._band_offsets)):
            max_band_off = max(max_band_off, self._band_offsets[i])

        if max_band_off < 0 or max_band_off > (2147483647 - 1):
            raise ArgumentException("Invalid band offset")

        if self._pixel_stride < 0 or self._pixel_stride > _cs_div(2147483647, self._width):
            raise ArgumentException("Invalid pixel stride")

        if self._scanline_stride < 0 or self._scanline_stride > _cs_div(2147483647, self._height):
            raise ArgumentException("Invalid scanline stride")

        size = max_band_off + 1
        val = self._pixel_stride * (self._width - 1)

        if val > (2147483647 - size):
            raise ArgumentException("Invalid pixel stride")

        size += val
        val = self._scanline_stride * (self._height - 1)

        if val > (2147483647 - size):
            raise ArgumentException("Invalid scan stride")

        size += val
        return size

    def get_data_elements(self, x: int, y: int, obj: object, data: AwtDataBuffer) -> object:
        if (x < 0) or (y < 0) or (x >= self._width) or (y >= self._height):
            raise ArgumentOutOfRangeException("Coordinate out of bounds!")

        buf_type = self.transfer_type
        num_data_elems = self.num_data_elements
        pixel_offset = y * self._scanline_stride + x * self._pixel_stride

        if buf_type == AwtDataBufferType.Byte:
            if obj is None:
                bdata = [0] * num_data_elems
            else:
                bdata = obj
            for i in range(num_data_elems):
                v = data.get_elem(_at(self._bank_indices, i), pixel_offset + _at(self._band_offsets, i))
                bdata[i] = v & 0xFF
            obj = bdata
        elif buf_type == AwtDataBufferType.Ushort or buf_type == AwtDataBufferType.Short:
            if obj is None:
                sdata = [0] * num_data_elems
            else:
                sdata = obj
            for i in range(num_data_elems):
                v = data.get_elem(_at(self._bank_indices, i), pixel_offset + _at(self._band_offsets, i))
                sdata[i] = ((v + 32768) & 0xFFFF) - 32768
            obj = sdata
        elif buf_type == AwtDataBufferType.Int:
            if obj is None:
                idata = [0] * num_data_elems
            else:
                idata = obj
            for i in range(num_data_elems):
                idata[i] = data.get_elem(_at(self._bank_indices, i), pixel_offset + _at(self._band_offsets, i))
            obj = idata
        elif buf_type == AwtDataBufferType.Float:
            if obj is None:
                fdata = [0.0] * num_data_elems
            else:
                fdata = obj
            for i in range(num_data_elems):
                fdata[i] = data.get_elem_float(_at(self._bank_indices, i), pixel_offset + _at(self._band_offsets, i))
            obj = fdata
        elif buf_type == AwtDataBufferType.Double:
            if obj is None:
                ddata = [0.0] * num_data_elems
            else:
                ddata = obj
            for i in range(num_data_elems):
                ddata[i] = data.get_elem_double(_at(self._bank_indices, i), pixel_offset + _at(self._band_offsets, i))
            obj = ddata
        else:
            raise ArgumentException("Unexpected data type.")

        return obj

    def get_offset(self, x: int, y: int) -> int:
        offset = y * self._scanline_stride + x * self._pixel_stride + _at(self._band_offsets, 0)
        return offset

    def get_pixel(self, x: int, y: int, iArray: list[int], data: AwtDataBuffer) -> list[int]:
        if (x < 0) or (y < 0) or (x >= self._width) or (y >= self._height):
            raise ArgumentOutOfRangeException("Coordinate out of bounds!")

        if iArray is not None:
            pixels = iArray
        else:
            pixels = [0] * self._num_bands

        pixel_offset = y * self._scanline_stride + x * self._pixel_stride
        for i in range(self._num_bands):
            pixels[i] = data.get_elem(_at(self._bank_indices, i), pixel_offset + _at(self._band_offsets, i))

        return pixels

    def get_sample(self, x: int, y: int, b: int, data: AwtDataBuffer) -> int:
        if (x < 0) or (y < 0) or (x >= self._width) or (y >= self._height):
            raise ArgumentOutOfRangeException("Coordinate out of bounds!")

        sample = data.get_elem(_at(self._bank_indices, b), y * self._scanline_stride + x * self._pixel_stride + _at(self._band_offsets, b))
        return sample

    def get_sample_size(self, band: int) -> int:
        return AwtDataBuffer.get_data_type_size(self._data_type)

    @property
    def num_data_elements(self) -> int:
        return self.num_bands

    @property
    def pixel_stride(self) -> int:
        return self._pixel_stride

    @property
    def sample_size(self) -> list[int]:
        sample_size = [0] * self._num_bands
        size_in_bits = self.get_sample_size(0)
        for i in range(self._num_bands):
            sample_size[i] = size_in_bits
        return sample_size

    @property
    def scanline_stride(self) -> int:
        return self._scanline_stride

    def set_sample(self, x: int, y: int, b: int, s: int, data: AwtDataBuffer) -> None:
        if (x < 0) or (y < 0) or (x >= self._width) or (y >= self._height):
            raise ArgumentOutOfRangeException("Coordinate out of bounds!")

        data.set_elem(_at(self._bank_indices, b), y * self._scanline_stride + x * self._pixel_stride + _at(self._band_offsets, b), s)
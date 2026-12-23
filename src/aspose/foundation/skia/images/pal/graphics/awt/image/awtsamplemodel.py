from __future__ import annotations

import math
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer import AwtDataBuffer
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import NotImplementedException
else:
    AwtDataBufferType = _lazy_import(globals(), 'AwtDataBufferType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype', 'AwtDataBufferType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')


def _load(arr, index: int):
    if not 0 <= index < len(arr):
        raise IndexOutOfRangeException()
    return arr[index]


def _store(arr, index: int, value) -> None:
    if not 0 <= index < len(arr):
        raise IndexOutOfRangeException()
    arr[index] = value


def _double_to_int(v: float) -> int:
    if math.isnan(v):
        return 0
    if v >= 2147483647:
        return 2147483647
    if v <= -2147483648:
        return -2147483648
    return int(v)


class AwtSampleModel:
    def __init__(self, dataType: AwtDataBufferType, w: int, h: int, numBands: int) -> None:
        size = w * h
        if w <= 0 or h <= 0:
            raise ArgumentException(f"Width ({w}) and height ({h}) must be > 0")

        if size >= 2147483647:
            raise ArgumentException(f"Dimensions (width={w} height={h}) are too large")

        if dataType < AwtDataBufferType.Byte or (
            dataType > AwtDataBufferType.Double and dataType != AwtDataBufferType.Undefined
        ):
            raise ArgumentException("Unsupported dataType: " + dataType.name)

        if numBands <= 0:
            raise ArgumentException("Number of bands must be > 0")

        self._data_type: AwtDataBufferType = dataType
        self._width: int = w
        self._height: int = h
        self._num_bands: int = numBands

    def _outside_region(self, x: int, y: int, w: int, h: int) -> bool:
        x1 = x + w
        y1 = y + h
        return (
            x < 0
            or x >= self._width
            or w > self._width
            or x1 < 0
            or x1 > self._width
            or y < 0
            or y >= self._height
            or h > self._height
            or y1 < 0
            or y1 > self._height
        )

    def create_compatible_sample_model(self, w: int, h: int) -> AwtSampleModel:
        raise NotImplementedException()

    def create_data_buffer(self) -> AwtDataBuffer:
        raise NotImplementedError

    def create_subset_sample_model(self, bands: list[int]) -> AwtSampleModel:
        raise NotImplementedError

    @property
    def data_type(self) -> AwtDataBufferType:
        return self._data_type

    def get_data_elements(self, x: int, y: int, obj: object, data: AwtDataBuffer) -> object:
        raise NotImplementedError

    def get_pixel(self, x: int, y: int, iArray: list[int], data: AwtDataBuffer) -> list[int]:
        if iArray is not None:
            pixels = iArray
        else:
            pixels = [0] * self._num_bands

        for i in range(self._num_bands):
            _store(pixels, i, self.get_sample(x, y, i, data))

        return pixels

    @overload
    def get_pixels(self, x: int, y: int, w: int, h: int, iArray: list[int], data: AwtDataBuffer, /) -> list[int]: ...
    @overload
    def get_pixels(self, x: int, y: int, w: int, h: int, dArray: list[float], data: AwtDataBuffer, /) -> list[float]: ...
    def get_pixels(self, x: int, y: int, w: int, h: int, iArray: list[int] | list[float], data: AwtDataBuffer, /) -> list[int] | list[float]:
        offset = 0
        x1 = x + w
        y1 = y + h

        if self._outside_region(x, y, w, h):
            raise ArgumentOutOfRangeException("Invalid coordinates.")

        is_float = iArray is not None and len(iArray) > 0 and isinstance(iArray[0], float)

        if iArray is not None:
            pixels = iArray
        else:
            pixels = [0] * (self._num_bands * w * h)

        for i in range(y, y1):
            for j in range(x, x1):
                for k in range(self._num_bands):
                    if is_float:
                        value = self.get_sample_double(j, i, k, data)
                    else:
                        value = self.get_sample(j, i, k, data)
                    _store(pixels, offset, value)
                    offset += 1

        return pixels

    def get_sample(self, x: int, y: int, b: int, data: AwtDataBuffer) -> int:
        raise NotImplementedError

    def get_sample_double(self, x: int, y: int, b: int, data: AwtDataBuffer) -> float:
        sample: float
        sample = float(self.get_sample(x, y, b, data))
        return sample

    def get_sample_float(self, x: int, y: int, b: int, data: AwtDataBuffer) -> float:
        sample: float
        sample = float(self.get_sample(x, y, b, data))
        return sample

    def get_sample_size(self, band: int) -> int:
        raise NotImplementedError

    @property
    def height(self) -> int:
        return self._height

    @property
    def num_bands(self) -> int:
        return self._num_bands

    @property
    def num_data_elements(self) -> int:
        raise NotImplementedError

    @property
    def sample_size(self) -> list[int]:
        raise NotImplementedError

    @overload
    def set_pixels(self, x: int, y: int, w: int, h: int, iArray: list[int], data: AwtDataBuffer, /) -> None: ...
    @overload
    def set_pixels(self, x: int, y: int, w: int, h: int, dArray: list[float], data: AwtDataBuffer, /) -> None: ...
    def set_pixels(self, x: int, y: int, w: int, h: int, iArray: list[int] | list[float], data: AwtDataBuffer, /) -> None:
        offset = 0
        x1 = x + w
        y1 = y + h

        if self._outside_region(x, y, w, h):
            raise ArgumentOutOfRangeException("Invalid coordinates.")

        for i in range(y, y1):
            for j in range(x, x1):
                for k in range(self._num_bands):
                    value = _load(iArray, offset)
                    offset += 1
                    self.set_sample(j, i, k, value, data)

    @overload
    def set_sample(self, x: int, y: int, b: int, s: float, data: AwtDataBuffer, /) -> None: ...
    @overload
    def set_sample(self, x: int, y: int, b: int, s: int, data: AwtDataBuffer, /) -> None: ...
    def set_sample(self, x: int, y: int, b: int, s: float | int, data: AwtDataBuffer, /) -> None:
        if isinstance(s, float):
            sample = _double_to_int(s)
            self.set_sample(x, y, b, sample, data)
            return
        raise NotImplementedError

    @property
    def transfer_type(self) -> AwtDataBufferType:
        return self._data_type

    @property
    def width(self) -> int:
        return self._width
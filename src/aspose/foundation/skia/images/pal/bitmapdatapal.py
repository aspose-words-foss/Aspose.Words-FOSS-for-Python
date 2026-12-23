from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.foundation.drawing.drcolor import DrColor
    from skiasharp import SKBitmap
    from skiasharp import SKColor
else:
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    SKColor = _lazy_import(globals(), 'SKColor', 'skiasharp', 'SKColor')


def _wrap_int32(value: int) -> int:
    # C# int arithmetic is unchecked: the result keeps its low 32 bits.
    return ((value + 2**31) & 0xFFFFFFFF) - 2**31


def _array_get(items, index: int):
    # C# array indexing needs 0 <= index < Length; a negative index is not
    # counted from the end, it throws.
    if not 0 <= index < len(items):
        raise IndexOutOfRangeException()
    return items[index]


def _array_set(items, index: int, value) -> None:
    if not 0 <= index < len(items):
        raise IndexOutOfRangeException()
    items[index] = value


class BitmapDataPal:
    def __init__(self, bitmap: SKBitmap) -> None:
        self.__bitmap: SKBitmap = bitmap
        self.__pixel_data: list[SKColor] = self.__bitmap.pixels
        self.__argb_data: list[int] | None = None

    @property
    def argb_data(self) -> list[int]:
        # Four bytes per pixel, in memory order B, G, R, A.
        if self.__argb_data is None:
            self.__argb_data = [0] * (len(self.__pixel_data) * 4)
            for i in range(len(self.__pixel_data)):
                j = i * 4
                self.__argb_data[j + 3] = self.__pixel_data[i].alpha
                self.__argb_data[j + 2] = self.__pixel_data[i].red
                self.__argb_data[j + 1] = self.__pixel_data[i].green
                self.__argb_data[j + 0] = self.__pixel_data[i].blue
        return self.__argb_data

    def get_a(self, i: int) -> int:
        if self.__argb_data is not None:
            return _array_get(self.__argb_data, self.get_argb_index_a(i))
        return _array_get(self.__pixel_data, i).alpha

    def get_argb(self, i: int) -> int:
        if self.__argb_data is not None:
            return DrColor(
                _array_get(self.__argb_data, self.get_argb_index_a(i)),
                _array_get(self.__argb_data, self.get_argb_index_r(i)),
                _array_get(self.__argb_data, self.get_argb_index_g(i)),
                _array_get(self.__argb_data, self.get_argb_index_b(i)),
            ).to_argb()
        pixel = _array_get(self.__pixel_data, i)
        color = DrColor(pixel.alpha, pixel.red, pixel.green, pixel.blue)
        return color.to_argb()

    def get_argb_index_a(self, i: int) -> int:
        return _wrap_int32(i * 4 + 3)

    def get_argb_index_b(self, i: int) -> int:
        return _wrap_int32(i * 4)

    def get_argb_index_g(self, i: int) -> int:
        return _wrap_int32(i * 4 + 1)

    def get_argb_index_r(self, i: int) -> int:
        return _wrap_int32(i * 4 + 2)

    def get_b(self, i: int) -> int:
        if self.__argb_data is not None:
            return _array_get(self.__argb_data, self.get_argb_index_b(i))
        return _array_get(self.__pixel_data, i).blue

    def get_g(self, i: int) -> int:
        if self.__argb_data is not None:
            return _array_get(self.__argb_data, self.get_argb_index_g(i))
        return _array_get(self.__pixel_data, i).green

    def get_pixel_count(self) -> int:
        return len(self.__pixel_data)

    def get_r(self, i: int) -> int:
        if self.__argb_data is not None:
            return _array_get(self.__argb_data, self.get_argb_index_r(i))
        return _array_get(self.__pixel_data, i).red

    def set_a(self, i: int, alpha: int) -> None:
        r = self.get_r(i)
        g = self.get_g(i)
        b = self.get_b(i)
        self.set_argb(i, alpha, r, g, b)

    @overload
    def set_argb(self, i: int, a: int, r: int, g: int, b: int, /) -> None: ...
    @overload
    def set_argb(self, i: int, argb: int, /) -> None: ...
    def set_argb(self, i: int, a: int, r: int = ..., g: int = ..., b: int = ..., /) -> None:
        if r is ...:
            # SetArgb(int i, int argb): the packed value arrives as `a`.
            if self.__argb_data is not None:
                color = DrColor(a)
                _array_set(self.__argb_data, self.get_argb_index_a(i), color.a & 0xFF)
                _array_set(self.__argb_data, self.get_argb_index_r(i), color.r & 0xFF)
                _array_set(self.__argb_data, self.get_argb_index_g(i), color.g & 0xFF)
                _array_set(self.__argb_data, self.get_argb_index_b(i), color.b & 0xFF)
                return
            _array_set(self.__pixel_data, i, SKColor(a & 0xFFFFFFFF))
            return
        # SetArgb(int i, int a, int r, int g, int b)
        if self.__argb_data is not None:
            _array_set(self.__argb_data, self.get_argb_index_a(i), a & 0xFF)
            _array_set(self.__argb_data, self.get_argb_index_r(i), r & 0xFF)
            _array_set(self.__argb_data, self.get_argb_index_g(i), g & 0xFF)
            _array_set(self.__argb_data, self.get_argb_index_b(i), b & 0xFF)
            return
        color = SKColor(r & 0xFF, g & 0xFF, b & 0xFF, a & 0xFF)
        _array_set(self.__pixel_data, i, color)

    def unlock_bits(self) -> None:
        if self.__argb_data is not None:
            for i in range(len(self.__pixel_data)):
                j = i * 4
                self.__pixel_data[i] = SKColor(
                    self.__argb_data[j + 2],
                    self.__argb_data[j + 1],
                    self.__argb_data[j + 0],
                    self.__argb_data[j + 3],
                )
        self.__bitmap.pixels = self.__pixel_data

    def __getitem__(self, i: int) -> int:
        return self.get_argb(i)

    def __setitem__(self, i: int, value: int) -> None:
        self.set_argb(i, value)
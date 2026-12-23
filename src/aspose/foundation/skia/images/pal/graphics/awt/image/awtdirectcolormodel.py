from __future__ import annotations
import math
import struct
from typing import overload

from aspose.foundation.skia.images.pal.graphics.awt.image.awtpackedcolormodel import AwtPackedColorModel
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolormodel import AwtColorModel
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspace import AwtColorSpace
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
    from aspose.foundation.skia.images.pal.graphics.awt.image.awttransparency import AwtTransparency
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import NotImplementedException
else:
    AwtColorModel = _lazy_import(globals(), 'AwtColorModel', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolormodel', 'AwtColorModel')
    AwtDataBufferType = _lazy_import(globals(), 'AwtDataBufferType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype', 'AwtDataBufferType')
    AwtTransparency = _lazy_import(globals(), 'AwtTransparency', 'aspose.foundation.skia.images.pal.graphics.awt.image.awttransparency', 'AwtTransparency')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')


_SINGLE = struct.Struct("<f")


def _f32(value: float) -> float:
    # rounds to single precision, as C# float arithmetic does
    return _SINGLE.unpack(_SINGLE.pack(float(value)))[0]


def _fadd(x: float, y: float) -> float:
    return _f32(_f32(x) + _f32(y))


def _fmul(x: float, y: float) -> float:
    return _f32(_f32(x) * _f32(y))


def _fdiv(x: float, y: float) -> float:
    x = _f32(x)
    y = _f32(y)
    if y == 0.0:
        # IEEE division by zero gives an infinity or a NaN, as in C#
        if x == 0.0 or x != x:
            return math.nan
        return math.copysign(math.inf, x) * math.copysign(1.0, y)
    return _f32(x / y)


def _int32(value: int) -> int:
    # C# int arithmetic wraps around to 32 bits
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _to_int32(value: float) -> int:
    # C# (int) of a float: truncates toward zero, saturates, NaN gives 0
    if value != value:
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


def _scale_to_255(value: float) -> int:
    # (int)(value * 255.0f + 0.5f)
    return _to_int32(_fadd(_fmul(value, 255.0), 0.5))


def _arr_get(xs, index: int):
    # C# array read: an index outside 0..Length-1, a negative one too, throws
    if not 0 <= index < len(xs):
        raise IndexOutOfRangeException()
    return xs[index]


def _arr_set(xs, index: int, value) -> None:
    if not 0 <= index < len(xs):
        raise IndexOutOfRangeException()
    xs[index] = value


class AwtDirectColorModel(AwtPackedColorModel):
    def __init__(self, space: AwtColorSpace, bits: int, rmask: int, gmask: int, bmask: int, amask: int, isAlphaPremultiplied: bool, transferType: AwtDataBufferType) -> None:
        # C# zero-initializes the fields before the base constructor runs
        self.__red_mask: int = 0
        self.__green_mask: int = 0
        self.__blue_mask: int = 0
        self.__alpha_mask: int = 0
        self.__red_offset: int = 0
        self.__green_offset: int = 0
        self.__blue_offset: int = 0
        self.__alpha_offset: int = 0
        self.__red_scale: int = 0
        self.__green_scale: int = 0
        self.__blue_scale: int = 0
        self.__alpha_scale: int = 0
        self.__is_linear_rgb: bool = False
        self.__l_rgb_precision: int = 0
        self.__to_s_rgb_8_lut: list[int] = None
        self.__from_s_rgb_8_lut_8: list[int] = None
        self.__froms_rgb_8_lut_16: list[int] = None
        super().__init__(space, bits, rmask, gmask, bmask, amask, isAlphaPremultiplied,
                         AwtTransparency.Opaque if amask == 0 else AwtTransparency.Translucent,
                         transferType)
        if AwtColorModel.is_linear_rgb_space(self._color_space):
            self.__is_linear_rgb = True
            if self._max_bits <= 8:
                self.__l_rgb_precision = 8
                self.__to_s_rgb_8_lut = AwtColorModel.get_linear_rgb_8_tos_rgb_8_lut()
                self.__from_s_rgb_8_lut_8 = AwtColorModel.gets_rgb_8_to_linear_rgb_8_lut()
            else:
                self.__l_rgb_precision = 16
                self.__to_s_rgb_8_lut = AwtColorModel.get_linear_rgb_16_tos_rgb_8_lut()
                self.__froms_rgb_8_lut_16 = AwtColorModel.gets_rgb_8_to_linear_rgb_16_lut()
        elif not self._is_srgb:
            for i in range(3):
                # the super constructor checks that space is TYPE_RGB; here min and max must be 0.0 and 1.0
                if space.get_min_value(i) != 0.0 or space.get_max_value(i) != 1.0:
                    raise ArgumentException("Illegal min/max RGB component value")
        self.set_fields()

    def get_alpha(self, pixel: int) -> int:
        if not self._supports_alpha:
            return 255
        a = (pixel & self._mask_array[3]) >> self._mask_offsets[3]
        if self._scale_factors[3] != 1.0:
            a = _to_int32(_fadd(_fmul(a, self._scale_factors[3]), 0.5))
        return a

    def get_blue(self, pixel: int) -> int:
        if self._is_srgb:
            return self.gets_rgb_component_from_s_rgb(pixel, 2)
        elif self.__is_linear_rgb:
            return self.gets_rgb_component_from_linear_rgb(pixel, 2)
        rgb = self.get_default_rgb_components(pixel)
        return _scale_to_255(rgb[2])

    def get_components(self, pixel: int, components: list[int], offset: int) -> list[int]:
        if components is None:
            components = [0] * (offset + self._num_components)
        for i in range(self._num_components):
            _arr_set(components, offset + i, (pixel & self._mask_array[i]) >> self._mask_offsets[i])
        return components

    def get_default_rgb_components(self, pixel: int) -> list[float]:
        components = self.get_components(pixel, None, 0)
        norm = self.get_normalized_components(components, 0, None, 0)
        return self._color_space.to_rgb(norm)

    def get_green(self, pixel: int) -> int:
        if self._is_srgb:
            return self.gets_rgb_component_from_s_rgb(pixel, 1)
        elif self.__is_linear_rgb:
            return self.gets_rgb_component_from_linear_rgb(pixel, 1)
        rgb = self.get_default_rgb_components(pixel)
        return _scale_to_255(rgb[1])

    def get_red(self, pixel: int) -> int:
        if self._is_srgb:
            return self.gets_rgb_component_from_s_rgb(pixel, 0)
        elif self.__is_linear_rgb:
            return self.gets_rgb_component_from_linear_rgb(pixel, 0)
        rgb = self.get_default_rgb_components(pixel)
        return _scale_to_255(rgb[0])

    @overload
    def get_rgb(self, inData: object, /) -> int: ...
    @overload
    def get_rgb(self, pixel: int, /) -> int: ...
    def get_rgb(self, inData: object | int, /) -> int:
        if not isinstance(inData, int):
            if self._transfer_type == AwtDataBufferType.Byte:
                pixel = _arr_get(inData, 0) & 0xff
            elif self._transfer_type == AwtDataBufferType.Ushort:
                pixel = _arr_get(inData, 0) & 0xffff
            elif self._transfer_type == AwtDataBufferType.Int:
                pixel = _arr_get(inData, 0)
            else:
                raise NotImplementedException("This method has not been implemented for transferType " + AwtDataBufferType(self._transfer_type).name)
            return self.get_rgb(pixel)
        pixel = inData
        if self._is_srgb or self.__is_linear_rgb:
            return _int32((self.get_alpha(pixel) << 24) | (self.get_red(pixel) << 16)
                          | (self.get_green(pixel) << 8) | (self.get_blue(pixel) << 0))
        rgb = self.get_default_rgb_components(pixel)
        return _int32((self.get_alpha(pixel) << 24) | (_scale_to_255(rgb[0]) << 16)
                      | (_scale_to_255(rgb[1]) << 8) | (_scale_to_255(rgb[2]) << 0))

    def gets_rgb_component_from_linear_rgb(self, pixel: int, idx: int) -> int:
        sf = self._scale_factors[idx]
        c = (pixel & self._mask_array[idx]) >> self._mask_offsets[idx]
        if self._is_alpha_premultiplied:
            factor = float((1 << self.__l_rgb_precision) - 1)
            a = (pixel & self._mask_array[3]) >> self._mask_offsets[3]
            if a == 0:
                c = 0
            else:
                t = _fdiv(_fmul(_fmul(c, sf), factor), _fmul(a, self._scale_factors[3]))
                c = _to_int32(_fadd(t, 0.5))
        elif self._n_bits[idx] != self.__l_rgb_precision:
            if self.__l_rgb_precision == 16:
                c = _to_int32(_fadd(_fmul(_fmul(c, sf), 257.0), 0.5))
            else:
                c = _to_int32(_fadd(_fmul(c, sf), 0.5))
        # now the range of c is 0-255 or 0-65535, depending on the linear precision
        return _arr_get(self.__to_s_rgb_8_lut, c) & 0xff

    def gets_rgb_component_from_s_rgb(self, pixel: int, idx: int) -> int:
        sf = self._scale_factors[idx]
        c = (pixel & self._mask_array[idx]) >> self._mask_offsets[idx]
        if self._is_alpha_premultiplied:
            a = (pixel & self._mask_array[3]) >> self._mask_offsets[3]
            if a == 0:
                c = 0
            else:
                t = _fdiv(_fmul(_fmul(c, sf), 255.0), _fmul(a, self._scale_factors[3]))
                c = _to_int32(_fadd(t, 0.5))
        elif sf != 1.0:
            c = _to_int32(_fadd(_fmul(c, sf), 0.5))
        return c

    def set_fields(self) -> None:
        # Set the private fields
        self.__red_mask = self._mask_array[0]
        self.__red_offset = self._mask_offsets[0]
        self.__green_mask = self._mask_array[1]
        self.__green_offset = self._mask_offsets[1]
        self.__blue_mask = self._mask_array[2]
        self.__blue_offset = self._mask_offsets[2]
        if self._n_bits[0] < 8:
            self.__red_scale = (1 << self._n_bits[0]) - 1
        if self._n_bits[1] < 8:
            self.__green_scale = (1 << self._n_bits[1]) - 1
        if self._n_bits[2] < 8:
            self.__blue_scale = (1 << self._n_bits[2]) - 1
        if self._supports_alpha:
            self.__alpha_mask = self._mask_array[3]
            self.__alpha_offset = self._mask_offsets[3]
            if self._n_bits[3] < 8:
                self.__alpha_scale = (1 << self._n_bits[3]) - 1
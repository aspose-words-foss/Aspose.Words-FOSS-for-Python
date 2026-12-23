from __future__ import annotations

import math
from typing import overload

from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolormodel import AwtColorModel
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import NotImplementedException
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspace import AwtColorSpace
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype import AwtColorSpaceType
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcomponentsamplemodel import AwtComponentSampleModel
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer import AwtDataBuffer
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
    from aspose.foundation.skia.images.pal.graphics.awt.image.awticccolorspace import AwtIccColorSpace
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtpixelinterleavedsamplemodel import AwtPixelInterleavedSampleModel
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtsamplemodel import AwtSampleModel
    from aspose.foundation.skia.images.pal.graphics.awt.image.awttransparency import AwtTransparency
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    AwtColorSpaceType = _lazy_import(globals(), 'AwtColorSpaceType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype', 'AwtColorSpaceType')
    AwtComponentSampleModel = _lazy_import(globals(), 'AwtComponentSampleModel', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcomponentsamplemodel', 'AwtComponentSampleModel')
    AwtDataBuffer = _lazy_import(globals(), 'AwtDataBuffer', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer', 'AwtDataBuffer')
    AwtDataBufferType = _lazy_import(globals(), 'AwtDataBufferType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype', 'AwtDataBufferType')
    AwtIccColorSpace = _lazy_import(globals(), 'AwtIccColorSpace', 'aspose.foundation.skia.images.pal.graphics.awt.image.awticccolorspace', 'AwtIccColorSpace')
    AwtPixelInterleavedSampleModel = _lazy_import(globals(), 'AwtPixelInterleavedSampleModel', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtpixelinterleavedsamplemodel', 'AwtPixelInterleavedSampleModel')


def _at(xs, i):
    if 0 <= i < len(xs):
        return xs[i]
    raise IndexOutOfRangeException()


def _wrap32(x: int) -> int:
    return ((x + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _to_short(x: int) -> int:
    return ((x + 0x8000) & 0xFFFF) - 0x8000


def _to_int32(value: float) -> int:
    if value != value:
        return 0
    if value >= 2147483647:
        return 2147483647
    if value <= -2147483648:
        return -2147483648
    return int(value)


def _fdiv(a: float, b: float) -> float:
    if b != 0.0:
        return a / b
    if a != a or a == 0.0:
        return math.nan
    return math.copysign(math.inf, a) * math.copysign(1.0, b)


class AwtComponentColorModel(AwtColorModel):

    @overload
    def __init__(self, colorSpace: AwtColorSpace, hasAlpha: bool, isAlphaPremultiplied: bool, transparency: AwtTransparency, transferType: AwtDataBufferType, /) -> None: ...
    @overload
    def __init__(self, colorSpace: AwtColorSpace, bits: list[int], hasAlpha: bool, isAlphaPremultiplied: bool, transparency: AwtTransparency, transferType: AwtDataBufferType, /) -> None: ...
    def __init__(self, colorSpace: AwtColorSpace, hasAlpha: bool | list[int], isAlphaPremultiplied: bool, transparency: AwtTransparency | bool, transferType: AwtDataBufferType | AwtTransparency, transferType_6: AwtDataBufferType = ..., /) -> None:
        if transferType_6 is ...:
            bits = None
        else:
            bits = hasAlpha
            hasAlpha = isAlphaPremultiplied
            isAlphaPremultiplied = transparency
            transparency = transferType
            transferType = transferType_6

        self.__signed = False
        self.__need_scale_init = False
        self.__non_std_scale = False
        self.__no_unnorm = False
        self.__is_s_rgb_std_scale = False
        self.__is_linear_rgb_std_scale = False
        self.__is_linear_gray_std_scale = False
        self.__is_icc_gray_std_scale = False
        self.__min = None
        self.__diff_min_max = None
        self.__comp_offset = None
        self.__comp_scale = None
        self.__to_s_rgb_8_lut = None
        self.__froms_rgb_8_lut_8 = None
        self.__froms_rgb_8_lut_16 = None
        self.__from_linear_gray_16_to_other_gray_8_lut = None
        self.__from_linear_gray_16_to_other_gray_16_lut = None

        num_components = colorSpace.num_components
        super().__init__(
            AwtComponentColorModel.bits_helper(transferType, num_components, hasAlpha),
            AwtComponentColorModel.bits_array_helper(bits, transferType, num_components, hasAlpha),
            colorSpace,
            hasAlpha,
            isAlphaPremultiplied,
            transparency,
            transferType,
        )

        if transferType in (AwtDataBufferType.Byte, AwtDataBufferType.Ushort, AwtDataBufferType.Int):
            self.__signed = False
            self.__need_scale_init = True
        elif transferType == AwtDataBufferType.Short:
            self.__signed = True
            self.__need_scale_init = True
        elif transferType in (AwtDataBufferType.Float, AwtDataBufferType.Double):
            self.__signed = True
            self.__need_scale_init = False
            self.__no_unnorm = True
            self.__non_std_scale = False
        else:
            raise ArgumentException("This constructor is not compatible with transferType " + transferType.name)
        self.setup_lu_ts()

    @staticmethod
    def bits_array_helper(origBits: list[int], transferType: AwtDataBufferType, numComponents: int, hasAlpha: bool) -> list[int]:
        if transferType in (AwtDataBufferType.Byte, AwtDataBufferType.Ushort, AwtDataBufferType.Int):
            if origBits is not None:
                return origBits
        num_bits = AwtDataBuffer.get_data_type_size(transferType)
        if hasAlpha:
            numComponents += 1
        return [num_bits] * numComponents

    @staticmethod
    def bits_helper(transferType: AwtDataBufferType, numComponents: int, hasAlpha: bool) -> int:
        num_bits = AwtDataBuffer.get_data_type_size(transferType)
        if hasAlpha:
            numComponents += 1
        return num_bits * numComponents

    def create_compatible_sample_model(self, w: int, h: int) -> AwtSampleModel:
        band_offsets = [0] * self._num_components
        for i in range(self._num_components):
            band_offsets[i] = i

        scan = _wrap32(w * self._num_components)
        if self._transfer_type in (AwtDataBufferType.Byte, AwtDataBufferType.Ushort):
            return AwtPixelInterleavedSampleModel(self._transfer_type, w, h, self._num_components, scan, band_offsets)
        return AwtComponentSampleModel(self._transfer_type, w, h, self._num_components, scan, band_offsets)

    def extract_component(self, inData: object, idx: int, precision: int) -> int:
        need_alpha = self._supports_alpha and self._is_alpha_premultiplied
        alp = 0
        comp = 0
        mask = (1 << _at(self._n_bits, idx)) - 1
        nc = self._num_color_components
        tt = self._transfer_type

        if tt == AwtDataBufferType.Short:
            sdata = inData
            scalefactor = float((1 << precision) - 1)
            if need_alpha:
                s = _at(sdata, nc)
                if s != 0:
                    return _to_int32((float(_at(sdata, idx)) / float(s)) * scalefactor + 0.5)
                return 0
            return _to_int32((_at(sdata, idx) / 32767.0) * scalefactor + 0.5)
        elif tt == AwtDataBufferType.Float:
            fdata = inData
            scalefactor = float((1 << precision) - 1)
            if need_alpha:
                f = _at(fdata, nc)
                if f != 0.0:
                    return _to_int32(((_at(fdata, idx) / f) * scalefactor) + 0.5)
                return 0
            return _to_int32(_at(fdata, idx) * scalefactor + 0.5)
        elif tt == AwtDataBufferType.Double:
            ddata = inData
            scalefactor = float((1 << precision) - 1)
            if need_alpha:
                d = _at(ddata, nc)
                if d != 0.0:
                    return _to_int32(((_at(ddata, idx) / d) * scalefactor) + 0.5)
                return 0
            return _to_int32(_at(ddata, idx) * scalefactor + 0.5)
        elif tt == AwtDataBufferType.Byte:
            bdata = inData
            comp = _at(bdata, idx) & mask
            precision = 8
            if need_alpha:
                alp = _at(bdata, nc) & mask
        elif tt == AwtDataBufferType.Ushort:
            usdata = inData
            comp = _at(usdata, idx) & mask
            if need_alpha:
                alp = _at(usdata, nc) & mask
        elif tt == AwtDataBufferType.Int:
            idata = inData
            comp = _at(idata, idx)
            if need_alpha:
                alp = _at(idata, nc)
        else:
            raise NotImplementedException("This method has not been implemented for transferType " + tt.name)

        if need_alpha:
            if alp != 0:
                scalefactor = float((1 << precision) - 1)
                fcomp = _fdiv(float(comp), float(mask))
                invalp = _fdiv(float((1 << _at(self._n_bits, nc)) - 1), float(alp))
                return _to_int32(fcomp * invalp * scalefactor + 0.5)
            return 0
        if _at(self._n_bits, idx) != precision:
            scalefactor = float((1 << precision) - 1)
            fcomp = _fdiv(float(comp), float(mask))
            return _to_int32(fcomp * scalefactor + 0.5)
        return comp

    @overload
    def get_alpha(self, pixel: int, /) -> int: ...
    @overload
    def get_alpha(self, inData: object, /) -> int: ...
    def get_alpha(self, pixel: int | object, /) -> int:
        if isinstance(pixel, int):
            raise NotImplementedException()
        inData = pixel
        if not self._supports_alpha:
            return 255

        alpha = 0
        a_idx = self._num_color_components
        mask = (1 << _at(self._n_bits, a_idx)) - 1
        tt = self._transfer_type

        if tt == AwtDataBufferType.Short:
            alpha = _to_int32((_at(inData, a_idx) / 32767.0) * 255.0 + 0.5)
            return alpha
        elif tt == AwtDataBufferType.Float:
            alpha = _to_int32(_at(inData, a_idx) * 255.0 + 0.5)
            return alpha
        elif tt == AwtDataBufferType.Double:
            alpha = _to_int32(_at(inData, a_idx) * 255.0 + 0.5)
            return alpha
        elif tt == AwtDataBufferType.Byte:
            alpha = _at(inData, a_idx) & mask
        elif tt == AwtDataBufferType.Ushort:
            alpha = _at(inData, a_idx) & mask
        elif tt == AwtDataBufferType.Int:
            alpha = _at(inData, a_idx)
        else:
            raise NotImplementedException("This method has not been implemented for transferType " + tt.name)

        n = _at(self._n_bits, a_idx)
        if n == 8:
            return alpha
        return _to_int32(_fdiv(float(alpha), float((1 << n) - 1)) * 255.0 + 0.5)

    @overload
    def get_blue(self, pixel: int, /) -> int: ...
    @overload
    def get_blue(self, inData: object, /) -> int: ...
    def get_blue(self, pixel: int | object, /) -> int:
        if isinstance(pixel, int):
            raise NotImplementedException()
        return self.get_rgb_component(pixel, 2)

    @overload
    def get_green(self, pixel: int, /) -> int: ...
    @overload
    def get_green(self, inData: object, /) -> int: ...
    def get_green(self, pixel: int | object, /) -> int:
        if isinstance(pixel, int):
            raise NotImplementedException()
        return self.get_rgb_component(pixel, 1)

    def get_normalized_components(self, pixel: object, normComponents: list[float], normOffset: int) -> list[float]:
        if normComponents is None:
            normComponents = [0.0] * (self._num_components + normOffset)

        tt = self._transfer_type
        n = self._num_components
        if tt == AwtDataBufferType.Byte:
            bpixel = pixel
            for c in range(n):
                normComponents[normOffset + c] = _fdiv(float(_at(bpixel, c) & 0xFF), float((1 << _at(self._n_bits, c)) - 1))
        elif tt == AwtDataBufferType.Ushort:
            uspixel = pixel
            for c in range(n):
                normComponents[normOffset + c] = _fdiv(float(_at(uspixel, c) & 0xFFFF), float((1 << _at(self._n_bits, c)) - 1))
        elif tt == AwtDataBufferType.Int:
            ipixel = pixel
            for c in range(n):
                normComponents[normOffset + c] = _fdiv(float(_at(ipixel, c)), float((1 << _at(self._n_bits, c)) - 1))
        elif tt == AwtDataBufferType.Short:
            spixel = pixel
            for c in range(n):
                normComponents[normOffset + c] = _at(spixel, c) / 32767.0
        elif tt == AwtDataBufferType.Float:
            fpixel = pixel
            for c in range(n):
                normComponents[normOffset + c] = _at(fpixel, c)
        elif tt == AwtDataBufferType.Double:
            dpixel = pixel
            for c in range(n):
                normComponents[normOffset + c] = float(_at(dpixel, c))
        else:
            raise NotImplementedException("This method has not been implemented for transferType " + tt.name)

        if self._supports_alpha and self._is_alpha_premultiplied:
            alpha = normComponents[self._num_color_components + normOffset]
            if alpha != 0.0:
                inv_alpha = _fdiv(1.0, alpha)
                for c in range(normOffset, self._num_color_components + normOffset):
                    normComponents[c] *= inv_alpha

        if self.__min is not None:
            for c in range(self._num_color_components):
                normComponents[c + normOffset] = self.__min[c] + self.__diff_min_max[c] * normComponents[c + normOffset]

        return normComponents

    @overload
    def get_red(self, pixel: int, /) -> int: ...
    @overload
    def get_red(self, inData: object, /) -> int: ...
    def get_red(self, pixel: int | object, /) -> int:
        if isinstance(pixel, int):
            raise NotImplementedException()
        return self.get_rgb_component(pixel, 0)

    def get_rgb(self, inData: object) -> int:
        if self.__need_scale_init:
            self.init_scale()

        if self.__is_s_rgb_std_scale or self.__is_linear_rgb_std_scale:
            return _wrap32(
                (self.get_alpha(inData) << 24)
                | (self.get_red(inData) << 16)
                | (self.get_green(inData) << 8)
                | self.get_blue(inData)
            )
        elif self._color_space_type == AwtColorSpaceType.Gray:
            gray = self.get_red(inData)
            return _wrap32((self.get_alpha(inData) << 24) | (gray << 16) | (gray << 8) | gray)

        norm = self.get_normalized_components(inData, None, 0)
        rgb = self._color_space.to_rgb(norm)
        return _wrap32(
            (self.get_alpha(inData) << 24)
            | (_to_int32(_at(rgb, 0) * 255.0 + 0.5) << 16)
            | (_to_int32(_at(rgb, 1) * 255.0 + 0.5) << 8)
            | (_to_int32(_at(rgb, 2) * 255.0 + 0.5) << 0)
        )

    def get_rgb_component(self, inData: object, idx: int) -> int:
        if self.__need_scale_init:
            self.init_scale()

        if self.__is_s_rgb_std_scale:
            return self.extract_component(inData, idx, 8)
        elif self.__is_linear_rgb_std_scale:
            lutidx = self.extract_component(inData, idx, 16)
            return _at(self.__to_s_rgb_8_lut, lutidx) & 0xFF
        elif self.__is_icc_gray_std_scale:
            lutidx = self.extract_component(inData, 0, 16)
            return _at(self.__to_s_rgb_8_lut, lutidx) & 0xFF

        norm = self.get_normalized_components(inData, None, 0)
        rgb = self._color_space.to_rgb(norm)
        return _to_int32(_at(rgb, idx) * 255.0 + 0.5)

    def init_scale(self) -> None:
        self.__need_scale_init = False
        if self.__non_std_scale or self.__signed:
            self.__no_unnorm = True
        else:
            self.__no_unnorm = False

        n = self._num_components
        nc = self._num_color_components
        tt = self._transfer_type

        if tt == AwtDataBufferType.Byte:
            bpixel = [0] * n
            if self._supports_alpha:
                bpixel[nc] = ((1 << _at(self._n_bits, nc)) - 1) & 0xFF
            low_val = self.get_normalized_components(bpixel, None, 0)
            for i in range(nc):
                bpixel[i] = ((1 << _at(self._n_bits, i)) - 1) & 0xFF
            high_val = self.get_normalized_components(bpixel, None, 0)
        elif tt == AwtDataBufferType.Ushort:
            uspixel = [0] * n
            if self._supports_alpha:
                uspixel[nc] = _to_short((1 << _at(self._n_bits, nc)) - 1)
            low_val = self.get_normalized_components(uspixel, None, 0)
            for i in range(nc):
                uspixel[i] = _to_short((1 << _at(self._n_bits, i)) - 1)
            high_val = self.get_normalized_components(uspixel, None, 0)
        elif tt == AwtDataBufferType.Int:
            ipixel = [0] * n
            if self._supports_alpha:
                ipixel[nc] = (1 << _at(self._n_bits, nc)) - 1
            low_val = self.get_normalized_components(ipixel, None, 0)
            for i in range(nc):
                ipixel[i] = (1 << _at(self._n_bits, i)) - 1
            high_val = self.get_normalized_components(ipixel, None, 0)
        elif tt == AwtDataBufferType.Short:
            spixel = [0] * n
            if self._supports_alpha:
                spixel[nc] = 32767
            low_val = self.get_normalized_components(spixel, None, 0)
            for i in range(nc):
                spixel[i] = 32767
            high_val = self.get_normalized_components(spixel, None, 0)
        else:
            raise ArgumentException("Invalid AwtDataBufferType.")

        self.__non_std_scale = False
        for i in range(nc):
            if (_at(low_val, i) != 0.0) or (_at(high_val, i) != 1.0):
                self.__non_std_scale = True
                break

        if self.__non_std_scale:
            self.__no_unnorm = True
            self.__is_s_rgb_std_scale = False
            self.__is_linear_rgb_std_scale = False
            self.__is_linear_gray_std_scale = False
            self.__is_icc_gray_std_scale = False
            self.__comp_offset = [0.0] * nc
            self.__comp_scale = [0.0] * nc
            for i in range(nc):
                self.__comp_offset[i] = low_val[i]
                self.__comp_scale[i] = _fdiv(1.0, high_val[i] - low_val[i])

    @property
    def is_linear_gray_std_scale(self) -> bool:
        return self.__is_linear_gray_std_scale

    @property
    def no_unnorm(self) -> bool:
        return self.__no_unnorm

    def setup_lu_ts(self) -> None:
        cs = self._color_space
        tt = self._transfer_type

        if self._is_srgb:
            self.__is_s_rgb_std_scale = True
            self.__non_std_scale = False
        elif AwtColorModel.is_linear_rgb_space(cs):
            # The built-in Linear RGB space has a normalized range of 0.0 - 1.0
            # for each coordinate; usage of these LUTs makes that assumption.
            self.__is_linear_rgb_std_scale = True
            self.__non_std_scale = False
            if tt == AwtDataBufferType.Byte:
                self.__to_s_rgb_8_lut = AwtColorModel.get_linear_rgb_8_tos_rgb_8_lut()
                self.__froms_rgb_8_lut_8 = AwtColorModel.gets_rgb_8_to_linear_rgb_8_lut()
            else:
                self.__to_s_rgb_8_lut = AwtColorModel.get_linear_rgb_16_tos_rgb_8_lut()
                self.__froms_rgb_8_lut_16 = AwtColorModel.gets_rgb_8_to_linear_rgb_16_lut()
        elif (
            self._color_space_type == AwtColorSpaceType.Gray
            and isinstance(cs, AwtIccColorSpace)
            and cs.get_min_value(0) == 0.0
            and cs.get_max_value(0) == 1.0
        ):
            # A normalized range of 0.0 - 1.0 for the gray component is required.
            ics = cs
            self.__is_icc_gray_std_scale = True
            self.__non_std_scale = False
            self.__froms_rgb_8_lut_16 = AwtColorModel.gets_rgb_8_to_linear_rgb_16_lut()
            if AwtColorModel.is_linear_gray_space(ics):
                self.__is_linear_gray_std_scale = True
                if tt == AwtDataBufferType.Byte:
                    self.__to_s_rgb_8_lut = AwtColorModel.get_gray_8_tos_rgb_8_lut(ics)
                else:
                    self.__to_s_rgb_8_lut = AwtColorModel.get_gray_16_tos_rgb_8_lut(ics)
            else:
                if tt == AwtDataBufferType.Byte:
                    self.__to_s_rgb_8_lut = AwtColorModel.get_gray_8_tos_rgb_8_lut(ics)
                    self.__from_linear_gray_16_to_other_gray_8_lut = AwtColorModel.get_linear_gray_16_to_other_gray_8_lut(ics)
                else:
                    self.__to_s_rgb_8_lut = AwtColorModel.get_gray_16_tos_rgb_8_lut(ics)
                    self.__from_linear_gray_16_to_other_gray_16_lut = AwtColorModel.get_linear_gray_16_to_other_gray_16_lut(ics)
        elif self.__need_scale_init:
            # Byte, ushort, int or short data whose color space range is not known
            # to be 0.0 - 1.0 for every component: check it and set up min and
            # diffMinMax when needed.
            nc = self._num_color_components
            self.__non_std_scale = False
            for i in range(nc):
                if (cs.get_min_value(i) != 0.0) or (cs.get_max_value(i) != 1.0):
                    self.__non_std_scale = True
                    break
            if self.__non_std_scale:
                self.__min = [0.0] * nc
                self.__diff_min_max = [0.0] * nc
                for i in range(nc):
                    self.__min[i] = cs.get_min_value(i)
                    self.__diff_min_max[i] = cs.get_max_value(i) - self.__min[i]
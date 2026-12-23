from __future__ import annotations
import math
import struct
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import NotImplementedException
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspace import AwtColorSpace
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspaces import AwtColorSpaces
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype import AwtColorSpaceType
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
    from aspose.foundation.skia.images.pal.graphics.awt.image.awticccolorspace import AwtIccColorSpace
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtsamplemodel import AwtSampleModel
    from aspose.foundation.skia.images.pal.graphics.awt.image.awttransparency import AwtTransparency
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    AwtColorSpace = _lazy_import(globals(), 'AwtColorSpace', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspace', 'AwtColorSpace')
    AwtColorSpaces = _lazy_import(globals(), 'AwtColorSpaces', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspaces', 'AwtColorSpaces')
    AwtColorSpaceType = _lazy_import(globals(), 'AwtColorSpaceType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype', 'AwtColorSpaceType')
    AwtDataBufferType = _lazy_import(globals(), 'AwtDataBufferType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype', 'AwtDataBufferType')
    AwtTransparency = _lazy_import(globals(), 'AwtTransparency', 'aspose.foundation.skia.images.pal.graphics.awt.image.awttransparency', 'AwtTransparency')


def _f32(x):
    return struct.unpack("<f", struct.pack("<f", x))[0]


def _to_int32(v):
    return ((v + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _to_int16(v):
    return ((v + 0x8000) & 0xFFFF) - 0x8000


def _mask_of(n):
    # C# (1 << n) - 1 with the shift count masked to 5 bits
    return (1 << (n & 31)) - 1


_F_LINEAR_THRESHOLD = _f32(0.0031308)
_F_DECODE_THRESHOLD = _f32(0.04045)
_F_12_92 = _f32(12.92)
_F_1_055 = _f32(1.055)
_F_0_055 = _f32(0.055)


def _srgb_encode_f32(inp):
    if inp <= _F_LINEAR_THRESHOLD:
        return _f32(inp * _F_12_92)
    return _f32(_f32(_F_1_055 * _f32(math.pow(inp, 1.0 / 2.4))) - _F_0_055)


def _srgb_decode_f32(inp):
    if inp <= _F_DECODE_THRESHOLD:
        return _f32(inp / _F_12_92)
    t = _f32(_f32(inp + _F_0_055) / _F_1_055)
    return _f32(math.pow(t, 2.4))


def _read_first_pixel(transfer_type, in_data):
    if transfer_type == AwtDataBufferType.Byte:
        bdata = in_data
        return bdata[0] & 0xFF, len(bdata)
    if transfer_type == AwtDataBufferType.Ushort:
        sdata = in_data
        return sdata[0] & 0xFFFF, len(sdata)
    if transfer_type == AwtDataBufferType.Int:
        idata = in_data
        return idata[0], len(idata)
    raise NotImplementedException(
        "This method has not been implemented for transferType " + transfer_type.name
    )


class AwtColorModel:
    __l_8_tos_8: list[int] = None    # 8-bit linear to 8-bit non-linear sRGB LUT
    __s_8_tol_8: list[int] = None    # 8-bit non-linear sRGB to 8-bit linear LUT
    __l_16_tos_8: list[int] = None   # 16-bit linear to 8-bit non-linear sRGB LUT
    __s_8_tol_16: list[int] = None   # 8-bit non-linear sRGB to 16-bit linear LUT

    def __init__(self, pixel_bits: int, bits: list[int], cspace: AwtColorSpace, hasAlpha: bool, isAlphaPremultiplied: bool, transparency: AwtTransparency, transferType: AwtDataBufferType) -> None:
        # field initializers
        self._pixel_bits: int = 0
        self._transparency: AwtTransparency = AwtTransparency.Translucent
        self._color_space: AwtColorSpace = AwtColorSpace.get_instance(AwtColorSpaces.SRgb)
        self._color_space_type: AwtColorSpaceType = AwtColorSpaceType.Rgb
        self._n_bits: list[int] = None
        self._supports_alpha: bool = True
        self._is_alpha_premultiplied: bool = False
        self._num_components: int = -1
        self._num_color_components: int = -1
        self._max_bits: int = 0
        self._is_srgb: bool = True
        self._transfer_type: AwtDataBufferType = AwtDataBufferType(0)

        # constructor body
        self._color_space = cspace
        self._color_space_type = cspace.type_
        self._num_color_components = cspace.num_components
        self._num_components = self._num_color_components + (1 if hasAlpha else 0)
        self._supports_alpha = hasAlpha

        if len(bits) < self._num_components:
            raise ArgumentException(
                "Number of color/alpha components should be " + str(self._num_components)
                + " but Length of bits array is " + str(len(bits))
            )

        # 4186669
        if transparency < AwtTransparency.Opaque or transparency > AwtTransparency.Translucent:
            raise ArgumentException("Unknown transparency: " + transparency.name)

        if not self._supports_alpha:
            self._is_alpha_premultiplied = False
            self._transparency = AwtTransparency.Opaque
        else:
            self._is_alpha_premultiplied = isAlphaPremultiplied
            self._transparency = transparency

        self._n_bits = list(bits)
        self._pixel_bits = pixel_bits
        if pixel_bits <= 0:
            raise ArgumentException("Number of pixel bits must be > 0")

        # Check for bits < 0
        self._max_bits = 0
        for i in range(len(bits)):
            # bug 4304697
            if bits[i] < 0:
                raise ArgumentException("Number of bits must be >= 0")
            if self._max_bits < bits[i]:
                self._max_bits = bits[i]

        # Make sure that we don't have all 0-bit components
        if self._max_bits == 0:
            raise ArgumentException("There must be at least one component with > 0 pixel bits.")

        # Save this since we always need to check if it is the default CS
        if cspace.type_ != AwtColorSpaceType.Rgb:
            self._is_srgb = False

        self._transfer_type = transferType

    @property
    def color_space(self) -> AwtColorSpace:
        return self._color_space

    def create_compatible_sample_model(self, w: int, h: int) -> AwtSampleModel:
        raise NotImplementedException("This method is not supported by this color model")

    @overload
    def get_alpha(self, pixel: int, /) -> int: ...
    @overload
    def get_alpha(self, inData: object, /) -> int: ...
    def get_alpha(self, pixel: int | object, /) -> int:
        if isinstance(pixel, int):
            raise NotImplementedError()
        value, length = _read_first_pixel(self._transfer_type, pixel)
        if length == 1:
            return self.get_alpha(value)
        raise NotImplementedException("This method is not supported by this color model")

    @overload
    def get_blue(self, pixel: int, /) -> int: ...
    @overload
    def get_blue(self, inData: object, /) -> int: ...
    def get_blue(self, pixel: int | object, /) -> int:
        if isinstance(pixel, int):
            raise NotImplementedError()
        value, length = _read_first_pixel(self._transfer_type, pixel)
        if length == 1:
            return self.get_blue(value)
        raise NotImplementedException("This method is not supported by this color model")

    @staticmethod
    def get_default_transfer_type(pixelBits: int) -> AwtDataBufferType:
        if pixelBits <= 8:
            return AwtDataBufferType.Byte
        elif pixelBits <= 16:
            return AwtDataBufferType.Ushort
        elif pixelBits <= 32:
            return AwtDataBufferType.Int
        else:
            return AwtDataBufferType.Undefined

    @staticmethod
    def get_gray_16_tos_rgb_8_lut(grayCS: AwtIccColorSpace) -> list[int]:
        if AwtColorModel.is_linear_gray_space(grayCS):
            return AwtColorModel.get_linear_rgb_16_tos_rgb_8_lut()
        raise NotImplementedException()

    @staticmethod
    def get_gray_8_tos_rgb_8_lut(grayCS: AwtIccColorSpace) -> list[int]:
        if AwtColorModel.is_linear_gray_space(grayCS):
            return AwtColorModel.get_linear_rgb_8_tos_rgb_8_lut()
        raise NotImplementedException()

    @overload
    def get_green(self, pixel: int, /) -> int: ...
    @overload
    def get_green(self, inData: object, /) -> int: ...
    def get_green(self, pixel: int | object, /) -> int:
        if isinstance(pixel, int):
            raise NotImplementedError()
        value, length = _read_first_pixel(self._transfer_type, pixel)
        if length == 1:
            return self.get_green(value)
        raise NotImplementedException("This method is not supported by this color model")

    @staticmethod
    def get_linear_gray_16_to_other_gray_16_lut(colorSpace: AwtIccColorSpace) -> list[int]:
        raise NotImplementedException()

    @staticmethod
    def get_linear_gray_16_to_other_gray_8_lut(colorSpace: AwtIccColorSpace) -> list[int]:
        raise NotImplementedException()

    @staticmethod
    def get_linear_rgb_16_tos_rgb_8_lut() -> list[int]:
        if AwtColorModel.__l_16_tos_8 is None:
            lut = [0] * 65536
            # algorithm from IEC 61966-2-1 International Standard
            for i in range(65536):
                inp = _f32(i / 65535.0)
                out = _srgb_encode_f32(inp)
                lut[i] = int(round(_f32(out * 255.0))) & 0xFF
            AwtColorModel.__l_16_tos_8 = lut
        return AwtColorModel.__l_16_tos_8

    @staticmethod
    def get_linear_rgb_8_tos_rgb_8_lut() -> list[int]:
        if AwtColorModel.__l_8_tos_8 is None:
            lut = [0] * 256
            # algorithm for linear RGB to nonlinear sRGB conversion
            # is from the IEC 61966-2-1 International Standard
            for i in range(256):
                inp = _f32(i / 255.0)
                out = _srgb_encode_f32(inp)
                lut[i] = int(round(_f32(out * 255.0))) & 0xFF
            AwtColorModel.__l_8_tos_8 = lut
        return AwtColorModel.__l_8_tos_8

    def get_normalized_components(self, components: list[int], offset: int, normComponents: list[float], normOffset: int) -> list[float]:
        # Make sure that someone isn't using a custom color model
        # that called the super(bits) constructor.
        if self._color_space is None:
            raise NotImplementedException("This method is not supported by this color model.")

        if self._n_bits is None:
            raise NotImplementedException("This method is not supported. Unable to determine #bits per component.")

        if (len(components) - offset) < self._num_components:
            raise ArgumentException("Incorrect number of components.  Expecting " + str(self._num_components))

        if normComponents is None:
            normComponents = [0.0] * (self._num_components + normOffset)

        if self._supports_alpha and self._is_alpha_premultiplied:
            # Normalized coordinates are non premultiplied
            norm_alpha = _f32(float(components[offset + self._num_color_components]))
            norm_alpha = _f32(norm_alpha / _f32(float(_mask_of(self._n_bits[self._num_color_components]))))
            if norm_alpha != 0.0:
                for i in range(self._num_color_components):
                    normComponents[normOffset + i] = _f32(
                        _f32(float(components[offset + i]))
                        / _f32(norm_alpha * _f32(float(_mask_of(self._n_bits[i]))))
                    )
            else:
                for i in range(self._num_color_components):
                    normComponents[normOffset + i] = 0.0
            normComponents[normOffset + self._num_color_components] = norm_alpha
        else:
            for i in range(self._num_components):
                normComponents[normOffset + i] = _f32(
                    _f32(float(components[offset + i]))
                    / _f32(float(_mask_of(self._n_bits[i])))
                )

        return normComponents

    @overload
    def get_red(self, pixel: int, /) -> int: ...
    @overload
    def get_red(self, inData: object, /) -> int: ...
    def get_red(self, pixel: int | object, /) -> int:
        if isinstance(pixel, int):
            raise NotImplementedError()
        value, length = _read_first_pixel(self._transfer_type, pixel)
        if length == 1:
            return self.get_red(value)
        raise NotImplementedException("This method is not supported by this color model")

    @overload
    def get_rgb(self, pixel: int, /) -> int: ...
    @overload
    def get_rgb(self, inData: object, /) -> int: ...
    def get_rgb(self, pixel: int | object, /) -> int:
        return _to_int32(
            (self.get_alpha(pixel) << 24)
            | (self.get_red(pixel) << 16)
            | (self.get_green(pixel) << 8)
            | (self.get_blue(pixel) << 0)
        )

    @staticmethod
    def gets_rgb_8_to_linear_rgb_16_lut() -> list[int]:
        if AwtColorModel.__s_8_tol_16 is None:
            lut = [0] * 256
            # algorithm from IEC 61966-2-1 International Standard
            for i in range(256):
                inp = _f32(i / 255.0)
                out = _srgb_decode_f32(inp)
                lut[i] = _to_int16(int(round(_f32(out * 65535.0))))
            AwtColorModel.__s_8_tol_16 = lut
        return AwtColorModel.__s_8_tol_16

    @staticmethod
    def gets_rgb_8_to_linear_rgb_8_lut() -> list[int]:
        if AwtColorModel.__s_8_tol_8 is None:
            lut = [0] * 256
            # algorithm from IEC 61966-2-1 International Standard
            for i in range(256):
                inp = _f32(i / 255.0)
                out = _srgb_decode_f32(inp)
                lut[i] = int(round(_f32(out * 255.0))) & 0xFF
            AwtColorModel.__s_8_tol_8 = lut
        return AwtColorModel.__s_8_tol_8

    @property
    def has_alpha(self) -> bool:
        return self._supports_alpha

    @property
    def is_alpha_premultiplied(self) -> bool:
        return self._is_alpha_premultiplied

    @staticmethod
    def is_linear_gray_space(cs: AwtIccColorSpace) -> bool:
        return cs is AwtColorSpace.get_instance(AwtColorSpaces.Gray)

    @staticmethod
    def is_linear_rgb_space(cs: AwtColorSpace) -> bool:
        return cs is AwtColorSpace.get_instance(AwtColorSpaces.LinearRgb)

    @property
    def num_color_components(self) -> int:
        return self._num_color_components

    @property
    def num_components(self) -> int:
        return self._num_components

    @property
    def pixel_size(self) -> int:
        return self._pixel_bits

    @property
    def transfer_type(self) -> AwtDataBufferType:
        return self._transfer_type

    @property
    def transparency(self) -> AwtTransparency:
        return self._transparency
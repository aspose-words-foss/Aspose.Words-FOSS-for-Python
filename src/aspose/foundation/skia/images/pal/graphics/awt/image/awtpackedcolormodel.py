from __future__ import annotations
from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolormodel import AwtColorModel
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspace import AwtColorSpace
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype import AwtColorSpaceType
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtsamplemodel import AwtSampleModel
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtsinglepixelpackedsamplemodel import AwtSinglePixelPackedSampleModel
    from aspose.foundation.skia.images.pal.graphics.awt.image.awttransparency import AwtTransparency
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import NotImplementedException
else:
    AwtColorSpaceType = _lazy_import(globals(), 'AwtColorSpaceType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype', 'AwtColorSpaceType')
    AwtSinglePixelPackedSampleModel = _lazy_import(globals(), 'AwtSinglePixelPackedSampleModel', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtsinglepixelpackedsamplemodel', 'AwtSinglePixelPackedSampleModel')
    AwtTransparency = _lazy_import(globals(), 'AwtTransparency', 'aspose.foundation.skia.images.pal.graphics.awt.image.awttransparency', 'AwtTransparency')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')


class AwtPackedColorModel(AwtColorModel):
    def __init__(self, space: AwtColorSpace, bits: int, rmask: int, gmask: int, bmask: int, amask: int, isAlphaPremultiplied: bool, trans: AwtTransparency, transferType: AwtDataBufferType) -> None:
        super().__init__(bits, AwtPackedColorModel.create_bits_array(rmask, gmask, bmask, amask), space, (amask != 0), isAlphaPremultiplied, trans, transferType)
        if space.type_ != AwtColorSpaceType.Rgb:
            raise ArgumentException("ColorSpace must be TYPE_RGB.")

        self._mask_array: list[int] = [0] * self._num_components
        self._mask_offsets: list[int] = [0] * self._num_components
        self._scale_factors: list[float] = [0.0] * self._num_components

        self.decompose_mask(rmask, 0, "red")

        self.decompose_mask(gmask, 1, "green")

        self.decompose_mask(bmask, 2, "blue")

        if amask != 0:
            self.decompose_mask(amask, 3, "alpha")
            if self._n_bits[3] == 1:
                self._transparency = AwtTransparency.Bitmask

    @staticmethod
    def count_bits(mask: int) -> int:
        count = 0
        if mask != 0:
            while (mask & 1) == 0:
                mask >>= 1
            while (mask & 1) == 1:
                mask >>= 1
                count += 1
        if mask != 0:
            return -1
        return count

    @staticmethod
    def create_bits_array(rmask: int, gmask: int, bmask: int, amask: int) -> list[int]:
        arr = [0] * (3 + (0 if amask == 0 else 1))
        arr[0] = AwtPackedColorModel.count_bits(rmask)
        arr[1] = AwtPackedColorModel.count_bits(gmask)
        arr[2] = AwtPackedColorModel.count_bits(bmask)
        if arr[0] < 0:
            raise ArgumentException(f"Noncontiguous red mask {format(rmask & 0xFFFFFFFF, 'X')}")
        elif arr[1] < 0:
            raise ArgumentException(f"Noncontiguous green mask {format(gmask & 0xFFFFFFFF, 'X')}")
        elif arr[2] < 0:
            raise ArgumentException(f"Noncontiguous blue mask {format(bmask & 0xFFFFFFFF, 'X')}")
        if amask != 0:
            arr[3] = AwtPackedColorModel.count_bits(amask)
            if arr[3] < 0:
                raise ArgumentException(f"Noncontiguous alpha mask {format(amask & 0xFFFFFFFF, 'X')}")
        return arr

    def create_compatible_sample_model(self, w: int, h: int) -> AwtSampleModel:
        return AwtSinglePixelPackedSampleModel(self._transfer_type, w, h, self._mask_array)

    def decompose_mask(self, mask: int, idx: int, componentName: str) -> None:
        off = 0
        count = self._n_bits[idx]

        # Store the mask
        self._mask_array[idx] = mask

        # Now find the shift
        if mask != 0:
            while (mask & 1) == 0:
                mask >>= 1
                off += 1

        if off + count > self._pixel_bits:
            raise ArgumentException(f"{componentName} mask {format(self._mask_array[idx] & 0xFFFFFFFF, 'X')} overflows pixel (expecting {self._pixel_bits} bits")

        self._mask_offsets[idx] = off
        if count == 0:
            # High enough to scale any 0-ff value down to 0.0, but not
            # high enough to get Infinity when scaling back to pixel bits
            self._scale_factors[idx] = 256.0
        else:
            self._scale_factors[idx] = 255.0 / ((1 << count) - 1)

    def get_alpha(self, pixel: int) -> int:
        raise NotImplementedException()

    def get_blue(self, pixel: int) -> int:
        raise NotImplementedException()

    def get_green(self, pixel: int) -> int:
        raise NotImplementedException()

    def get_red(self, pixel: int) -> int:
        raise NotImplementedException()
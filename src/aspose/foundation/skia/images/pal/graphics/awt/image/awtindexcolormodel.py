from __future__ import annotations
from typing import overload

from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolormodel import AwtColorModel
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspace import AwtColorSpace
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspaces import AwtColorSpaces
    from aspose.foundation.skia.images.pal.graphics.awt.image.awttransparency import AwtTransparency
    from dotnet.exceptions import ArgumentException
else:
    AwtColorSpace = _lazy_import(globals(), 'AwtColorSpace', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspace', 'AwtColorSpace')
    AwtColorSpaces = _lazy_import(globals(), 'AwtColorSpaces', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspaces', 'AwtColorSpaces')
    AwtTransparency = _lazy_import(globals(), 'AwtTransparency', 'aspose.foundation.skia.images.pal.graphics.awt.image.awttransparency', 'AwtTransparency')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


class AwtIndexColorModel(AwtColorModel):
    __opaque_bits: list[int] = [8, 8, 8]
    __alpha_bits: list[int] = [8, 8, 8, 8]

    @overload
    def __init__(self, bits: int, size: int, r: list[int], g: list[int], b: list[int], /) -> None: ...
    @overload
    def __init__(self, bits: int, size: int, r: list[int], g: list[int], b: list[int], a: list[int], /) -> None: ...
    def __init__(self, bits: int, size: int, r: list[int], g: list[int], b: list[int], a: list[int] = ..., /) -> None:
        if a is Ellipsis:
            a = None
        super().__init__(
            bits,
            AwtIndexColorModel.__opaque_bits,
            AwtColorSpace.get_instance(AwtColorSpaces.SRgb),
            False,
            False,
            AwtTransparency.Opaque,
            AwtColorModel.get_default_transfer_type(bits),
        )
        self.__rgb: list[int] = []
        self.__map_size: int = 0
        self.__pixel_mask: int = 0
        self.__transparent_index: int = -1
        self.__all_gray_opaque: bool = False
        if bits < 1 or bits > 16:
            raise ArgumentException("Number of bits must be between 1 and 16.")
        self.set_rgbs(size, r, g, b, a)
        self.calculate_pixel_mask()

    def calc_real_map_size(self, bits: int, size: int) -> int:
        new_size = max(1 << bits, size)
        return max(new_size, 256)

    def calculate_pixel_mask(self) -> None:
        # Note that we adjust the mask so that our masking behavior here
        # is consistent with that of our native rendering loops.
        maskbits = self._pixel_bits
        if maskbits == 3:
            maskbits = 4
        elif maskbits > 4 and maskbits < 8:
            maskbits = 8
        self.__pixel_mask = (1 << maskbits) - 1

    def get_alpha(self, pixel: int) -> int:
        return (self.__rgb[pixel & self.__pixel_mask] >> 24) & 0xff

    def get_blue(self, pixel: int) -> int:
        return self.__rgb[pixel & self.__pixel_mask] & 0xff

    def get_green(self, pixel: int) -> int:
        return (self.__rgb[pixel & self.__pixel_mask] >> 8) & 0xff

    def get_red(self, pixel: int) -> int:
        return (self.__rgb[pixel & self.__pixel_mask] >> 16) & 0xff

    def get_rgb(self, pixel: int) -> int:
        return self.__rgb[pixel & self.__pixel_mask]

    def set_rgbs(self, size: int, r: list[int], g: list[int], b: list[int], a: list[int]) -> None:
        if size < 1:
            raise ArgumentException("Map size (" + str(size) + ") must be >= 1")
        self.__map_size = size
        self.__rgb = [0] * self.calc_real_map_size(self._pixel_bits, size)
        alpha = 0xff
        transparency = AwtTransparency.Opaque
        allgray = True
        for i in range(size):
            rc = r[i] & 0xff
            gc = g[i] & 0xff
            bc = b[i] & 0xff
            allgray = allgray and (rc == gc) and (gc == bc)
            if a is not None:
                alpha = a[i] & 0xff
                if alpha != 0xff:
                    if alpha == 0x00:
                        if transparency == AwtTransparency.Opaque:
                            transparency = AwtTransparency.Bitmask
                        if self.__transparent_index < 0:
                            self.__transparent_index = i
                    else:
                        transparency = AwtTransparency.Translucent
                    allgray = False
            value = (alpha << 24) | (rc << 16) | (gc << 8) | bc
            # C# int arithmetic wraps to a signed 32-bit value.
            self.__rgb[i] = value - 0x100000000 if value >= 0x80000000 else value
        self.__all_gray_opaque = allgray
        self.set_transparency(transparency)

    def set_transparency(self, transparency: AwtTransparency) -> None:
        if self._transparency != transparency:
            self._transparency = transparency
            if transparency == AwtTransparency.Opaque:
                self._supports_alpha = False
                self._num_components = 3
                self._n_bits = AwtIndexColorModel.__opaque_bits
            else:
                self._supports_alpha = True
                self._num_components = 4
                self._n_bits = AwtIndexColorModel.__alpha_bits
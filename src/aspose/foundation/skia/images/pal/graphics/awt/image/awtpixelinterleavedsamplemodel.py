from __future__ import annotations
from aspose.foundation.skia.images.pal.graphics.awt.image.awtcomponentsamplemodel import AwtComponentSampleModel
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtsamplemodel import AwtSampleModel
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


class AwtPixelInterleavedSampleModel(AwtComponentSampleModel):
    def __init__(self, dataType: AwtDataBufferType, w: int, h: int, pixelStride: int, scanlineStride: int, bandOffsets: list[int]) -> None:
        super().__init__(dataType, w, h, pixelStride, scanlineStride, bandOffsets)
        # C# reads mBandOffsets[0]: an empty array throws IndexOutOfRangeException
        if len(self._band_offsets) == 0:
            raise IndexOutOfRangeException()
        min_band_off = self._band_offsets[0]
        max_band_off = self._band_offsets[0]
        for i in range(1, len(self._band_offsets)):
            min_band_off = min(min_band_off, self._band_offsets[i])
            max_band_off = max(max_band_off, self._band_offsets[i])

        max_band_off -= min_band_off
        if max_band_off > scanlineStride:
            raise ArgumentException("Offsets between bands must be less than the scanline stride")

        if pixelStride * w > scanlineStride:
            raise ArgumentException("Pixel stride times width must be less than or equal to the scanline stride")

        if pixelStride < max_band_off:
            raise ArgumentException("Pixel stride must be greater than or equal to the offsets between bands")

    def create_compatible_sample_model(self, w: int, h: int) -> AwtSampleModel:
        # C# reads mBandOffsets[0]: an empty array throws IndexOutOfRangeException
        if len(self._band_offsets) == 0:
            raise IndexOutOfRangeException()
        min_bandoff = self._band_offsets[0]
        num_bands = len(self._band_offsets)
        for i in range(1, num_bands):
            if self._band_offsets[i] < min_bandoff:
                min_bandoff = self._band_offsets[i]

        if min_bandoff > 0:
            band_off = [0] * num_bands
            for i in range(num_bands):
                band_off[i] = self._band_offsets[i] - min_bandoff
        else:
            band_off = self._band_offsets
        return AwtPixelInterleavedSampleModel(self._data_type, w, h, self._pixel_stride, self._pixel_stride * w, band_off)

    def create_subset_sample_model(self, bands: list[int]) -> AwtSampleModel:
        new_band_offsets = [0] * len(bands)
        for i in range(len(bands)):
            index = bands[i]
            # C# indexes mBandOffsets with bands[i]: a negative or too large index throws
            if not 0 <= index < len(self._band_offsets):
                raise IndexOutOfRangeException()
            new_band_offsets[i] = self._band_offsets[index]
        return AwtPixelInterleavedSampleModel(self._data_type, self._width, self._height, self._pixel_stride, self._scanline_stride, new_band_offsets)
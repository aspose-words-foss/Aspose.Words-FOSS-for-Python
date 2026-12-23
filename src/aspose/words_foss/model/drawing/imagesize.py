from __future__ import annotations

from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import convertutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.images.imagesizecore import ImageSizeCore
else:
    convertutil = _lazy_import(globals(), 'convertutil', 'aspose.words_foss.model.document', 'convertutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    ImageSizeCore = _lazy_import(globals(), 'ImageSizeCore', 'aspose.foundation.images.imagesizecore', 'ImageSizeCore')


class ImageSize:
    @overload
    def __init__(self, widthPixels: int, heightPixels: int, /) -> None: ...
    @overload
    def __init__(self, widthPixels: int, heightPixels: int, horizontalResolution: float, verticalResolution: float, /) -> None: ...
    @overload
    def __init__(self, core: ImageSizeCore, /) -> None: ...
    def __init__(self, widthPixels: int | ImageSizeCore, heightPixels: int = ..., horizontalResolution: float = ..., verticalResolution: float = ..., /) -> None:
        if isinstance(widthPixels, ImageSizeCore):
            core = widthPixels
            self.__width_pixels = core.width
            self.__height_pixels = core.height
            self.__horizontal_resolution = core.horizontal_resolution
            self.__vertical_resolution = core.vertical_resolution
            return
        if horizontalResolution is ...:
            horizontalResolution = 96.0
        if verticalResolution is ...:
            verticalResolution = 96.0
        self.__width_pixels = widthPixels
        self.__height_pixels = heightPixels
        self.__horizontal_resolution = float(horizontalResolution)
        self.__vertical_resolution = float(verticalResolution)

    @property
    def height_pixels(self) -> int:
        return self.__height_pixels

    @property
    def height_points(self) -> float:
        return convertutil.pixel_to_point(self.__height_pixels, self.__vertical_resolution)

    @property
    def height_twips(self) -> int:
        return convertutilcore.pixel_to_twip(self.__height_pixels, self.__vertical_resolution)

    @property
    def horizontal_resolution(self) -> float:
        return self.__horizontal_resolution

    @property
    def is_valid(self) -> bool:
        return (self.width_pixels > 0) and (self.height_pixels > 0)

    @property
    def vertical_resolution(self) -> float:
        return self.__vertical_resolution

    @property
    def width_pixels(self) -> int:
        return self.__width_pixels

    @property
    def width_points(self) -> float:
        return convertutil.pixel_to_point(self.__width_pixels, self.__horizontal_resolution)

    @property
    def width_twips(self) -> int:
        return convertutilcore.pixel_to_twip(self.__width_pixels, self.__horizontal_resolution)


from inspect import getattr_static as _static

ImageSize.__init__ = _api.keywords(_static(ImageSize, '__init__'), False, [['widthPixels', 'heightPixels'], ['widthPixels', 'heightPixels', 'horizontalResolution', 'verticalResolution'], ['core']])

from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import imageconstants
    from dotnet.drawing import Size
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    imageconstants = _lazy_import(globals(), 'imageconstants', 'aspose.foundation.base', 'imageconstants')
    Size = _lazy_import(globals(), 'Size', 'dotnet.drawing', 'Size')


class ImageSizeCore:
    def __init__(self, left: int, top: int, width: int, height: int, hRes: float, vRes: float) -> None:
        self.__left: int = left
        self.__top: int = top
        self.__width: int = width
        self.__height: int = height
        self.__horizontal_resolution: float = hRes
        self.__vertical_resolution: float = vRes
        self.__is_original_resolution_zero: bool = False
        if hRes == 0 or vRes == 0:
            self.__is_original_resolution_zero = True
            self.__horizontal_resolution = imageconstants.StandardResolution
            self.__vertical_resolution = imageconstants.StandardResolution

    @property
    def bottom(self) -> int:
        return self.top + self.height

    @staticmethod
    def create_empty() -> ImageSizeCore:
        # The resolution is zero here; the constructor validates it.
        return ImageSizeCore(0, 0, 0, 0, 0, 0)

    @staticmethod
    def create_with_dimensions(left: int, top: int, right: int, bottom: int, widthEmus: int, heightEmus: int) -> ImageSizeCore:
        width = right - left
        height = bottom - top
        hRes = (width / convertutilcore.emu_to_inch(widthEmus)) if widthEmus != 0 else 0.0
        vRes = (height / convertutilcore.emu_to_inch(heightEmus)) if heightEmus != 0 else 0.0
        return ImageSizeCore(left, top, width, height, hRes, vRes)

    @overload
    @staticmethod
    def create_with_resolution(width: int, height: int, hRes: float, vRes: float, /) -> ImageSizeCore: ...
    @overload
    @staticmethod
    def create_with_resolution(width: int, height: int, res: float, /) -> ImageSizeCore: ...
    @staticmethod
    def create_with_resolution(width: int, height: int, hRes: float, vRes: float = ..., /) -> ImageSizeCore:
        # A left-out vRes arrives as ...; a single resolution then serves both axes.
        if vRes is ...:
            return ImageSizeCore(0, 0, width, height, hRes, hRes)
        return ImageSizeCore(0, 0, width, height, hRes, vRes)

    @property
    def height(self) -> int:
        return self.__height

    @property
    def height_emus(self) -> int:
        return convertutilcore.point_to_emu(self.height_points)

    @property
    def height_points(self) -> float:
        return convertutilcore.pixel_to_point(self.__height, self.__vertical_resolution)

    @property
    def height_twips(self) -> int:
        return convertutilcore.pixel_to_twip(self.height, self.vertical_resolution)

    @property
    def horizontal_resolution(self) -> float:
        return self.__horizontal_resolution

    @property
    def is_original_resolution_zero(self) -> bool:
        return self.__is_original_resolution_zero

    @property
    def left(self) -> int:
        return self.__left

    @property
    def right(self) -> int:
        return self.left + self.width

    @property
    def size(self) -> Size:
        return Size(self.__width, self.__height)

    @property
    def top(self) -> int:
        return self.__top

    @property
    def vertical_resolution(self) -> float:
        return self.__vertical_resolution

    @property
    def width(self) -> int:
        return self.__width

    @property
    def width_emus(self) -> int:
        return convertutilcore.point_to_emu(self.width_points)

    @property
    def width_points(self) -> float:
        return convertutilcore.pixel_to_point(self.__width, self.__horizontal_resolution)

    @property
    def width_twips(self) -> int:
        return convertutilcore.pixel_to_twip(self.width, self.horizontal_resolution)
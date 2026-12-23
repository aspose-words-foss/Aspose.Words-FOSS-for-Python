from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.colormodel import ColorModel
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.drawing.drcolor import DrColor
else:
    ColorModel = _lazy_import(globals(), 'ColorModel', 'aspose.foundation.base.colormodel', 'ColorModel')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


class DrPixels:
    def __init__(
        self,
        colorValues: list[int],
        alphaValues: list[int],
        hasTransparentPixels: bool,
        colorModel: ColorModel,
        bitsPerComponent: int,
        colorTable: list[DrColor],
    ) -> None:
        self.__color_values: list[int] = colorValues
        self.__alpha_values: list[int] = alphaValues
        self.__has_transparent_pixels: bool = hasTransparentPixels
        self.__color_model: ColorModel = colorModel

        if (
            colorModel == ColorModel.Indexed
            and bitsPerComponent != 1
            and bitsPerComponent != 4
            and bitsPerComponent != 8
        ):
            raise ArgumentException("Wrong bitsPerComponent value with indexed color model")

        self.__bits_per_component: int = bitsPerComponent
        self.__color_table: list[DrColor] = colorTable

    @property
    def color_values(self) -> list[int]:
        return self.__color_values
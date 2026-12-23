from __future__ import annotations

from dotnet.drawing import Color
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.saving.imagepagelayout.multipagelayoutmode import MultiPageLayoutMode
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    MultiPageLayoutMode = _lazy_import(globals(), 'MultiPageLayoutMode', 'aspose.words_foss.model.saving.imagepagelayout.multipagelayoutmode', 'MultiPageLayoutMode')


class MultiPageLayout:
    def __init__(self, mode: MultiPageLayoutMode, columns: int, horizontalGap: float, verticalGap: float) -> None:
        self.__border_width: float
        self.__border_color: DrColor
        self.__back_color: DrColor
        self.__vertical_gap: float
        self.__horizontal_gap: float
        self.__columns: int
        self.__mode: MultiPageLayoutMode
        if horizontalGap < 0:
            raise ArgumentOutOfRangeException("horizontalGap", "Horizontal gap must be non-negative.")

        if verticalGap < 0:
            raise ArgumentOutOfRangeException("verticalGap", "Vertical gap must be non-negative.")

        self.__mode = mode
        self.__columns = columns
        self.__horizontal_gap = horizontalGap
        self.__vertical_gap = verticalGap

        # Set the default values.
        self.border_width = 0.0
        self.border_color = Color.empty
        self.back_color = Color.empty

    @property
    def back_color(self) -> Color:
        return self.__back_color.to_native_color()

    @back_color.setter
    def back_color(self, value: Color) -> None:
        self.__back_color = DrColor.from_native_color(value)

    @property
    def back_color_core(self) -> DrColor:
        return self.__back_color

    @property
    def border_color(self) -> Color:
        return self.__border_color.to_native_color()

    @border_color.setter
    def border_color(self, value: Color) -> None:
        self.__border_color = DrColor.from_native_color(value)

    @property
    def border_color_core(self) -> DrColor:
        return self.__border_color

    @property
    def border_width(self) -> float:
        return self.__border_width

    @border_width.setter
    def border_width(self, value: float) -> None:
        if value < 0:
            raise ArgumentOutOfRangeException("Border width must be non-negative.")

        self.__border_width = value

    @property
    def columns(self) -> int:
        return self.__columns

    @staticmethod
    def grid(columns: int, horizontalGap: float, verticalGap: float) -> MultiPageLayout:
        if columns <= 0:
            raise ArgumentOutOfRangeException("columns", "Columns must be greater than zero.")

        return MultiPageLayout(MultiPageLayoutMode.Grid, columns, horizontalGap, verticalGap)

    @property
    def has_border(self) -> bool:
        return (self.__border_color != DrColor.Empty) and (self.__border_width > 0)

    @staticmethod
    def horizontal(horizontalGap: float) -> MultiPageLayout:
        return MultiPageLayout(MultiPageLayoutMode.Horizontal, 2147483647, horizontalGap, 0.0)

    @property
    def horizontal_gap(self) -> float:
        return self.__horizontal_gap

    @property
    def mode(self) -> MultiPageLayoutMode:
        return self.__mode

    @staticmethod
    def single_page() -> MultiPageLayout:
        return MultiPageLayout(MultiPageLayoutMode.SinglePage, 0, 0.0, 0.0)

    @staticmethod
    def tiff_frames() -> MultiPageLayout:
        return MultiPageLayout(MultiPageLayoutMode.TiffFrames, 0, 0.0, 0.0)

    @staticmethod
    def vertical(verticalGap: float) -> MultiPageLayout:
        return MultiPageLayout(MultiPageLayoutMode.Vertical, 1, 0.0, verticalGap)

    @property
    def vertical_gap(self) -> float:
        return self.__vertical_gap


from inspect import getattr_static as _static

MultiPageLayout.__init__ = _api.keywords(_static(MultiPageLayout, '__init__'), False, [['mode', 'columns', 'horizontalGap', 'verticalGap']])
MultiPageLayout.grid = _api.keywords(_static(MultiPageLayout, 'grid'), True, [['columns', 'horizontalGap', 'verticalGap']])
MultiPageLayout.horizontal = _api.keywords(_static(MultiPageLayout, 'horizontal'), True, [['horizontalGap']])
MultiPageLayout.vertical = _api.keywords(_static(MultiPageLayout, 'vertical'), True, [['verticalGap']])

from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.simpletypes.pictureformat import PictureFormat
else:
    PictureFormat = _lazy_import(globals(), 'PictureFormat', 'aspose.words_foss.model.drawing.charts.core.simpletypes.pictureformat', 'PictureFormat')


class DmlChartPictureOptions:
    def __init__(self) -> None:
        self.__apply_to_front: bool = False
        self.__apply_to_sides: bool = False
        self.__apply_to_end: bool = False
        self.__picture_format: PictureFormat = PictureFormat(0)
        self.__picture_stack_unit: float = 0.0

    @property
    def apply_to_end(self) -> bool:
        return self.__apply_to_end

    @apply_to_end.setter
    def apply_to_end(self, value: bool) -> None:
        self.__apply_to_end = value

    @property
    def apply_to_front(self) -> bool:
        return self.__apply_to_front

    @apply_to_front.setter
    def apply_to_front(self, value: bool) -> None:
        self.__apply_to_front = value

    @property
    def apply_to_sides(self) -> bool:
        return self.__apply_to_sides

    @apply_to_sides.setter
    def apply_to_sides(self, value: bool) -> None:
        self.__apply_to_sides = value

    def clone(self) -> DmlChartPictureOptions:
        return copy.copy(self)

    @property
    def picture_format(self) -> PictureFormat:
        return self.__picture_format

    @picture_format.setter
    def picture_format(self, value: PictureFormat) -> None:
        self.__picture_format = value

    @property
    def picture_stack_unit(self) -> float:
        return self.__picture_stack_unit

    @picture_stack_unit.setter
    def picture_stack_unit(self, value: float) -> None:
        # Value must be greater than zero.
        if self.__picture_stack_unit > 0:
            self.__picture_stack_unit = value
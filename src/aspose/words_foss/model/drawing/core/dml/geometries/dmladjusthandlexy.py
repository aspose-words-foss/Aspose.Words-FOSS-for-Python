from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.geometries.dmladjusthandle import DmlAdjustHandle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.geometries.dmladjusttype import DmlAdjustType
else:
    DmlAdjustType = _lazy_import(globals(), 'DmlAdjustType', 'aspose.words_foss.model.drawing.core.dml.geometries.dmladjusttype', 'DmlAdjustType')


class DmlAdjustHandleXY(DmlAdjustHandle):
    def __init__(self) -> None:
        super().__init__()
        self.__gd_ref_x: str = None
        self.__gd_ref_y: str = None

    def clone(self) -> DmlAdjustHandle:
        return copy.copy(self)

    @property
    def gd_ref_x(self) -> str:
        return self.__gd_ref_x

    @gd_ref_x.setter
    def gd_ref_x(self, value: str) -> None:
        self.__gd_ref_x = value

    @property
    def gd_ref_y(self) -> str:
        return self.__gd_ref_y

    @gd_ref_y.setter
    def gd_ref_y(self, value: str) -> None:
        self.__gd_ref_y = value

    def get_adjust_type(self, adjustName: str) -> DmlAdjustType:
        if DmlAdjustHandle.compare_adjust_names(adjustName, self.gd_ref_x):
            return DmlAdjustType.Coordinate

        if DmlAdjustHandle.compare_adjust_names(adjustName, self.gd_ref_y):
            return DmlAdjustType.Coordinate

        return DmlAdjustType.Unknown
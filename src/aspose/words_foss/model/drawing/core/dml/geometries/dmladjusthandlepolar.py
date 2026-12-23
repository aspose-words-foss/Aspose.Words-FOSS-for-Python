from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.geometries.dmladjusthandle import DmlAdjustHandle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.geometries.dmladjusttype import DmlAdjustType
else:
    DmlAdjustType = _lazy_import(globals(), 'DmlAdjustType', 'aspose.words_foss.model.drawing.core.dml.geometries.dmladjusttype', 'DmlAdjustType')


class DmlAdjustHandlePolar(DmlAdjustHandle):
    def __init__(self) -> None:
        super().__init__()
        self.__gd_ref_ang: str = None
        self.__gd_ref_r: str = None

    def clone(self) -> DmlAdjustHandle:
        return copy.copy(self)

    @property
    def gd_ref_ang(self) -> str:
        return self.__gd_ref_ang

    @gd_ref_ang.setter
    def gd_ref_ang(self, value: str) -> None:
        self.__gd_ref_ang = value

    @property
    def gd_ref_r(self) -> str:
        return self.__gd_ref_r

    @gd_ref_r.setter
    def gd_ref_r(self, value: str) -> None:
        self.__gd_ref_r = value

    def get_adjust_type(self, adjustName: str) -> DmlAdjustType:
        if DmlAdjustHandle.compare_adjust_names(adjustName, self.gd_ref_ang):
            return DmlAdjustType.Angle

        if DmlAdjustHandle.compare_adjust_names(adjustName, self.gd_ref_r):
            return DmlAdjustType.Coordinate

        return DmlAdjustType.Unknown
from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.path.dmladjustableangle import DmlAdjustableAngle
    from aspose.words_foss.model.drawing.core.dml.dmladjustablepoint import DmlAdjustablePoint
else:
    DmlAdjustableAngle = _lazy_import(globals(), 'DmlAdjustableAngle', 'aspose.words_foss.model.drawing.core.dml.path.dmladjustableangle', 'DmlAdjustableAngle')


class DmlConnectionSite:
    def __init__(self, angle: str) -> None:
        self.__angle: DmlAdjustableAngle = DmlAdjustableAngle(angle)
        self.__coordinates: DmlAdjustablePoint = None

    @property
    def angle(self) -> DmlAdjustableAngle:
        return self.__angle

    @angle.setter
    def angle(self, value: DmlAdjustableAngle) -> None:
        self.__angle = value

    def clone(self) -> DmlConnectionSite:
        lhs: DmlConnectionSite = copy.copy(self)

        if self.__coordinates is not None:
            lhs.__coordinates = self.__coordinates.clone()

        # Cloning of the mAngle field is skipped since it is immutable.

        return lhs

    @property
    def coordinates(self) -> DmlAdjustablePoint:
        return self.__coordinates

    @coordinates.setter
    def coordinates(self, value: DmlAdjustablePoint) -> None:
        self.__coordinates = value
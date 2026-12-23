from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')


class DmlRotation3D:
    def __init__(self) -> None:
        self.__latitude: DmlAngle = None
        self.__longitude: DmlAngle = None
        self.__revolution: DmlAngle = None

    def clone(self) -> DmlRotation3D:
        lhs: DmlRotation3D = copy.copy(self)
        if self.__latitude is not None:
            lhs.__latitude = self.__latitude.clone()
        if self.__longitude is not None:
            lhs.__longitude = self.__longitude.clone()
        if self.__revolution is not None:
            lhs.__revolution = self.__revolution.clone()
        return lhs

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value: DmlRotation3D = obj

        return (
            value.latitude == self.latitude
            and value.longitude == self.longitude
            and value.revolution == self.revolution
        )

    def get_hash_code(self) -> int:
        hash_ = 0
        if self.latitude is not None:
            hash_ ^= self.latitude.get_hash_code()
        if self.longitude is not None:
            hash_ ^= self.longitude.get_hash_code()
        if self.revolution is not None:
            hash_ ^= self.revolution.get_hash_code()
        return hash_

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def latitude(self) -> DmlAngle:
        return self.__latitude

    @latitude.setter
    def latitude(self, value: DmlAngle) -> None:
        self.__latitude = value

    @property
    def longitude(self) -> DmlAngle:
        return self.__longitude

    @longitude.setter
    def longitude(self, value: DmlAngle) -> None:
        self.__longitude = value

    @property
    def revolution(self) -> DmlAngle:
        return self.__revolution

    @revolution.setter
    def revolution(self, value: DmlAngle) -> None:
        self.__revolution = value
from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrigdirection import DmlLightRigDirection
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrigtype import DmlLightRigType
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlrotation3d import DmlRotation3D
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DmlLightRigDirection = _lazy_import(globals(), 'DmlLightRigDirection', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrigdirection', 'DmlLightRigDirection')
    DmlLightRigType = _lazy_import(globals(), 'DmlLightRigType', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrigtype', 'DmlLightRigType')


class DmlLightRig:

    def __init__(self) -> None:
        self.__rotation: DmlRotation3D | None = None
        self.__direction: DmlLightRigDirection = DmlLightRigDirection(0)
        self.__light_rig_type: DmlLightRigType = DmlLightRigType(0)

    def clone(self) -> DmlLightRig:
        lhs = copy.copy(self)
        if self.__rotation is not None:
            lhs.__rotation = self.__rotation.clone()

        lhs.__direction = self.__direction
        lhs.__light_rig_type = self.__light_rig_type
        return lhs

    @property
    def direction(self) -> DmlLightRigDirection:
        return self.__direction

    @direction.setter
    def direction(self, value: DmlLightRigDirection) -> None:
        self.__direction = value

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj

        first = value.rotation
        second = self.rotation
        rotation_equal = first is second or (
            first is not None and second is not None and first == second
        )

        return (
            (value.light_rig_type == self.light_rig_type)
            and (value.direction == self.direction)
            and rotation_equal
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_value = 0
        if self.rotation is not None:
            hash_value ^= self.rotation.get_hash_code()

        hash_value ^= int(self.direction)
        hash_value ^= int(self.light_rig_type)

        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def light_rig_type(self) -> DmlLightRigType:
        return self.__light_rig_type

    @light_rig_type.setter
    def light_rig_type(self, value: DmlLightRigType) -> None:
        self.__light_rig_type = value

    @property
    def rotation(self) -> DmlRotation3D:
        return self.__rotation

    @rotation.setter
    def rotation(self, value: DmlRotation3D) -> None:
        self.__rotation = value
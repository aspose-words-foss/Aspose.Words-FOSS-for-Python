from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlpresetcameratype import DmlPresetCameraType
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlrotation3d import DmlRotation3D
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlPresetCameraType = _lazy_import(globals(), 'DmlPresetCameraType', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlpresetcameratype', 'DmlPresetCameraType')


def _object_equals(a: object, b: object) -> bool:
    # object.Equals: the same reference, or both present and equal.
    if a is b:
        return True
    if a is None or b is None:
        return False
    return bool(a == b)


class DmlCamera:
    def __init__(self) -> None:
        self.__fov_angle: DmlAngle = DmlAngle.from_degrees(180.0)
        self.__preset_camera_type: DmlPresetCameraType = DmlPresetCameraType(0)
        self.__zoom: float = 1.0
        self.__rotation: DmlRotation3D = None

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def clone(self) -> DmlCamera:
        lhs = copy.copy(self)
        lhs.__fov_angle = self.__fov_angle.clone()
        lhs.__preset_camera_type = self.__preset_camera_type
        lhs.__zoom = self.__zoom

        if self.__rotation is not None:
            lhs.__rotation = self.__rotation.clone()

        return lhs

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj

        return (
            value.preset_camera_type == self.preset_camera_type
            and mathutil.are_equal(value.zoom, self.zoom)
            and _object_equals(value.fov_angle, self.fov_angle)
            and _object_equals(value.rotation, self.rotation)
        )

    @property
    def fov_angle(self) -> DmlAngle:
        return self.__fov_angle

    @fov_angle.setter
    def fov_angle(self, value: DmlAngle) -> None:
        self.__fov_angle = value

    def get_hash_code(self) -> int:
        result = self.fov_angle.get_hash_code()
        result ^= int(self.preset_camera_type)
        result ^= hash(self.zoom)
        if self.rotation is not None:
            result ^= self.rotation.get_hash_code()
        return result

    @property
    def preset_camera_type(self) -> DmlPresetCameraType:
        return self.__preset_camera_type

    @preset_camera_type.setter
    def preset_camera_type(self, value: DmlPresetCameraType) -> None:
        self.__preset_camera_type = value

    @property
    def rotation(self) -> DmlRotation3D:
        return self.__rotation

    @rotation.setter
    def rotation(self, value: DmlRotation3D) -> None:
        self.__rotation = value

    @property
    def zoom(self) -> float:
        return self.__zoom

    @zoom.setter
    def zoom(self, value: float) -> None:
        self.__zoom = value
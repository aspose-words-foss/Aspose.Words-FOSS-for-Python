from __future__ import annotations

import copy
from typing import Optional, overload

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlbackdropplane import DmlBackdropPlane
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlcamera import DmlCamera
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrig import DmlLightRig
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DmlCamera = _lazy_import(globals(), 'DmlCamera', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlcamera', 'DmlCamera')
    DmlLightRig = _lazy_import(globals(), 'DmlLightRig', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrig', 'DmlLightRig')


class DmlScene3DProperties(DmlExtensionListSource):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, isTheme: bool, /) -> None: ...
    def __init__(self, isTheme: bool = ..., /) -> None:
        super().__init__()
        if isTheme is ...:
            isTheme = False
        self.__camera: Optional[DmlCamera] = None
        self.__light_rig: Optional[DmlLightRig] = None
        self.__backdrop_plane: Optional[DmlBackdropPlane] = None
        self.__is_theme: bool = isTheme

    @property
    def backdrop_plane(self) -> DmlBackdropPlane:
        return self.__backdrop_plane

    @backdrop_plane.setter
    def backdrop_plane(self, value: DmlBackdropPlane) -> None:
        self.__backdrop_plane = value

    @property
    def camera(self) -> DmlCamera:
        if self.__camera is None:
            self.__camera = DmlCamera()
        return self.__camera

    @camera.setter
    def camera(self, value: DmlCamera) -> None:
        self.__camera = value

    def clone(self) -> DmlScene3DProperties:
        lhs: DmlScene3DProperties = copy.copy(self)
        if self.__camera is not None:
            lhs.__camera = self.__camera.clone()

        if self.__light_rig is not None:
            lhs.__light_rig = self.__light_rig.clone()

        if self.__backdrop_plane is not None:
            lhs.__backdrop_plane = self.__backdrop_plane.clone()

        lhs.extensions = self.clone_extensions()

        return lhs

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value: DmlScene3DProperties = obj  # type: ignore

        return (
            value.is_theme == self.is_theme
            and value.camera == self.camera
            and value.light_rig == self.light_rig
            and value.backdrop_plane == self.backdrop_plane
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_code = 0
        hash_code ^= self.camera.get_hash_code()
        hash_code ^= self.light_rig.get_hash_code()
        if self.backdrop_plane is not None:
            hash_code ^= self.backdrop_plane.get_hash_code()
        # A bool's hash code is 1 for true and 0 for false.
        hash_code ^= int(self.is_theme)

        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_theme(self) -> bool:
        return self.__is_theme

    @property
    def light_rig(self) -> DmlLightRig:
        if self.__light_rig is None:
            self.__light_rig = DmlLightRig()
        return self.__light_rig

    @light_rig.setter
    def light_rig(self, value: DmlLightRig) -> None:
        self.__light_rig = value
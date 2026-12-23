from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlpoint3d import DmlPoint3D
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')


class DmlBackdropPlane(DmlExtensionListSource):

    def __init__(self) -> None:
        super().__init__()
        self.__anchor: DmlPoint3D = None
        self.__normal_vector: DmlPoint3D = None
        self.__up_vector: DmlPoint3D = None

    @property
    def anchor(self) -> DmlPoint3D:
        return self.__anchor

    @anchor.setter
    def anchor(self, value: DmlPoint3D) -> None:
        self.__anchor = value

    def clone(self) -> DmlBackdropPlane:
        lhs: DmlBackdropPlane = copy.copy(self)
        lhs.extensions = self.clone_extensions()
        return lhs

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value: DmlBackdropPlane = obj

        return (self.anchor == value.anchor
                and self.normal_vector == value.normal_vector
                and self.up_vector == value.up_vector)

    def get_hash_code(self) -> int:
        hash_value = hash(self.anchor)
        hash_value ^= hash(self.normal_vector)
        hash_value ^= hash(self.up_vector)
        return hash_value

    @property
    def normal_vector(self) -> DmlPoint3D:
        return self.__normal_vector

    @normal_vector.setter
    def normal_vector(self, value: DmlPoint3D) -> None:
        self.__normal_vector = value

    @property
    def up_vector(self) -> DmlPoint3D:
        return self.__up_vector

    @up_vector.setter
    def up_vector(self, value: DmlPoint3D) -> None:
        self.__up_vector = value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()
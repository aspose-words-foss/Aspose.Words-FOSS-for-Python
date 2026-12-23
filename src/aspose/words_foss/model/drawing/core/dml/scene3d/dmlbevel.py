from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlbevelpresettype import DmlBevelPresetType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlBevelPresetType = _lazy_import(globals(), 'DmlBevelPresetType', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlbevelpresettype', 'DmlBevelPresetType')


class DmlBevel:
    def __init__(self) -> None:
        self.__height: float = 0.0
        self.__width: float = 0.0
        self.__bevel_preset_type: DmlBevelPresetType = DmlBevelPresetType.Circle

    @property
    def bevel_preset_type(self) -> DmlBevelPresetType:
        return self.__bevel_preset_type

    @bevel_preset_type.setter
    def bevel_preset_type(self, value: DmlBevelPresetType) -> None:
        self.__bevel_preset_type = value

    def clone(self) -> DmlBevel:
        return copy.copy(self)

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj

        return (
            value.bevel_preset_type == self.bevel_preset_type
            and mathutil.are_equal(value.height, self.height)
            and mathutil.are_equal(value.width, self.width)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_value = 0
        hash_value ^= hash(self.height)
        hash_value ^= hash(self.width)
        hash_value ^= hash(self.bevel_preset_type)
        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def height(self) -> float:
        return self.__height

    @height.setter
    def height(self, value: float) -> None:
        self.__height = value

    @property
    def width(self) -> float:
        return self.__width

    @width.setter
    def width(self, value: float) -> None:
        self.__width = value
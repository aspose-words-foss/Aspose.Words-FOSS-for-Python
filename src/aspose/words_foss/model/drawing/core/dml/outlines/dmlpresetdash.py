from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.outlines.dmldash import DmlDash
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.drawing.core.dml.outlines.dmldashtype import DmlDashType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DashStyle = _lazy_import(globals(), 'DashStyle', 'aspose.words_foss.model.drawing.dashstyle', 'DashStyle')
    DmlDashType = _lazy_import(globals(), 'DmlDashType', 'aspose.words_foss.model.drawing.core.dml.outlines.dmldashtype', 'DmlDashType')


class DmlPresetDash(DmlDash):
    __dash_dot_pattern: list[float] = [4.0, 3.0, 1.0, 3.0]
    __dash_pattern: list[float] = [4.0, 3.0]
    __dot_pattern: list[float] = [1.0, 3.0]
    __large_dash_dot_dot_pattern: list[float] = [8.0, 3.0, 1.0, 3.0, 1.0, 3.0]
    __large_dash_dot_pattern: list[float] = [8.0, 3.0, 1.0, 3.0]
    __large_dash_pattern: list[float] = [8.0, 3.0]

    def __init__(self) -> None:
        super().__init__()
        self.__preset: DashStyle = DashStyle.Solid

    def clone(self) -> DmlDash:
        result = DmlPresetDash()
        result.preset = self.preset
        return result

    @property
    def dash_type(self) -> DmlDashType:
        return DmlDashType.PresetDash

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj

        return value.dash_type == self.dash_type and value.preset == self.preset

    def get_hash_code(self) -> int:
        hash_value = hash(self.dash_type)
        hash_value ^= hash(self.preset)
        return hash_value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def preset(self) -> DashStyle:
        return self.__preset

    @preset.setter
    def preset(self, value: DashStyle) -> None:
        self.__preset = value
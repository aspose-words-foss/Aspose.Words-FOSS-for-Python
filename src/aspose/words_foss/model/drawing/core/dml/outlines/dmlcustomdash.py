from __future__ import annotations
from typing import cast

from aspose.words_foss.model.drawing.core.dml.outlines.dmldash import DmlDash
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import listutil
    from aspose.words_foss.model.drawing.core.dml.outlines.dmldashstop import DmlDashStop
    from aspose.words_foss.model.drawing.core.dml.outlines.dmldashtype import DmlDashType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    listutil = _lazy_import(globals(), 'listutil', 'aspose.foundation.base', 'listutil')
    DmlDashType = _lazy_import(globals(), 'DmlDashType', 'aspose.words_foss.model.drawing.core.dml.outlines.dmldashtype', 'DmlDashType')


class DmlCustomDash(DmlDash):
    def __init__(self) -> None:
        super().__init__()
        self.__dash_stops: list[DmlDashStop] = None  # created on first use by dash_stops

    def clone(self) -> DmlDash:
        result = DmlCustomDash()
        result.dash_stops = []
        for dash_stop in self.dash_stops:
            result.dash_stops.append(dash_stop.clone())
        return result

    @property
    def dash_stops(self) -> list[DmlDashStop]:
        if self.__dash_stops is None:
            self.__dash_stops = []
        return self.__dash_stops

    @dash_stops.setter
    def dash_stops(self, value: list[DmlDashStop]) -> None:
        self.__dash_stops = value

    @property
    def dash_type(self) -> DmlDashType:
        return DmlDashType.CustomDash

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True
        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False
        value = cast(DmlCustomDash, obj)
        return value.dash_type == self.dash_type and listutil.check_are_equals(value.dash_stops, self.dash_stops)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_value = int(self.dash_type)
        for stop in self.dash_stops:
            hash_value ^= stop.get_hash_code()
        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()
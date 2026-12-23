from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')


class DmlDashStop:
    def __init__(self) -> None:
        self.__dash_length: float = 0.0
        self.__space_length: float = 0.0

    def clone(self) -> DmlDashStop:
        result = DmlDashStop()
        result.space_length = self.space_length
        result.dash_length = self.dash_length
        return result

    @property
    def dash_length(self) -> float:
        return self.__dash_length

    @dash_length.setter
    def dash_length(self, value: float) -> None:
        self.__dash_length = value

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj
        return (mathutil.are_equal(value.dash_length, self.dash_length)
                and mathutil.are_equal(value.space_length, self.space_length))

    def get_hash_code(self) -> int:
        result = 0
        result ^= hash(self.dash_length)
        result ^= hash(self.space_length)
        return result

    @property
    def space_length(self) -> float:
        return self.__space_length

    @space_length.setter
    def space_length(self, value: float) -> None:
        self.__space_length = value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()
from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.charts import dmlchartformatcodevalidator
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    dmlchartformatcodevalidator = _lazy_import(globals(), 'dmlchartformatcodevalidator', 'aspose.words_foss.model.drawing.charts', 'dmlchartformatcodevalidator')


class DmlChartNumFormat:
    def __init__(self) -> None:
        self.__source_format_code: str = None
        self.__format_code: str = None
        self.__source_linked: bool = True

    def clone(self) -> DmlChartNumFormat:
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
            (argumentutil.both_are_null(self.format_code, value.format_code) or
             (self.format_code is not None and self.format_code == value.format_code)) and
            (argumentutil.both_are_null(self.source_format_code, value.source_format_code) or
             (self.source_format_code is not None and self.source_format_code == value.source_format_code)) and
            (self.source_linked == value.source_linked)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def format_code(self) -> str:
        return self.__format_code

    @format_code.setter
    def format_code(self, value: str) -> None:
        self.__source_format_code = value
        self.__format_code = dmlchartformatcodevalidator.validate_format_code(value)

    def get_hash_code(self) -> int:
        hash_code = 0
        if self.format_code is not None:
            hash_code ^= hash(self.format_code)
        if self.source_format_code is not None:
            hash_code ^= hash(self.source_format_code)
        hash_code ^= 1 if self.source_linked else 0

        return hash_code

    @property
    def source_format_code(self) -> str:
        return self.__source_format_code

    @property
    def source_linked(self) -> bool:
        return self.__source_linked

    @source_linked.setter
    def source_linked(self, value: bool) -> None:
        self.__source_linked = value
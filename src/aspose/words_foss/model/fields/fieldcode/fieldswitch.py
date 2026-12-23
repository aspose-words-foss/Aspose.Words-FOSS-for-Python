from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.fields.format.fieldformat import FieldFormat
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FieldArgument = _lazy_import(globals(), 'FieldArgument', 'aspose.words_foss.model.fields.fieldcode.fieldargument', 'FieldArgument')
    FieldFormat = _lazy_import(globals(), 'FieldFormat', 'aspose.words_foss.model.fields.format.fieldformat', 'FieldFormat')


class FieldSwitch:
    def __init__(self, range: NodeRange, name: str, argument: FieldArgument) -> None:
        self.__range = range
        self.__name = name
        self.__argument = argument

    @property
    def argument(self) -> FieldArgument:
        return self.__argument

    @overload
    def clone(self, range: NodeRange, /) -> FieldSwitch: ...
    @overload
    def clone(self, argument: FieldArgument, /) -> FieldSwitch: ...
    def clone(self, range: NodeRange | FieldArgument, /) -> FieldSwitch:
        if isinstance(range, FieldArgument):
            return FieldSwitch(self.__range, self.__name, range)
        return FieldSwitch(range, self.__name, self.__argument)

    def get_argument_normalized_text(self) -> str:
        return self.__argument.get_normalized_text() if self.has_argument else None

    @property
    def has_argument(self) -> bool:
        return self.__argument is not None

    def has_name(self, name: str) -> bool:
        return stringutil.equals_ignore_case(self.__name, name)

    @property
    def invariant_name(self) -> str:
        return self.__name.lower()

    @property
    def is_formatting(self) -> bool:
        return FieldSwitch.is_general_format_switch(self.__name)

    @staticmethod
    def is_formatting_switch(switchName: str) -> bool:
        return FieldSwitch.is_picture_switch(switchName) or FieldSwitch.is_general_format_switch(switchName)

    @staticmethod
    def is_general_format_switch(switchName: str) -> bool:
        return switchName == FieldFormat.GeneralFormatSwitch

    @property
    def is_picture(self) -> bool:
        return FieldSwitch.is_picture_switch(self.__name)

    @staticmethod
    def is_picture_switch(switchName: str) -> bool:
        return (
            switchName == FieldFormat.NumericFormatSwitch
            or switchName == FieldFormat.DateTimeFormatSwitch
        )

    @property
    def name(self) -> str:
        return self.__name

    @property
    def range(self) -> NodeRange:
        return self.__range
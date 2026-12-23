from __future__ import annotations

from typing import overload

from aspose.foundation.common.strings.istringbehaviour import IStringBehaviour
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.strings.istring import IString
    from aspose.foundation.common.strings.istringbuilder import IStringBuilder
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
    from aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder import RichStringBuilder
else:
    RichString = _lazy_import(globals(), 'RichString', 'aspose.words_foss.model.fields.fieldcode.strings.richstring', 'RichString')
    RichStringBuilder = _lazy_import(globals(), 'RichStringBuilder', 'aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder', 'RichStringBuilder')


class RichStringBehaviour(IStringBehaviour):
    Instance: RichStringBehaviour

    def __init__(self) -> None:
        pass

    @staticmethod
    def behaviour() -> IStringBehaviour:
        return RichStringBehaviour.Instance

    @overload
    def create_builder(self) -> IStringBuilder: ...

    @overload
    def create_builder(self, value: IString, /) -> IStringBuilder: ...

    @overload
    def create_builder(self, capacity: int, /) -> IStringBuilder: ...

    def create_builder(self, value: IString | int = ..., /) -> IStringBuilder:
        if value is ...:
            return RichStringBuilder()
        return RichStringBuilder(value)

    def create_string(self, value: str) -> IString:
        return RichString.create_from_string(value)

    @property
    def empty_string(self) -> IString:
        return RichString.Empty

    def is_null_or_empty(self, value: IString) -> bool:
        return value is None or value.length == 0

    @staticmethod
    def is_null_or_empty_internal(value: RichString) -> bool:
        return RichStringBehaviour.behaviour().is_null_or_empty(value)


RichStringBehaviour.Instance = RichStringBehaviour()
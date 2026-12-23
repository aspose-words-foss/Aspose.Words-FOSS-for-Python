from __future__ import annotations

from typing import overload

from aspose.foundation.common.strings.istringbehaviour import IStringBehaviour
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.strings.istring import IString
    from aspose.foundation.common.strings.istringbuilder import IStringBuilder
    from aspose.foundation.common.strings.systemstringadapter import SystemStringAdapter
    from aspose.foundation.common.strings.systemstringbuilderadapter import SystemStringBuilderAdapter
    from dotnet.encoding import StringBuilder
else:
    SystemStringAdapter = _lazy_import(globals(), 'SystemStringAdapter', 'aspose.foundation.common.strings.systemstringadapter', 'SystemStringAdapter')
    SystemStringBuilderAdapter = _lazy_import(globals(), 'SystemStringBuilderAdapter', 'aspose.foundation.common.strings.systemstringbuilderadapter', 'SystemStringBuilderAdapter')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class SystemStringBehaviour(IStringBehaviour):
    def __init__(self) -> None:
        super().__init__()

    @overload
    def create_builder(self) -> IStringBuilder: ...

    @overload
    def create_builder(self, value: IString, /) -> IStringBuilder: ...

    @overload
    def create_builder(self, capacity: int, /) -> IStringBuilder: ...

    def create_builder(self, value: IString | int = ..., /) -> IStringBuilder:
        if value is ...:
            return SystemStringBuilderAdapter()
        if isinstance(value, int):
            return SystemStringBuilderAdapter(value)
        return SystemStringBuilderAdapter(StringBuilder(value.value))

    def create_string(self, value: str) -> IString:
        return SystemStringAdapter.create(value)

    @property
    def empty_string(self) -> IString:
        return SystemStringAdapter.Empty

    def is_null_or_empty(self, value: IString) -> bool:
        if value is None:
            return True
        text = value.value
        return text is None or len(text) == 0


SystemStringBehaviour.Instance = SystemStringBehaviour()
from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import cssescape
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.html.css.rules.csspropertynamecomparer import CssPropertyNameComparer
    from dotnet.collections import SortedList
    from dotnet.encoding import StringBuilder
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    cssescape = _lazy_import(globals(), 'cssescape', 'aspose.foundation.common', 'cssescape')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CssPropertyNameComparer = _lazy_import(globals(), 'CssPropertyNameComparer', 'aspose.words_foss.rw.html.css.rules.csspropertynamecomparer', 'CssPropertyNameComparer')
    SortedList = _lazy_import(globals(), 'SortedList', 'dotnet.collections', 'SortedList')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class VmlCssStyleBuilder:
    def __init__(self) -> None:
        self.__sorted_list: SortedList[str, str] = SortedList(CssPropertyNameComparer())

    @overload
    def add(self, propertyName: str, value: int, /) -> None: ...
    @overload
    def add(self, propertyName: str, value: str, /) -> None: ...
    def add(self, propertyName: str, value: int | str, /) -> None:
        if isinstance(value, int):
            self.add(propertyName, formatterpal.int_to_str(value))
            return
        if not stringutil.has_chars(value):
            return
        self.__sorted_list.add(propertyName, value)

    def add_font_family(self, fontName: str) -> None:
        value = fontName
        if not cssescape.is_valid_identifier(fontName):
            value = "'" + fontName + "'"
        self.add("font-family", value)

    def to_css(self) -> str:
        sb = StringBuilder()
        for entry in self.__sorted_list:
            if sb.length > 0:
                sb.append(';')
            sb.append(entry.key)
            sb.append(':')
            sb.append(entry.value)
        return sb.to_string()
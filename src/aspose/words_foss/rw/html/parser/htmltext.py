from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.htmlcommon import htmlutil
    from aspose.foundation.bidi import unicodeutil
    from dotnet.encoding import StringBuilder
else:
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')
    unicodeutil = _lazy_import(globals(), 'unicodeutil', 'aspose.foundation.bidi', 'unicodeutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class HtmlText:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, text: str, /) -> None: ...
    def __init__(self, text: str = ..., /) -> None:
        self.__text: StringBuilder = StringBuilder() if text is ... else StringBuilder(text)

    def append(self, text: HtmlText) -> None:
        self.__text.append(text.__text)

    def clear(self) -> None:
        self.__text.length = 0

    def contains_anything_but_whitespace(self) -> bool:
        for i in range(self.__text.length):
            if not htmlutil.is_whitespace(self.__text[i]):
                return True
        return False

    def contains_anything_but_whitespace_or_null(self) -> bool:
        for i in range(self.__text.length):
            c = self.__text[i]
            if c != '\0' and not htmlutil.is_whitespace(c):
                return True
        return False

    def count_leading_whitespace(self) -> int:
        result = 0
        while result < self.__text.length and htmlutil.is_whitespace(self.__text[result]):
            result += 1
        return result

    def get_all_whitespaces(self) -> str:
        result = StringBuilder()
        for i in range(self.__text.length):
            c = self.__text[i]
            if htmlutil.is_whitespace(c):
                result.append(c)
        return result.to_string()

    def get_as_string(self) -> str:
        return self.__text.to_string()

    def get_leading_whitespace(self) -> str:
        leading_whitespace_count = self.count_leading_whitespace()
        if leading_whitespace_count > 0:
            whitespace = ['\0'] * leading_whitespace_count
            self.__text.copy_to(0, whitespace, 0, leading_whitespace_count)
            return ''.join(whitespace)
        else:
            return ''

    @property
    def is_empty(self) -> bool:
        return self.__text.length == 0

    def remove_leading_line_feed_char(self) -> None:
        if self.__text.length > 0 and self.__text[0] == '\n':
            self.__text.remove(0, 1)

    def replace_null_characters(self) -> None:
        self.__text.replace('\0', unicodeutil.ReplacementChar)

    def strip_null_characters(self) -> None:
        self.__text.replace('\0', '')

    def trim_leading_whitespace(self) -> None:
        leading_whitespace_count = self.count_leading_whitespace()
        if leading_whitespace_count > 0:
            self.__text.remove(0, leading_whitespace_count)
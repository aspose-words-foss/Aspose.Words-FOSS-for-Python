from __future__ import annotations
from typing import overload


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.html.parser.htmlstreambookmark import HtmlStreamBookmark
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    HtmlStreamBookmark = _lazy_import(globals(), 'HtmlStreamBookmark', 'aspose.words_foss.rw.html.parser.htmlstreambookmark', 'HtmlStreamBookmark')


class HtmlStream:
    EofChar: str = '\uffff'

    def __init__(self, html: str) -> None:

        # Preprocess the HTML as described here: http://www.w3.org/TR/html5/syntax.html#preprocessing-the-input-stream
        # The leading BOM character is not removed, because it was removed when the HTML text was loaded.
        preprocessed_html = StringBuilder(html)
        # Convert CRLF to LF, single CR to LF. The order of the line ending replacements is important.
        preprocessed_html.replace("\r\n", "\n")
        preprocessed_html.replace('\r', '\n')

        # It is unlikely that we meet an end-of-file character in an HTML document, but let's secure ourselves against
        # that situation by replacing the end-of-file character with the null character, which will be processed
        # by the HTML tokenizer.
        preprocessed_html.replace(self.EofChar, '\u0000')

        # Positions count the characters of the Python string; a character outside the BMP is one position here, two in C#.
        self.__html: str = preprocessed_html.to_string()
        self.__position: int = -1
        self.__current_char: str = self.EofChar
        self.__next_char: str = self.EofChar

        # Set the current position just before the first character, so the first character will be consumed next.
        self.seek(-1)

    @overload
    def consume_char(self) -> None: ...

    @overload
    def consume_char(self, count: int, /) -> None: ...

    def consume_char(self, count: int = ..., /) -> None:
        if count is ...:
            count = 1
        new_position = self.__position + count
        self.seek(new_position)

    @property
    def current_char(self) -> str:
        return self.__current_char

    def get_bookmarked_text(self, bookmark: HtmlStreamBookmark) -> str:

        start = max(0, bookmark.position)
        length = max(0, self.__position - start)

        return self.__html[start:start + length]

    def is_inside_html(self, position: int) -> bool:
        return (position >= 0) and (position < len(self.__html))

    @property
    def next_char(self) -> str:
        return self.__next_char

    def next_string_equals(self, str: str, asciiCaseInsensitive: bool) -> bool:

        position = self.__position
        for i in range(len(str)):
            position += 1
            if not self.is_inside_html(position):
                return False
            c1 = self.__html[position]
            c2 = str[i]
            if asciiCaseInsensitive:
                c1 = stringutil.ascii_lower_case(c1)
                c2 = stringutil.ascii_lower_case(c2)
            if c1 != c2:
                return False
        return True

    def seek(self, position: int) -> None:

        self.__position = position

        if self.is_inside_html(position):
            self.__current_char = self.__html[position]
        else:
            self.__current_char = self.EofChar

        next_char_position = position + 1
        if self.is_inside_html(next_char_position):
            self.__next_char = self.__html[next_char_position]
        else:
            self.__next_char = self.EofChar

    def set_bookmark(self) -> HtmlStreamBookmark:
        return HtmlStreamBookmark(self, self.__position)

    def unconsume_char(self) -> None:
        new_position = self.__position - 1
        self.seek(new_position)

    def unconsume_to_bookmark(self, bookmark: HtmlStreamBookmark) -> None:

        self.seek(bookmark.position)

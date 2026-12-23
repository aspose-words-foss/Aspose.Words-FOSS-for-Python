from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.rw.txt.reader.paragraphreader.txtlinetype import TxtLineType
    from aspose.words_foss.rw.txt.reader.paragraphreader.txtnumbering import TxtNumbering
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')


class TxtLine:
    @overload
    def __init__(self, lineType: TxtLineType, /) -> None: ...
    @overload
    def __init__(self, text: str, leftIndent: int, lineType: TxtLineType, /) -> None: ...
    def __init__(self, lineType: TxtLineType | str, leftIndent: int = ..., lineType_3: TxtLineType = ..., /) -> None:
        if leftIndent is ...:
            text = ""
            left_indent = 0
            line_type = lineType
        else:
            text = lineType
            if text is None:
                raise ArgumentNullException("text")
            left_indent = leftIndent
            line_type = lineType_3
        self.__text = text
        self.__left_indent = left_indent
        self.__line_type = line_type
        self.__numbering = None
        self.__is_form_feed = False

    @property
    def is_new_section_requested(self) -> bool:
        return self.__is_form_feed

    @is_new_section_requested.setter
    def is_new_section_requested(self, value: bool) -> None:
        self.__is_form_feed = value

    @property
    def left_indent(self) -> int:
        return self.__left_indent

    @property
    def line_type(self) -> TxtLineType:
        return self.__line_type

    @line_type.setter
    def line_type(self, value: TxtLineType) -> None:
        self.__line_type = value

    @property
    def numbering(self) -> TxtNumbering:
        return self.__numbering

    @numbering.setter
    def numbering(self, value: TxtNumbering) -> None:
        self.__numbering = value

    @property
    def text(self) -> str:
        return self.__text
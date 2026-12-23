from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberingstyle import TxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.txtparagraph import TxtParagraph
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


class TxtNumbering:
    def __init__(self, numberingStyle: TxtNumberingStyle, numbers: list[str], numberingText: str) -> None:
        if numberingStyle is None:
            raise ArgumentNullException("numberingStyle")
        if numbers is None:
            raise ArgumentNullException("numbers")
        if numberingText is None:
            raise ArgumentNullException("numberingText")
        self.__numbering_style: TxtNumberingStyle = numberingStyle
        self.__numbers: list[str] = numbers
        self.__text: str = numberingText
        self.__number_position: int = 0
        self.__parent_numbering_paragraph: TxtParagraph = None
        self.__prev_numbering_paragraph: TxtParagraph = None

    def get_last_number(self) -> str:
        i = len(self.__numbers) - 1
        if not (0 <= i < len(self.__numbers)):
            raise IndexOutOfRangeException()
        return self.__numbers[i]

    def is_first_child_for(self, numbering: TxtNumbering) -> bool:
        if (not self.__numbering_style.is_levels_supported
                or self.__numbering_style is not numbering.numbering_style
                or not self.__numbering_style.is_start_number(self.get_last_number())
                or len(self.__numbers) - 1 != len(numbering.numbers)):
            return False

        for i in range(len(self.__numbers) - 1):
            if self.__numbers[i] != numbering.numbers[i]:
                return False

        return True

    def is_prev_sibling_for(self, numbering: TxtNumbering) -> bool:
        if self.__numbering_style is not numbering.numbering_style:
            return False

        if self.__numbering_style.is_bullet:
            return True

        if len(self.__numbers) != len(numbering.numbers):
            return False

        for i in range(len(self.__numbers) - 1):
            if self.__numbers[i] != numbering.numbers[i]:
                return False

        return self.__numbering_style.get_next_number(self.get_last_number()) == numbering.get_last_number()

    def is_start_numbering(self) -> bool:
        return self.__numbering_style.is_bullet or (
            len(self.__numbers) == 1 and self.__numbering_style.is_start_number(self.__numbers[0])
        )

    @property
    def list_level_number(self) -> int:
        return 0 if self.__numbering_style.is_bullet else len(self.__numbers) - 1

    @property
    def number_position(self) -> int:
        return self.__number_position

    @number_position.setter
    def number_position(self, value: int) -> None:
        self.__number_position = value

    @property
    def numbering_style(self) -> TxtNumberingStyle:
        return self.__numbering_style

    @property
    def numbers(self) -> list[str]:
        return self.__numbers

    @property
    def parent_numbering_paragraph(self) -> TxtParagraph:
        return self.__parent_numbering_paragraph

    @parent_numbering_paragraph.setter
    def parent_numbering_paragraph(self, value: TxtParagraph) -> None:
        self.__parent_numbering_paragraph = value

    @property
    def prev_numbering_paragraph(self) -> TxtParagraph:
        return self.__prev_numbering_paragraph

    @prev_numbering_paragraph.setter
    def prev_numbering_paragraph(self, value: TxtParagraph) -> None:
        self.__prev_numbering_paragraph = value

    @property
    def text(self) -> str:
        return self.__text
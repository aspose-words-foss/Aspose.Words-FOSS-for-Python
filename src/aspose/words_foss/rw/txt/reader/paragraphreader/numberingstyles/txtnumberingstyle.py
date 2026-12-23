from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberinginfo import TxtNumberingInfo


class TxtNumberingStyle:
    def __init__(self, isBullet: bool, isLevelsSupported: bool, numberStyle: NumberStyle) -> None:
        self.__detect_numbering_with_whitespaces: bool = True
        self.__is_bullet: bool = isBullet
        self.__is_levels_supported: bool = isLevelsSupported
        self.__number_style: NumberStyle = numberStyle

    def detect_numbering(self, text: str) -> TxtNumberingInfo:
        raise NotImplementedError

    @property
    def detect_numbering_with_whitespaces(self) -> bool:
        return self.__detect_numbering_with_whitespaces

    @detect_numbering_with_whitespaces.setter
    def detect_numbering_with_whitespaces(self, value: bool) -> None:
        self.__detect_numbering_with_whitespaces = value

    def get_next_number(self, prevNumber: str) -> str:
        raise NotImplementedError

    def get_number_format(self, level: int) -> str:
        raise NotImplementedError

    @property
    def is_bullet(self) -> bool:
        return self.__is_bullet

    @property
    def is_levels_supported(self) -> bool:
        return self.__is_levels_supported

    @property
    def is_set(self) -> bool:
        return not self.is_bullet

    def is_start_number(self, value: str) -> bool:
        raise NotImplementedError

    @property
    def number_style(self) -> NumberStyle:
        return self.__number_style
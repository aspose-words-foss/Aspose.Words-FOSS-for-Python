from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
else:
    BidiCharacterType = _lazy_import(globals(), 'BidiCharacterType', 'aspose.foundation.bidi.bidicharactertype', 'BidiCharacterType')


class BidiCharData:
    def __init__(self) -> None:
        self.__char: str = "\x00"
        self.__el: int = 0
        self.__char_type: BidiCharacterType = BidiCharacterType(0)

    @property
    def char(self) -> str:
        return self.__char

    @char.setter
    def char(self, value: str) -> None:
        self.__char = value

    @property
    def char_type(self) -> BidiCharacterType:
        return self.__char_type

    @char_type.setter
    def char_type(self, value: BidiCharacterType) -> None:
        self.__char_type = value

    @property
    def emb_level(self) -> int:
        return self.__el

    @emb_level.setter
    def emb_level(self, value: int) -> None:
        self.__el = value
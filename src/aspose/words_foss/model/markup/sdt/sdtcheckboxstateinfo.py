from __future__ import annotations

import copy


class SdtCheckBoxStateInfo:
    DefaultCheckedStateInfo: SdtCheckBoxStateInfo
    DefaultUncheckedStateInfo: SdtCheckBoxStateInfo

    def __init__(self, fontName: str, characterCode: int) -> None:
        self.__font_name: str = fontName
        self.__character_code: int = characterCode

    @property
    def character_code(self) -> int:
        return self.__character_code

    def clone(self) -> SdtCheckBoxStateInfo:
        lhs = copy.copy(self)
        return lhs

    @property
    def font_name(self) -> str:
        return self.__font_name


SdtCheckBoxStateInfo.DefaultCheckedStateInfo = SdtCheckBoxStateInfo("MS Gothic", 0x2612)
SdtCheckBoxStateInfo.DefaultUncheckedStateInfo = SdtCheckBoxStateInfo("MS Gothic", 0x2610)
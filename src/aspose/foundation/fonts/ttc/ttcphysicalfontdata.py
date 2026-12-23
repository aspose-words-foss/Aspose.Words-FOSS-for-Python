from __future__ import annotations
from aspose.foundation.fonts.physicalfontdata import PhysicalFontData
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.fonts.ifontdata import IFontData


class TtcPhysicalFontData(PhysicalFontData):
    def __init__(self, fileData: IFontData, ttcIndex: int, fullFontName: str) -> None:
        super().__init__(fileData)
        self.__ttc_index = ttcIndex
        self.__full_font_name = fullFontName

    @property
    def full_font_name(self) -> str:
        return self.__full_font_name

    @property
    def is_ttc(self) -> bool:
        return True

    @property
    def ttc_index(self) -> int:
        return self.__ttc_index

    @property
    def ttc_index_present(self) -> bool:
        return self.__ttc_index >= 0
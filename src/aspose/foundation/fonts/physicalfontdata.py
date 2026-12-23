from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.fonts.ifontdata import IFontData


class PhysicalFontData:
    def __init__(self, fileData: IFontData) -> None:
        self.__file_data = fileData

    @property
    def file_data(self) -> IFontData:
        return self.__file_data

    @property
    def is_ttc(self) -> bool:
        return False
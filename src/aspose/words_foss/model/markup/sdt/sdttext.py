from __future__ import annotations
from aspose.words_foss.model.markup.sdt.sdtcontrolproperties import SdtControlProperties
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')


class SdtText(SdtControlProperties):
    def __init__(self, isRichText: bool) -> None:
        super().__init__()
        self.__is_multiline: bool = False
        self.__is_richtext: bool = isRichText

    @property
    def is_multiline(self) -> bool:
        return self.__is_multiline

    @is_multiline.setter
    def is_multiline(self, value: bool) -> None:
        self.__is_multiline = value

    @property
    def type_(self) -> SdtType:
        return SdtType.RichText if self.__is_richtext else SdtType.PlainText
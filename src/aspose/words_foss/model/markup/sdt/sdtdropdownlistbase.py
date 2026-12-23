from __future__ import annotations
import copy

from aspose.words_foss.model.markup.sdt.sdtcontrolproperties import SdtControlProperties
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.sdtlistitemcollection import SdtListItemCollection
else:
    SdtListItemCollection = _lazy_import(globals(), 'SdtListItemCollection', 'aspose.words_foss.model.markup.sdt.sdtlistitemcollection', 'SdtListItemCollection')


class SdtDropDownListBase(SdtControlProperties):
    def __init__(self) -> None:
        super().__init__()
        self.__items: SdtListItemCollection = SdtListItemCollection()

    def clone(self) -> SdtControlProperties:
        lhs = copy.copy(self)
        lhs.__items = self.__items.clone()
        return lhs

    @property
    def list_items(self) -> SdtListItemCollection:
        return self.__items
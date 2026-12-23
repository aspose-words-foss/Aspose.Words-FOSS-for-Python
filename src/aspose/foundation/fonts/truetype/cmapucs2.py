from __future__ import annotations
from aspose.foundation.fonts.truetype.cmap import Cmap
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts.truetype.cmapsubtable import CmapSubtable
    from aspose.foundation.fonts.truetype.cmapsubtableformat4 import CmapSubtableFormat4
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
else:
    CmapSubtableFormat4 = _lazy_import(globals(), 'CmapSubtableFormat4', 'aspose.foundation.fonts.truetype.cmapsubtableformat4', 'CmapSubtableFormat4')


class CmapUcs2(Cmap):
    def __init__(self, charMap: SortedIntegerListGeneric[int], language: int, platformId: int, encodingId: int) -> None:
        super().__init__(charMap, language)
        self.__platform_id: int = platformId
        self.__encoding_id: int = encodingId

    def build_subtables(self) -> list[CmapSubtable]:
        return [CmapSubtableFormat4(self.__platform_id, self.__encoding_id, self.CharMap, self._language)]

    @property
    def is_symbol_encoding(self) -> bool:
        return (self.__platform_id == Cmap.PlatformIdMicrosoft) and (self.__encoding_id == Cmap.MicrosoftEncodingIdSymbol)
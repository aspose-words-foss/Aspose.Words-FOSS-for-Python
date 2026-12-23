from __future__ import annotations
from aspose.foundation.fonts.truetype.cmap import Cmap
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts.truetype.cmapsubtable import CmapSubtable
    from aspose.foundation.fonts.truetype.cmapsubtableformat4 import CmapSubtableFormat4
    from aspose.foundation.fonts.truetype.cmapsubtableformat12 import CmapSubtableFormat12
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
else:
    CmapSubtableFormat4 = _lazy_import(globals(), 'CmapSubtableFormat4', 'aspose.foundation.fonts.truetype.cmapsubtableformat4', 'CmapSubtableFormat4')
    CmapSubtableFormat12 = _lazy_import(globals(), 'CmapSubtableFormat12', 'aspose.foundation.fonts.truetype.cmapsubtableformat12', 'CmapSubtableFormat12')


class CmapWinUcs4(Cmap):
    def __init__(self, charMap: SortedIntegerListGeneric[int], language: int) -> None:
        super().__init__(charMap, language)

    def build_subtables(self) -> list[CmapSubtable]:
        # Specification says that format 4 subtable should be included along with format 12 subtable
        # for backward compatibility.
        # Subtables should be sorted by platform id and then by encoding id.
        return [
            CmapSubtableFormat4(
                Cmap.PlatformIdMicrosoft,
                Cmap.MicrosoftEncodingIdUnicodeUcs2,
                self.CharMap,
                self._language,
            ),
            CmapSubtableFormat12(
                Cmap.PlatformIdMicrosoft,
                Cmap.MicrosoftEncodingIdUnicodeUcs4,
                self.CharMap,
                self._language,
            ),
        ]

    @property
    def is_symbol_encoding(self) -> bool:
        return False
from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.collections.bidirectionalmaps.inttointbidirectionalmap import IntToIntBidirectionalMap
else:
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    IntToIntBidirectionalMap = _lazy_import(globals(), 'IntToIntBidirectionalMap', 'aspose.foundation.collections.bidirectionalmaps.inttointbidirectionalmap', 'IntToIntBidirectionalMap')


class ImportedStylesIstdsCollector:
    def __init__(self) -> None:
        self.__cache: StringToObjDictionary[IntToIntBidirectionalMap] = StringToObjDictionary()

    def get_imported_styles_istds(self, sourceFileName: str) -> IntToIntBidirectionalMap:
        imported_istds = self.__cache[sourceFileName]
        if imported_istds is None:
            imported_istds = IntToIntBidirectionalMap()
            self.__cache[sourceFileName] = imported_istds

        return imported_istds
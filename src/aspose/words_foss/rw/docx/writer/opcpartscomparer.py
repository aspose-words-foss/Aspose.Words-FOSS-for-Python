from __future__ import annotations
from dotnet.collections import IComparer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.stringordinalcomparer import StringOrdinalComparer
    from aspose.foundation.collections import dictionaryextension
else:
    StringOrdinalComparer = _lazy_import(globals(), 'StringOrdinalComparer', 'aspose.foundation.base.stringordinalcomparer', 'StringOrdinalComparer')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')


class OpcPartsComparer(IComparer):
    __override_types: dict[str, int] = {'/[Content_Types].xml': 0, '/_rels/.rels': 1, '/word/document.xml': 2}

    def compare(self, x: str, y: str) -> int:
        if x is None or y is None:
            return StringOrdinalComparer.Default.compare(x, y)

        x_ordinal = dictionaryextension.get_value_or_default(self.__override_types, x, 3)
        y_ordinal = dictionaryextension.get_value_or_default(self.__override_types, y, 3)

        if x_ordinal == y_ordinal:
            return StringOrdinalComparer.Default.compare(x, y)
        return (x_ordinal > y_ordinal) - (x_ordinal < y_ordinal)
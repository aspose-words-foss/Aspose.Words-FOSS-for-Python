from __future__ import annotations

import copy
from typing import TYPE_CHECKING, Iterator

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.footnotes.footnoteseparator import FootnoteSeparator
    from aspose.words_foss.model.footnotes.footnoteseparatortype import FootnoteSeparatorType
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener


class FootnoteSeparatorCollection:
    def __init__(self) -> None:
        self.__items: dict[FootnoteSeparatorType, FootnoteSeparator] = {}

    def add(self, footnoteSeparator: FootnoteSeparator) -> None:
        self.__items[footnoteSeparator.separator_type] = footnoteSeparator

    def clone(self, dstDoc: DocumentBase, nodeCloningListener: INodeCloningListener) -> FootnoteSeparatorCollection:
        lhs = copy.copy(self)
        lhs.__items = {}
        for key, separator in self.__items.items():
            dst_separator = separator.clone(True, nodeCloningListener)
            dst_separator.set_document(dstDoc)
            lhs.__items[key] = dst_separator
        return lhs

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator[FootnoteSeparator]:
        return iter(self.__items.values())

    def __iter__(self) -> Iterator[FootnoteSeparator]:
        return iter(self.get_enumerator())

    @property
    def is_default(self) -> bool:
        for footnote_separator in self:
            if not footnote_separator.is_default:
                return False
        return True

    def __getitem__(self, separatorType: FootnoteSeparatorType) -> FootnoteSeparator:
        return dictionaryextension.get_value_or_null(self.__items, separatorType)


FootnoteSeparatorCollection.get_by_footnote_separator_type = _api.indexer(None)

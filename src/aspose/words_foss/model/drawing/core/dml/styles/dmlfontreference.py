from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.styles.dmlstylereferencebase import DmlStyleReferenceBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.styles.dmlfontcollectionindex import DmlFontCollectionIndex
else:
    DmlFontCollectionIndex = _lazy_import(globals(), 'DmlFontCollectionIndex', 'aspose.words_foss.model.drawing.core.dml.styles.dmlfontcollectionindex', 'DmlFontCollectionIndex')


class DmlFontReference(DmlStyleReferenceBase):

    def __init__(self) -> None:
        super().__init__()
        self.__font_collection_index = DmlFontCollectionIndex(0)

    @property
    def font_collection_index(self) -> DmlFontCollectionIndex:
        return self.__font_collection_index

    @font_collection_index.setter
    def font_collection_index(self, value: DmlFontCollectionIndex) -> None:
        self.__font_collection_index = value
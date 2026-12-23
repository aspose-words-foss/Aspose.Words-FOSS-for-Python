from __future__ import annotations
from aspose.words_foss.rw.html.css.elements.elementdef import ElementDef
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder


class UnknownElementDef(ElementDef):
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        # Unknown elements have no default CSS style.
        pass
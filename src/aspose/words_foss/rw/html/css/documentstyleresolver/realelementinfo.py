from __future__ import annotations
from aspose.words_foss.rw.html.css.documentstyleresolver.htmlelementinfo import HtmlElementInfo
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontent import PseudoElementContent
else:
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')


class RealElementInfo(HtmlElementInfo):
    def __init__(self, element: IHtmlElementProvider, declarations: CssDeclarationCollection, beforePseudoElementDeclarations: CssDeclarationCollection, afterPseudoElementDeclarations: CssDeclarationCollection) -> None:
        super().__init__(element, declarations)
        beforePseudoElementDeclarations.debug_check_all_computed()
        afterPseudoElementDeclarations.debug_check_all_computed()

        self.__before_pseudo_element_declarations: CssDeclarationCollection = beforePseudoElementDeclarations
        self.__after_pseudo_element_declarations: CssDeclarationCollection = afterPseudoElementDeclarations

    @property
    def after_pseudo_element_declarations(self) -> CssDeclarationCollection:
        return self.__after_pseudo_element_declarations

    @property
    def before_pseudo_element_declarations(self) -> CssDeclarationCollection:
        return self.__before_pseudo_element_declarations

    @property
    def generated_content(self) -> PseudoElementContent:
        return None

    @property
    def part(self) -> HtmlElementPart:
        return HtmlElementPart.Element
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
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')


class PseudoElementInfo(HtmlElementInfo):
    def __init__(self, element: IHtmlElementProvider, declarations: CssDeclarationCollection, part: HtmlElementPart, content: PseudoElementContent) -> None:
        super().__init__(element, declarations)
        self.__part: HtmlElementPart = part
        self.__generated_content: PseudoElementContent = content

    @property
    def after_pseudo_element_declarations(self) -> CssDeclarationCollection:
        return CssDeclarationCollection.Empty

    @property
    def before_pseudo_element_declarations(self) -> CssDeclarationCollection:
        return CssDeclarationCollection.Empty

    @property
    def generated_content(self) -> PseudoElementContent:
        return self.__generated_content

    @property
    def part(self) -> HtmlElementPart:
        return self.__part
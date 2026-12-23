from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.csssimpleselector import CssSimpleSelector
from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace import CssNamespace
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    CssNamespace = _lazy_import(globals(), 'CssNamespace', 'aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace', 'CssNamespace')


class CssUniversalSelector(CssSimpleSelector):
    __specificity: CssSelectorSpecificity = CssSelectorSpecificity(0, 0, 0)

    def __init__(self, ns: CssNamespace) -> None:
        super().__init__()
        self.__namespace: CssNamespace = ns

    def make_preferable_style_name(self) -> str:
        return "any"

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        return self.__namespace.matches(element.element_namespace)

    @property
    def specificity(self) -> CssSelectorSpecificity:
        return self.__specificity

    def to_css(self) -> str:
        return self.__namespace.get_prefixed_name("*", CssNamespace.Any.name)
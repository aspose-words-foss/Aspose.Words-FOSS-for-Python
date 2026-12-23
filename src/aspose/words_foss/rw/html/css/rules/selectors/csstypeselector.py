from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
from aspose.words_foss.rw.html.css.rules.selectors.csssimpleselector import CssSimpleSelector
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import cssescape
    from aspose.words_foss.rw.html.css.rules.selectors.csscompoundselector import CssCompoundSelector
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace import CssNamespace
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    cssescape = _lazy_import(globals(), 'cssescape', 'aspose.foundation.common', 'cssescape')
    CssCompoundSelector = _lazy_import(globals(), 'CssCompoundSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csscompoundselector', 'CssCompoundSelector')
    CssNamespace = _lazy_import(globals(), 'CssNamespace', 'aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace', 'CssNamespace')
    CssSelector = _lazy_import(globals(), 'CssSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssselector', 'CssSelector')


class CssTypeSelector(CssSimpleSelector):
    __specificity: CssSelectorSpecificity = CssSelectorSpecificity(0, 0, 1)

    def __init__(self, elementNamespace: CssNamespace, elementLocalName: str) -> None:
        super().__init__()

        self.__namespace: CssNamespace = elementNamespace
        self.__local_name: str = elementLocalName

    @property
    def element_name(self) -> str:
        return self.__local_name

    def make_preferable_style_name(self) -> str:
        return self.__local_name

    @property
    def namespace(self) -> CssNamespace:
        return self.__namespace

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        # Element names are lowercase.
        return (element.element_name == self.__local_name) and self.__namespace.matches(element.element_namespace)

    @property
    def specificity(self) -> CssSelectorSpecificity:
        return self.__specificity

    def to_css(self) -> str:
        escaped_element_name = cssescape.escape_identifier(self.__local_name)
        return self.__namespace.get_prefixed_name(escaped_element_name, CssNamespace.Any.name)

    def with_class(self, className: str) -> CssCompoundSelector:
        class_selector = CssSelector.class_selector(className)
        return CssCompoundSelector(self, class_selector)
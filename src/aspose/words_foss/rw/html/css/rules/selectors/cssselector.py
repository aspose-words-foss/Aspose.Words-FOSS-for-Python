from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace import CssNamespace
    from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
else:
    CssNamespace = _lazy_import(globals(), 'CssNamespace', 'aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace', 'CssNamespace')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssselectormatcher import CssSelectorMatcher


class CssSelector(ABC):
    __names_of_attributes_with_case_insensitive_values: dict[str, bool]

    @classmethod
    def _static_init(cls) -> None:
        # Names of attributes whose values are case-insensitive.
        # The list of attributes is taken from here: http://rakaz.nl/2006/10/css-selector-bugs-case-sensitivity.html
        # This list is also used at least by Konqueror (https://bugs.kde.org/show_bug.cgi?id=135505)
        # and by Mozilla (https://bugzilla.mozilla.org/show_bug.cgi?id=357614)
        names = [
    'accept', 'accept-charset', 'align', 'alink', 'axis', 'bgcolor', 'charset', 'checked', 'clear',
    'codetype', 'color', 'compact', 'declare', 'defer', 'dir', 'disabled', 'enctype', 'face',
    'frame', 'hreflang', 'http-equiv', 'lang', 'language', 'link', 'media', 'method', 'multiple',
    'nohref', 'noresize', 'noshade', 'nowrap', 'readonly', 'rel', 'rev', 'rules', 'scope',
    'scrolling', 'selected', 'shape', 'target', 'text', 'type', 'valign', 'valuetype', 'vlink',
]

        # Attribute names are placed into a hash table for performance reasons.
        table: dict[str, bool] = {}
        for name in names:
            table[name] = False
        cls.__names_of_attributes_with_case_insensitive_values = table

    @staticmethod
    def attribute_value_is_case_insensitive(attributeName: str) -> bool:

        return attributeName in CssSelector.__names_of_attributes_with_case_insensitive_values

    @staticmethod
    def before(elementName: str) -> "CssCompoundSelector":
        from aspose.words_foss.rw.html.css.rules.selectors.csscompoundselector import CssCompoundSelector
        from aspose.words_foss.rw.html.css.rules.selectors.csspseudoelementselector import CssPseudoElementSelector

        return CssCompoundSelector(
            CssSelector.element(elementName),
            CssPseudoElementSelector(HtmlElementPart.Before, "before"),
        )

    @staticmethod
    def class_selector(className: str) -> "CssClassSelector":
        from aspose.words_foss.rw.html.css.rules.selectors.cssclassselector import CssClassSelector

        return CssClassSelector(className)

    @abstractmethod
    def create_matcher(self, documentMode: CssDocumentMode) -> "CssSelectorMatcher":
        raise NotImplementedError

    @staticmethod
    def element(elementName: str) -> "CssTypeSelector":
        from aspose.words_foss.rw.html.css.rules.selectors.csstypeselector import CssTypeSelector

        return CssTypeSelector(CssNamespace.Any, elementName)

    def get_preferable_style_name(self) -> str:
        style_name = self.make_preferable_style_name()
        return style_name

    @abstractmethod
    def make_preferable_style_name(self) -> str:
        raise NotImplementedError

    @property
    def selected_part(self) -> HtmlElementPart:
        # Most selectors work not with pseudo-elements but with whole HTML elements.
        return HtmlElementPart.Element

    @property
    @abstractmethod
    def specificity(self) -> CssSelectorSpecificity:
        raise NotImplementedError

    @abstractmethod
    def to_css(self) -> str:
        raise NotImplementedError

    def to_string(self) -> str:
        return self.to_css()

    def __str__(self) -> str:
        return self.to_string()


CssSelector._static_init()
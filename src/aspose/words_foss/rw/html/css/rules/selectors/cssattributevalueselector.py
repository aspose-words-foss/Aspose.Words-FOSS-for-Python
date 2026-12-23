from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.cssattributeselector import CssAttributeSelector
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace import CssNamespace
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CssSelector = _lazy_import(globals(), 'CssSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssselector', 'CssSelector')


class CssAttributeValueSelector(CssAttributeSelector):

    def __init__(self, attributeNamespace: CssNamespace, attributeLocalName: str, value: str) -> None:
        super().__init__(attributeNamespace, attributeLocalName, "=", value)
        # Empty constructor. Everything is set up by the base class.

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        # HTML has no means to specify namespaces of attributes, and none of HTML attribute has a namespace.
        if self.attribute_namespace.is_specific and not self.attribute_namespace.is_empty:
            return False

        attribute_value = element.get_attribute_value(self.attribute_local_name)
        if attribute_value is None:
            return False
        if CssSelector.attribute_value_is_case_insensitive(self.attribute_local_name):
            return stringutil.equals_ignore_case(self.value, attribute_value)
        # Case-sensitive ordinal comparison.
        return self.value == attribute_value
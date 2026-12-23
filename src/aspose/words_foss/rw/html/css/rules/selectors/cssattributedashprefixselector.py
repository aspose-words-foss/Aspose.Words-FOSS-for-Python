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


class CssAttributeDashPrefixSelector(CssAttributeSelector):

    def __init__(self, attributeNamespace: CssNamespace, attributeLocalName: str, value: str) -> None:
        super().__init__(attributeNamespace, attributeLocalName, "|=", value)
        # Empty constructor. Everything is set up by the base class.

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        # HTML has no means to specify namespaces of attributes, and none of HTML attribute has a namespace.
        if self.attribute_namespace.is_specific and not self.attribute_namespace.is_empty:
            return False

        actual_value = element.get_attribute_value(self.attribute_local_name)
        if actual_value is None:
            return False

        if CssSelector.attribute_value_is_case_insensitive(self.attribute_local_name):
            if stringutil.equals_ignore_case(actual_value, self.value):
                return True
        else:
            # Ordinal (case-sensitive) comparison.
            if actual_value == self.value:
                return True

        prefix = self.value + '-'
        # C# lengths and Substring count UTF-16 code units, so compare the encoded units.
        prefix_bytes = len(prefix.encode("utf-16-le", "surrogatepass"))
        actual_bytes = actual_value.encode("utf-16-le", "surrogatepass")
        if len(actual_bytes) < prefix_bytes:
            return False

        attribute_prefix = actual_bytes[:prefix_bytes].decode("utf-16-le", "surrogatepass")
        if CssSelector.attribute_value_is_case_insensitive(self.attribute_local_name):
            return stringutil.equals_ignore_case(attribute_prefix, prefix)
        else:
            # Ordinal (case-sensitive) comparison.
            return attribute_prefix == prefix
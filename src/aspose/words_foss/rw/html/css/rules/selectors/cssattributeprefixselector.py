from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.cssattributeselector import CssAttributeSelector
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace import CssNamespace
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class CssAttributePrefixSelector(CssAttributeSelector):
    def __init__(self, attributeNamespace: CssNamespace, attributeLocalName: str, value: str) -> None:
        # Empty constructor. Everything is set up by the base class.
        super().__init__(attributeNamespace, attributeLocalName, "^=", value)

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        # HTML has no means to specify namespaces of attributes, and none of HTML attribute has a namespace.
        if self.attribute_namespace.is_specific and not self.attribute_namespace.is_empty:
            return False

        # C# Length counts UTF-16 code units: compare the encoded units.
        value_units = self.value.encode("utf-16-le", "surrogatepass")
        if len(value_units) == 0:
            return False

        actual_value = element.get_attribute_value(self.attribute_local_name)
        if actual_value is None:
            return False
        actual_units = actual_value.encode("utf-16-le", "surrogatepass")
        if len(actual_units) < len(value_units):
            return False

        prefix_units = actual_units[:len(value_units)]
        if self.attribute_value_is_case_insensitive(self.attribute_local_name):
            attribute_prefix = prefix_units.decode("utf-16-le", "surrogatepass")
            return stringutil.equals_ignore_case(attribute_prefix, self.value)
        # Ordinal (case-sensitive) comparison.
        return prefix_units == value_units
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


def _utf16_bytes(text: str) -> bytes:
    # C# Length and Substring count UTF-16 code units, lone surrogates included.
    return text.encode("utf-16-le", "surrogatepass")


class CssAttributeSuffixSelector(CssAttributeSelector):
    def __init__(self, attributeNamespace: CssNamespace, attributeLocalName: str, value: str) -> None:
        super().__init__(attributeNamespace, attributeLocalName, "$=", value)
        # Empty constructor. Everything is set up by the base class.

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        # HTML has no means to specify namespaces of attributes, and all of HTML attribute have empty namespace.
        if self.attribute_namespace.is_specific and not self.attribute_namespace.is_empty:
            return False

        value_bytes = _utf16_bytes(self.value)
        value_length = len(value_bytes) // 2
        if value_length == 0:
            return False

        actual_value = element.get_attribute_value(self.attribute_local_name)
        if actual_value is None:
            return False
        actual_bytes = _utf16_bytes(actual_value)
        actual_length = len(actual_bytes) // 2
        if actual_length < value_length:
            return False

        suffix_bytes = actual_bytes[2 * (actual_length - value_length):]
        if CssSelector.attribute_value_is_case_insensitive(self.attribute_local_name):
            suffix = suffix_bytes.decode("utf-16-le", "surrogatepass")
            return stringutil.equals_ignore_case(suffix, self.value)
        # Ordinal (case-sensitive) comparison.
        return suffix_bytes == value_bytes
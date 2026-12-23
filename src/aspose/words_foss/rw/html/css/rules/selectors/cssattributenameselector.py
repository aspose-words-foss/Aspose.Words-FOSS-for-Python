from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.selectors.cssattributeselector import CssAttributeSelector
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace import CssNamespace
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class CssAttributeNameSelector(CssAttributeSelector):

    def __init__(self, attributeNamespace: CssNamespace, attributeLocalName: str) -> None:
        super().__init__(attributeNamespace, attributeLocalName, None, None)
        # Empty constructor. Everything is set up by the base class.

    def selects(self, element: IElementProvider, documentMode: CssDocumentMode) -> bool:
        # HTML has no means to specify namespaces of attributes, and none of HTML attribute has a namespace.
        if self.attribute_namespace.is_specific and not self.attribute_namespace.is_empty:
            return False

        return element.get_attribute_value(self.attribute_local_name) is not None
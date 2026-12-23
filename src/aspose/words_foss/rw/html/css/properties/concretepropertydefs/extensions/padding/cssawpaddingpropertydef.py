from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingindividualpropertydefbase import CssPaddingIndividualPropertyDefBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellformat import CellFormat
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html import htmlconstants
else:
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')


class CssAwPaddingPropertyDef(CssPaddingIndividualPropertyDefBase):

    def __init__(self, name: str) -> None:
        super().__init__(name)

    def to_cell_format(self, propertyValue: CssPropertyValue, cellFormat: CellFormat) -> None:

        cssValue = propertyValue.first_value
        ok, padding = CssPaddingIndividualPropertyDefBase.convert_value_to_padding(cssValue)
        if ok:
            name = self.name
            if name == htmlconstants.AsposePaddingTop:
                cellFormat.top_padding = padding
            elif name == htmlconstants.AsposePaddingRight:
                cellFormat.right_padding = padding
            elif name == htmlconstants.AsposePaddingBottom:
                cellFormat.bottom_padding = padding
            elif name == htmlconstants.AsposePaddingLeft:
                cellFormat.left_padding = padding
            else:
                pass

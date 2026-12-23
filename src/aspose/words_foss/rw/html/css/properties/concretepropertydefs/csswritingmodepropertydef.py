from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellformat import CellFormat
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.cssutil import css_to_text_orientation
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    css_to_text_orientation = _lazy_import(globals(), 'css_to_text_orientation', 'aspose.words_foss.rw.html.css.cssutil', 'css_to_text_orientation')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssWritingModePropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "writing-mode",
            True,
            CssValue.horizontal_tb(),
            CssValueFilter.values(
                CssValue.horizontal_tb(),
                CssValue.vertical_rl(),
                CssValue.vertical_lr(),
                CssValue.lr_tb(),
                CssValue.rl_tb(),
                CssValue.tb_rl(),
                CssValue.bt_rl(),
                CssValue.tb_lr(),
                CssValue.bt_lr()))

    def to_cell_format(self, propertyValue: CssPropertyValue, cellFormat: CellFormat) -> None:

        cssValue: CssValue = propertyValue.first_value
        if cssValue.value_type == CssValueType.Identifier:
            cellFormat.orientation = css_to_text_orientation(cssValue.value)
        else:
            pass

from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellformat import CellFormat
    from aspose.words_foss.model.tables.cellverticalalignment import CellVerticalAlignment
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    CellVerticalAlignment = _lazy_import(globals(), 'CellVerticalAlignment', 'aspose.words_foss.model.tables.cellverticalalignment', 'CellVerticalAlignment')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssVerticalAlignPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "vertical-align",
            False,
            CssValue.baseline(),
            # baseline | sub | super | top | text-top | middle | bottom | text-bottom | <percentage> | <length>
            CssValueFilter.any_of(
                CssValueFilter.values(
                    CssValue.baseline(),
                    CssValue.sub(),
                    CssValue.super(),
                    CssValue.top(),
                    CssValue.text_top(),
                    CssValue.middle(),
                    CssValue.bottom(),
                    CssValue.text_bottom(),
                ),
                CssValueFilter.Percentage,
                CssValueFilter.Length,
            ),
        )

    def to_cell_format(self, propertyValue: CssPropertyValue, cellFormat: CellFormat) -> None:

        cssValue: CssValue = propertyValue.first_value
        valueType = cssValue.value_type
        if valueType in (CssValueType.Length, CssValueType.Percentage):
            pass
        elif valueType == CssValueType.Identifier:
            # WORDSNET-11645 MS Word imports baseline as bottom though this doesn't provide proper look.
            # Don't see how we can do better so here we duplicates MS Word's behavior.
            if cssValue.equals(CssValue.baseline()):
                cellFormat.vertical_alignment = CellVerticalAlignment.Bottom
            elif cssValue.equals(CssValue.top()):
                cellFormat.vertical_alignment = CellVerticalAlignment.Top
            elif cssValue.equals(CssValue.center()):
                cellFormat.vertical_alignment = CellVerticalAlignment.Center
            elif cssValue.equals(CssValue.bottom()):
                cellFormat.vertical_alignment = CellVerticalAlignment.Bottom
            else:
                cellFormat.vertical_alignment = CellVerticalAlignment.Center
        else:
            pass

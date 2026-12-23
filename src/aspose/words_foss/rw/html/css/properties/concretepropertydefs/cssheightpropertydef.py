from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from aspose.words_foss.model.tables.row import Row
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
    from aspose.words_foss.model.text.heightrule import HeightRule
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')


class CssHeightPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        super().__init__(
            "height",
            False,
            CssValue.auto(),
            # <length> | <percentage> | auto
            CssValueFilter.any_of(
                CssValueFilter.NonNegativeQuirkyLength,
                CssValueFilter.NonNegativePercentage,
                CssValueFilter.value(CssValue.auto()),
            ),
        )
        # Empty constructor.

    def to_row(self, propertyValue: CssPropertyValue, row: Row) -> None:

        height = cssutil.length_to_point(propertyValue)
        if not mathutil.are_equal(height, -1.7976931348623157e308):
            row.row_format.height = height
            row.row_format.height_rule = HeightRule.AtLeast
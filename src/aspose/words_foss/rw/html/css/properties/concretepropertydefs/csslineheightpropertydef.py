from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css.properties.csscascadecontext import CssCascadeContext
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssPropertyValue = _lazy_import(globals(), 'CssPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue', 'CssPropertyValue')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssLineHeightPropertyDef(CssIndividualSimplePropertyDef):
    def __init__(self) -> None:
        # normal | <number> | <length> | <percentage>
        super().__init__(
            "line-height",
            True,
            CssValue.normal(),
            CssValueFilter.any_of(
                CssValueFilter.value(CssValue.normal()),
                CssValueFilter.NonNegativeNumber,
                CssValueFilter.NonNegativeLength,
                CssValueFilter.NonNegativePercentage,
            ),
        )

    def to_computed_value_core(self, specifiedValue: CssPropertyValue, cssContext: CssCascadeContext) -> CssPropertyValue:
        if (specifiedValue.count == 1
                and specifiedValue.first_value.value_type == CssValueType.Percentage
                and not mathutil.is_zero(cssContext.element_font_size)):
            percentage = specifiedValue.first_value
            line_height_in_points = cssContext.element_font_size * percentage.double_value / 100
            computed_line_height = CssLengthValue(line_height_in_points, CssUnit.Pt)
            specifiedValue = CssPropertyValue(computed_line_height)
        return self.compute_relative_length_value(specifiedValue, cssContext)
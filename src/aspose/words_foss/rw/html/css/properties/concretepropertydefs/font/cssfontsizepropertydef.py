from __future__ import annotations
import sys

from aspose.words_foss.rw.html.css.properties.cssindividualsimplepropertydef import CssIndividualSimplePropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.rw.html.css.properties.csscascadecontext import CssCascadeContext
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.properties.cssvaluefilter import CssValueFilter
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssPropertyValue = _lazy_import(globals(), 'CssPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue', 'CssPropertyValue')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueFilter = _lazy_import(globals(), 'CssValueFilter', 'aspose.words_foss.rw.html.css.properties.cssvaluefilter', 'CssValueFilter')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssFontSizePropertyDef(CssIndividualSimplePropertyDef):
    __larger_smaller_ratio: float = 1.2

    def __init__(self) -> None:
        super().__init__(
            "font-size",
            True,
            CssValue.medium(),
            # <absolute-size> | <relative-size> | <length> | <percentage> | inherit
            CssValueFilter.any_of(
                CssValueFilter.values(
                    CssValue.xx_small(),
                    CssValue.x_small(),
                    CssValue.small(),
                    CssValue.medium(),
                    CssValue.xx_large(),
                    CssValue.x_large(),
                    CssValue.large(),
                    CssValue.xxx_large(),
                    CssValue.larger(),
                    CssValue.smaller()),
                CssValueFilter.NonNegativeQuirkyLength,
                CssValueFilter.NonNegativePercentage))
        # Empty constructor.

    @staticmethod
    def get_equivalent_length_value(value: CssValue) -> CssValue:
        result = value
        value_type = value.value_type
        if value_type == CssValueType.Identifier:
            font_size = -1.0
            if value.equals(CssValue.xx_small()):
                font_size = 7.0
            elif value.equals(CssValue.x_small()):
                font_size = 7.5
            elif value.equals(CssValue.small()):
                font_size = 10.0
            elif value.equals(CssValue.medium()):
                font_size = 12.0
            elif value.equals(CssValue.large()):
                font_size = 13.5
            elif value.equals(CssValue.x_large()):
                font_size = 18.0
            elif value.equals(CssValue.xx_large()):
                font_size = 24.0
            elif value.equals(CssValue.xxx_large()):
                font_size = 24.0 * 1.5
            else:
                if value.equals(CssValue.larger()):
                    result = CssLengthValue(CssFontSizePropertyDef.__larger_smaller_ratio, CssUnit.Em)
                elif value.equals(CssValue.smaller()):
                    result = CssLengthValue(1 / CssFontSizePropertyDef.__larger_smaller_ratio, CssUnit.Em)
            if font_size > 0:
                result = CssLengthValue(font_size, CssUnit.Pt)
        elif value_type == CssValueType.Percentage:
            percentage_value = value
            percents = percentage_value.double_value / 100
            result = CssLengthValue(percents, CssUnit.Em)
        elif value_type in (
            CssValueType.String,
            CssValueType.Number,
            CssValueType.Length,
            CssValueType.Uri,
            CssValueType.Comma,
            CssValueType.Solidus,
        ):
            pass
        else:
            pass
        return result

    def to_computed_value_core(self, specifiedValue: CssPropertyValue, cssContex: CssCascadeContext) -> CssPropertyValue:
        if specifiedValue.count == 1:
            # Replace identifiers (like 'smaller' or 'larger') with equivalent lengths.
            # Also replace percentages with lengths in Em units.
            css_value = specifiedValue.first_value
            equivalent_length_value = CssFontSizePropertyDef.get_equivalent_length_value(css_value)
            if equivalent_length_value is not css_value:
                specifiedValue = CssPropertyValue(equivalent_length_value)

            # Computation of relative 'font-size' values differs from other CSS values. 'em' and 'ex' for this property
            # refer to 'font-size' of the parent element, not to this element itself.
            # Note that this rule also further converts values created for special identifiers like 'smaller' or 'larger'.
            value_as_length = specifiedValue.first_value
            if isinstance(value_as_length, CssLengthValue) and value_as_length.is_relative:
                absolute_length = cssutil.relative_length_to_point(
                    value_as_length,
                    cssContex.root_element_declarations,
                    cssutil.compute_font_size(cssContex.parent_element_declarations))
                if not mathutil.are_equal(absolute_length, -sys.float_info.max):
                    specifiedValue = CssPropertyValue(CssLengthValue(absolute_length, CssUnit.Pt))

        return specifiedValue
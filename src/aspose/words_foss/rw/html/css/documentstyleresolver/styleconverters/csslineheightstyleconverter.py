from __future__ import annotations
import math
import sys

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.csscomputeddeclaration import CssComputedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
else:
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CssComputedDeclaration = _lazy_import(globals(), 'CssComputedDeclaration', 'aspose.words_foss.rw.html.css.rules.csscomputeddeclaration', 'CssComputedDeclaration')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    LineSpacingRule = _lazy_import(globals(), 'LineSpacingRule', 'aspose.words_foss.model.text.linespacingrule', 'LineSpacingRule')


def to_paragraph_format(declarations: CssDeclarationCollection, paragraphFormat: ParagraphFormat, applyFormattingAsMsWord: bool) -> None:
    double_min = -sys.float_info.max

    line_height_declaration = declarations["line-height"]
    if line_height_declaration is None:
        return
    if line_height_declaration.value.count != 1:
        return

    computed_line_height = line_height_declaration if isinstance(line_height_declaration, CssComputedDeclaration) else None
    is_percentage_specified = (computed_line_height is not None) and (
        computed_line_height.original_specified_value.first_value.value_type == CssValueType.Percentage
    )
    if is_percentage_specified:
        # Percentage is computed into absolute length during style resolution but it has a special meaning for HTML
        # import, because we convert percentage into line height multiplicator. Thus we need to know whether
        # the 'line-height' value was specified in percentage terms.
        # Because of this behavior, line heights in imported documents differ from that of documents rendered in
        # browsers. However, MS Word produces the same results. See WORDSNET-11773
        specified_value = computed_line_height.original_specified_value.first_value
        paragraphFormat.line_spacing_rule = LineSpacingRule.Multiple
        lines = specified_value.double_value / 100
        # MS Word has a little bit another rounding for the line spacing value.
        if applyFormattingAsMsWord:
            twips_value = convertutilcore.line_to_point(lines) * convertutilcore.TwipsPerPoint
            if math.isnan(twips_value):
                twips = 0
            elif twips_value >= 2147483647:
                twips = 2147483647
            elif twips_value <= -2147483648:
                twips = -2147483648
            else:
                twips = math.trunc(twips_value)
            paragraphFormat.line_spacing = convertutilcore.twip_to_point(twips)
        else:
            paragraphFormat.line_spacing = convertutilcore.line_to_point(lines)
    else:
        css_value = line_height_declaration.value.first_value
        value_type = css_value.value_type
        if value_type == CssValueType.Percentage:
            # Percentage must be computed into absolute length during style resolution, and we should
            # never get here.
            pass
        elif value_type == CssValueType.Number:
            number_value = css_value.double_value
            if number_value > 0:
                font_size_declaration = declarations["font-size"]
                if font_size_declaration is not None:
                    font_size = cssutil.length_to_point(font_size_declaration.value)
                else:
                    font_size = cssutil.DefaultFontSize
                if not mathutil.are_equal(font_size, double_min):
                    paragraphFormat.line_spacing_rule = LineSpacingRule.AtLeast
                    paragraphFormat.line_spacing = font_size * number_value
        else:
            length = cssutil.length_to_point(css_value)
            if not mathutil.are_equal(length, double_min):
                paragraphFormat.line_spacing_rule = LineSpacingRule.AtLeast
                paragraphFormat.line_spacing = length
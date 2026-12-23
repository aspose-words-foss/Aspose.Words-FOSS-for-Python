from __future__ import annotations
import re
import sys
from typing import overload

from aspose.words_foss.model.text.baselinealignment import BaselineAlignment
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.sectionstart import SectionStart
from aspose.words_foss.model.sections.textflow import TextFlow
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import nullableboolutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.rw.html.cssblockflowdirection import CssBlockFlowDirection
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdirection import CssDirection
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.cssstyle import CssStyle
    from aspose.words_foss.rw.html.css.cssunicodebidi import CssUnicodeBidi
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.rw.html.parser.htmldocumentmode import HtmlDocumentMode
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.sections.pagesetup import PageSetup
    from aspose.words_foss.model.text.textorientation import TextOrientation
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    nullableboolutil = _lazy_import(globals(), 'nullableboolutil', 'aspose.foundation.base', 'nullableboolutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    CssBlockFlowDirection = _lazy_import(globals(), 'CssBlockFlowDirection', 'aspose.words_foss.rw.html.cssblockflowdirection', 'CssBlockFlowDirection')
    CssBorder = _lazy_import(globals(), 'CssBorder', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder', 'CssBorder')
    CssDirection = _lazy_import(globals(), 'CssDirection', 'aspose.words_foss.rw.html.css.cssdirection', 'CssDirection')
    CssDocumentMode = _lazy_import(globals(), 'CssDocumentMode', 'aspose.words_foss.rw.html.css.cssdocumentmode', 'CssDocumentMode')
    CssPropertyValue = _lazy_import(globals(), 'CssPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue', 'CssPropertyValue')
    CssUnicodeBidi = _lazy_import(globals(), 'CssUnicodeBidi', 'aspose.words_foss.rw.html.css.cssunicodebidi', 'CssUnicodeBidi')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    HtmlDocumentMode = _lazy_import(globals(), 'HtmlDocumentMode', 'aspose.words_foss.rw.html.parser.htmldocumentmode', 'HtmlDocumentMode')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    TextOrientation = _lazy_import(globals(), 'TextOrientation', 'aspose.words_foss.model.text.textorientation', 'TextOrientation')

DefaultFontSize: float = 12.0
DefaultBlockWidth: int = 612
__classes_regex: re.Pattern[str] = re.compile(r"[^ \t\r\n\f]+")


def absolute_length_to_point(lengthValue: CssValue) -> float:
    length = -sys.float_info.max
    if lengthValue.value_type == CssValueType.Length:
        cssLength = lengthValue
        unit = cssLength.unit
        if unit in (CssUnit.Em, CssUnit.Ex, CssUnit.Rem):
            pass
        elif unit in (CssUnit.None_, CssUnit.In, CssUnit.Cm, CssUnit.Mm,
                      CssUnit.Pt, CssUnit.Pc, CssUnit.Px):
            length = cssLength.get_length(CssUnit.Pt)
        else:
            pass
    elif lengthValue.value_type == CssValueType.Number:
        cssNumber = lengthValue
        length = cssNumber.quirky_length_to_point()
    return length


def baseline_alignment_to_css(alignment: BaselineAlignment) -> CssValue:
    if alignment == BaselineAlignment.Center:
        return CssValue.middle()
    if alignment == BaselineAlignment.Top:
        return CssValue.top()
    if alignment == BaselineAlignment.Bottom:
        return CssValue.bottom()
    return CssValue.baseline()


def compute_font_size(cssDeclarations: CssDeclarationCollection) -> float:
    fontSize = -sys.float_info.max
    if cssDeclarations is not None:
        parentFontSizeDeclaration = cssDeclarations["font-size"]
        if parentFontSizeDeclaration is not None and parentFontSizeDeclaration.value.count == 1:
            fontSize = absolute_length_to_point(parentFontSizeDeclaration.value.first_value)

    if mathutil.is_min_value(fontSize):
        fontSize = DefaultFontSize

    return fontSize


def creates_html_block(elementName: str, elementDeclarations: CssDeclarationCollection, applyFormattingAsMsWord: bool) -> bool:
    if elementName == "body":
        # The HTML body element creates HTML blocks only if it has appropriate declarations
        # or it is imported from the alt-chunk document.
        return applyFormattingAsMsWord or has_html_block_properties(elementDeclarations)
    if elementName == "blockquote":
        # These elements always create HTML blocks.
        return True
    if elementName == "div":
        # In MS Word, div elements that specify document sections don't create HTML blocks.
        # Neither do div elements that represent headers and footers.
        return (not applyFormattingAsMsWord) or (
            elementDeclarations["page"] is None and elementDeclarations["mso-element"] is None)
    return False


def css_block_flow_direction_to_ms_writing_mode(blockFlowDirection: CssBlockFlowDirection) -> str:
    if blockFlowDirection == CssBlockFlowDirection.HorizontalTb:
        return "lr-tb"
    if blockFlowDirection == CssBlockFlowDirection.VerticalRl:
        return "tb-rl"
    if blockFlowDirection == CssBlockFlowDirection.VerticalLr:
        return "tb-lr"
    return "lr-tb"


def css_block_flow_direction_to_text_flow(blockFlowDirection: CssBlockFlowDirection) -> TextFlow:
    if blockFlowDirection == CssBlockFlowDirection.HorizontalTb:
        return TextFlow.Horizontal
    if blockFlowDirection in (CssBlockFlowDirection.VerticalRl, CssBlockFlowDirection.VerticalLr):
        return TextFlow.Vertical
    return TextFlow.Horizontal


def css_block_flow_direction_to_writing_mode(blockFlowDirection: CssBlockFlowDirection) -> str:
    if blockFlowDirection == CssBlockFlowDirection.HorizontalTb:
        return "horizontal-tb"
    if blockFlowDirection == CssBlockFlowDirection.VerticalRl:
        return "vertical-rl"
    if blockFlowDirection == CssBlockFlowDirection.VerticalLr:
        return "vertical-lr"
    return "horizontal-tb"


def css_to_baseline_alignment(aligmentValue: str) -> BaselineAlignment:
    value = aligmentValue.lower()
    if value == "middle":
        return BaselineAlignment.Center
    if value == "top":
        return BaselineAlignment.Top
    if value == "bottom":
        return BaselineAlignment.Bottom
    return BaselineAlignment.Baseline


def css_to_text_orientation(value: str) -> TextOrientation:
    return (TextOrientation.VerticalFarEast
            if stringutil.equals_ignore_case(value, "tb-rl")
            else TextOrientation.Horizontal)


def css_writing_mode_to_block_flow_direction(writingMode: str) -> CssBlockFlowDirection:
    if writingMode == "horizontal-tb":
        return CssBlockFlowDirection.HorizontalTb
    if writingMode == "vertical-rl":
        return CssBlockFlowDirection.VerticalRl
    if writingMode == "vertical-lr":
        return CssBlockFlowDirection.VerticalLr
    return CssBlockFlowDirection.HorizontalTb


def get_border_line_width(propertyValue: CssPropertyValue) -> float:

    if propertyValue.equals(CssValue.thin()):
        borderWidth = 1.5  # Looks like IE uses this width.
    elif propertyValue.equals(CssValue.medium()):
        borderWidth = 3.0  # Looks like IE uses this width.
    elif propertyValue.equals(CssValue.thick()):
        borderWidth = 4.5  # Looks like IE uses this width.
    else:
        length = length_to_point(propertyValue)
        borderWidth = length if not mathutil.is_min_value(length) else 0.0

    return borderWidth


def get_direction(declarations: CssDeclarationCollection) -> CssDirection:
    result = CssDirection.Unspecified
    if declarations is not None:
        directionDeclaration = declarations["direction"]
        if directionDeclaration is not None:
            if directionDeclaration.value.equals(CssValue.ltr()):
                result = CssDirection.Ltr
            elif directionDeclaration.value.equals(CssValue.rtl()):
                result = CssDirection.Rtl
    return result


def get_effective_aw_start_value(direction: CssDirection) -> CssPropertyValue:
    result = CssValue.right() if direction == CssDirection.Rtl else CssValue.left()
    return CssPropertyValue(CssValueList(result))


def get_para_css_block_flow_direction(para: Paragraph) -> CssBlockFlowDirection:
    if para.parent_section is not None:
        return text_flow_to_css_block_flow_direction(para.parent_section.page_setup.text_flow)
    return CssBlockFlowDirection.HorizontalTb


def get_unicode_bidi(declarations: CssDeclarationCollection, isBlockLevelElement: bool) -> CssUnicodeBidi:
    result = CssUnicodeBidi.Normal
    if not isBlockLevelElement and declarations is not None:
        directionDeclaration = declarations["unicode-bidi"]
        if directionDeclaration is not None and directionDeclaration.value.equals(CssValue.embed()):
            result = CssUnicodeBidi.Embed
    return result


def has_html_block_properties(declarations: CssDeclarationCollection) -> bool:
    borderTypes = [
        BorderType.Top,
        BorderType.Right,
        BorderType.Bottom,
        BorderType.Left,
    ]
    for borderType in borderTypes:
        cssBorder = CssBorder.create_border(declarations, borderType, False)
        if (cssBorder is not None
                and cssBorder.line_style != LineStyle.None_
                and cssBorder.css_line_width > 0):
            return True

    marginProperties = ['margin-left', 'margin-right', 'margin-top', 'margin-bottom']
    for name in marginProperties:
        if declarations.get_identifier(name) == "auto":
            return True

        if (is_valid_margin_value(declarations.get_length(name))
                or is_valid_margin_value(declarations.get_percentage(name))):
            return True

    colorProperties = ['border-left-color', 'border-right-color', 'border-top-color', 'border-bottom-color']
    for name in colorProperties:
        if declarations.get_color(name) is not None:
            return True

    return False


def html_document_mode_to_css_mode(documentMode: HtmlDocumentMode) -> CssDocumentMode:
    if documentMode == HtmlDocumentMode.Standards:
        return CssDocumentMode.Standards
    if documentMode == HtmlDocumentMode.LimitedQuirks:
        return CssDocumentMode.LimitedQuirks
    if documentMode == HtmlDocumentMode.Quirks:
        return CssDocumentMode.Quirks
    return CssDocumentMode.Standards


def is_bold_font(declarations: CssDeclarationCollection, propertyName: str) -> NullableBool:
    declaration = declarations[propertyName]
    if declaration is None or declaration.value.count != 1:
        return NullableBool.NotDefined

    cssValue = declaration.value.first_value
    valueType = cssValue.value_type
    if valueType == CssValueType.Identifier:
        isBold = cssValue.equals(CssValue.bold()) or cssValue.equals(CssValue.bolder())
    elif valueType == CssValueType.Number:
        isBold = cssValue.double_value >= 600
    else:
        return NullableBool.NotDefined
    return nullableboolutil.as_nullable(isBold)


def is_italic_font(declarations: CssDeclarationCollection, propertyName: str) -> NullableBool:
    declaration = declarations[propertyName]
    if declaration is None:
        return NullableBool.NotDefined

    isItalic = declaration.value.equals(CssValue.italic()) or declaration.value.equals(CssValue.oblique())
    return nullableboolutil.as_nullable(isItalic)


def is_valid_margin_value(marginValue: float) -> bool:
    return not mathutil.is_min_value(marginValue) and not mathutil.is_zero(marginValue)


@overload
def length_to_point(lengthValue: CssValue, /) -> float: ...
@overload
def length_to_point(lengthValue: CssPropertyValue, /) -> float: ...
def length_to_point(lengthValue: CssValue | CssPropertyValue, /) -> float:
    if isinstance(lengthValue, CssPropertyValue):
        if lengthValue.count == 1:
            return length_to_point(lengthValue.first_value)
        return -sys.float_info.max

    length = absolute_length_to_point(lengthValue)
    if mathutil.is_min_value(length):
        length = relative_length_to_point(lengthValue, None, DefaultFontSize)
    return length


def page_setup_to_css_page_at_rule(ps: PageSetup, cssStyle: CssStyle) -> None:
    cssStyle.set_page_size(ps.page_width, ps.page_height, CssUnit.Pt)
    cssStyle.set_margin(ps.top_margin, ps.right_margin, ps.bottom_margin, ps.left_margin)


def relative_length_to_point(lengthValue: CssValue, rootElementDeclarations: CssDeclarationCollection, elementFontSize: float) -> float:

    length = -sys.float_info.max

    if lengthValue.value_type == CssValueType.Length:
        cssLength = lengthValue
        unit = cssLength.unit
        if unit == CssUnit.Em:
            length = elementFontSize * cssLength.double_value
        elif unit == CssUnit.Ex:
            # 1ex is equivalent to the height of the letter x in the current font. In the cases where it is impossible or
            # impractical to determine the x-height, a value of 0.5em must be assumed.
            length = elementFontSize * cssLength.double_value * 0.5
        elif unit == CssUnit.Rem:
            rootFontSize = compute_font_size(rootElementDeclarations)
            length = rootFontSize * cssLength.double_value

    return length


def section_break_props_to_css(secStart: SectionStart, cssStyle: CssStyle) -> None:
    if secStart == SectionStart.Continuous:
        cssStyle.set_identifier("page-break-before", "auto")
    elif secStart == SectionStart.NewColumn:
        cssStyle.set_identifier("mso-column-break-before", "always")
    elif secStart == SectionStart.EvenPage:
        cssStyle.set_identifier("page-break-before", "left")
    elif secStart == SectionStart.OddPage:
        cssStyle.set_identifier("page-break-before", "right")
    else:
        # SectionStart.NewPage is the default
        cssStyle.set_identifier("page-break-before", "always")

    cssStyle.set_identifier("mso-break-type", "section-break")
    cssStyle.set_identifier("clear", "both")


def split_class_attribute_value(classAttribValue: str) -> list[str]:
    matches = list(__classes_regex.finditer(classAttribValue))
    result: list[str] = [matches[i].group(0) for i in range(len(matches))]
    return result


def text_flow_to_css_block_flow_direction(textFlow: TextFlow) -> CssBlockFlowDirection:
    if textFlow in (TextFlow.Horizontal, TextFlow.LrBt, TextFlow.RlTb, TextFlow.HorizontalRotatedFarEast):
        return CssBlockFlowDirection.HorizontalTb
    if textFlow in (TextFlow.Vertical, TextFlow.VNonV):
        return CssBlockFlowDirection.VerticalRl
    return CssBlockFlowDirection.HorizontalTb


def text_orientation_to_css(orientation: TextOrientation) -> str:
    if orientation in (TextOrientation.Downward, TextOrientation.Upward, TextOrientation.VerticalFarEast):
        return "tb-rl"
    return "lr-tb"
from __future__ import annotations

from typing import overload

from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.borders.bordertype import BorderType
from aspose.words_foss.rw.html.reader.htmlblockreader_partial_part_1 import HtmlBlockReader_partial_part_1
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import doublepal
    from aspose.foundation.base import mathutil
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssbackgroundcolor import CssBackgroundColor
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.formatting.htmlblock import HtmlBlock
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.text.parapr import ParaPr
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    doublepal = _lazy_import(globals(), 'doublepal', 'aspose.foundation.base', 'doublepal')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    CssBorder = _lazy_import(globals(), 'CssBorder', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder', 'CssBorder')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')


class HtmlBlockReader(HtmlBlockReader_partial_part_1):
    __msw_border_widths: list[int] = [2, 4, 6, 8, 12, 18, 24, 36, 48]
    __border_types: list[BorderType] = [
        BorderType.Top,
        BorderType.Right,
        BorderType.Bottom,
        BorderType.Left,
    ]

    def __init__(self, disabled: bool, applyFormattingAsMsWord: bool) -> None:
        self.__insert_html_target_paragraph: Paragraph = None
        self.__builder: DocumentBuilder = None
        self.__empty_initial_html_block: HtmlBlock = None
        self.__disabled: bool = disabled
        self.__apply_formatting_as_ms_word: bool = applyFormattingAsMsWord
        self.__opened_html_blocks_stack: list[HtmlBlock] = []
        self.__opened_html_block_background_colors: list[CssBackgroundColor] = []
        self.__generated_ids: IntToObjDictionary[object] = IntToObjDictionary()
        self.__empty_in_html_paragraphs: HashSetGeneric[Paragraph] = HashSetGeneric()

    @staticmethod
    def apply_css_border_style(elementDeclarations: CssDeclarationCollection, paraPr: ParaPr, cssBorder: CssBorder, borderType: BorderType) -> None:
        if borderType == BorderType.Left:
            border = paraPr.border_left
            padding_attribute = "padding-left"
        elif borderType == BorderType.Right:
            border = paraPr.border_right
            padding_attribute = "padding-right"
        elif borderType == BorderType.Top:
            border = paraPr.border_top
            padding_attribute = "padding-top"
        elif borderType == BorderType.Bottom:
            border = paraPr.border_bottom
            padding_attribute = "padding-bottom"
        else:
            # Unsupported border type. Nothing to do.
            return

        if Border.Empty.equals(border):
            border = Border()
            HtmlBlockReader.set_border(paraPr, border, borderType)

        border.line_style_internal = cssBorder.line_style
        border.color_internal = cssBorder.color_internal
        border.set_line_width_safe(HtmlBlockReader.convert_to_msw_border_width(cssBorder.line_width))

        # If the border has a line style then padding value should be set to distance of the border from text.
        if border.line_style != LineStyle.None_:
            padding_declaration = elementDeclarations[padding_attribute]
            if padding_declaration is None:
                return

            padding_value = padding_declaration.value
            if padding_value.first_value.value_type == CssValueType.Length:
                length_value = padding_value.first_value
                distance_from_text = doublepal.round_to_int_up(length_value.get_length(CssUnit.Pt))

                # WORDSNET-25528 Do not throw exception, if distance from text exceeds maximum value.
                border.set_distance_from_text_safe(distance_from_text)

    @staticmethod
    def convert_to_msw_border_width(borderWidth: float) -> float:
        widths = HtmlBlockReader.__msw_border_widths
        border_width_in_eighth_points = convertutilcore.point_to_eights_point(borderWidth)

        if border_width_in_eighth_points <= widths[0]:
            return convertutilcore.eights_point_to_point(widths[0])
        for i in range(len(widths) - 1):
            midpoint = (widths[i] + widths[i + 1]) // 2
            # Return the greater value if the original width is right in the middle between two values.
            if border_width_in_eighth_points < midpoint:
                return convertutilcore.eights_point_to_point(widths[i])
        return convertutilcore.eights_point_to_point(widths[len(widths) - 1])

    @overload
    @staticmethod
    def set_border(elementDeclarations: CssDeclarationCollection, paraPr: ParaPr, /) -> None: ...
    @overload
    @staticmethod
    def set_border(elementDeclarations: CssDeclarationCollection, paraPr: ParaPr, borderType: BorderType, /) -> None: ...
    @overload
    @staticmethod
    def set_border(paraPr: ParaPr, border: Border, borderType: BorderType, /) -> None: ...
    @staticmethod
    def set_border(elementDeclarations: CssDeclarationCollection | ParaPr, paraPr: ParaPr | Border, borderType: BorderType = ..., /) -> None:
        if isinstance(elementDeclarations, ParaPr):
            # SetBorder(paraPr, border, borderType)
            para_pr = elementDeclarations
            border = paraPr
            if borderType == BorderType.Left:
                para_pr.set_attr(paraattr.BorderLeft, border)
            elif borderType == BorderType.Right:
                para_pr.set_attr(paraattr.BorderRight, border)
            elif borderType == BorderType.Top:
                para_pr.set_attr(paraattr.BorderTop, border)
            elif borderType == BorderType.Bottom:
                para_pr.set_attr(paraattr.BorderBottom, border)
            # Unsupported border type. Nothing to do.
            return

        element_declarations = elementDeclarations
        para_pr = paraPr
        if borderType is ...:
            # SetBorder(elementDeclarations, paraPr)
            for border_type in HtmlBlockReader.__border_types:
                HtmlBlockReader.set_border(element_declarations, para_pr, border_type)
            return

        css_border = CssBorder.create_html_block_border(element_declarations, borderType)
        if css_border.line_style != LineStyle.None_ and css_border.color_internal != DrColor.Transparent:
            HtmlBlockReader.apply_css_border_style(element_declarations, para_pr, css_border, borderType)
            return

        # Set border color if border declaration is not defined but border color is present.
        if borderType == BorderType.Left:
            border_color_property = "border-left-color"
        elif borderType == BorderType.Right:
            border_color_property = "border-right-color"
        elif borderType == BorderType.Top:
            border_color_property = "border-top-color"
        elif borderType == BorderType.Bottom:
            border_color_property = "border-bottom-color"
        else:
            return

        border_color = element_declarations.get_color(border_color_property)
        if border_color is not None:
            border = Border()
            border.color_internal = border_color
            HtmlBlockReader.set_border(para_pr, border, borderType)

    @overload
    @staticmethod
    def set_margin(elementDeclarations: CssDeclarationCollection, paraPr: ParaPr, /) -> None: ...
    @overload
    @staticmethod
    def set_margin(elementDeclarations: CssDeclarationCollection, propertyName: str, paraAttr: int, paraPr: ParaPr, /) -> None: ...
    @staticmethod
    def set_margin(elementDeclarations: CssDeclarationCollection, paraPr: ParaPr | str, paraAttr: int = ..., paraPr_4: ParaPr = ..., /) -> None:
        if not isinstance(paraPr, str):
            # SetMargin(elementDeclarations, paraPr)
            para_pr = paraPr
            HtmlBlockReader.set_margin(elementDeclarations, "margin-left", paraattr.HtmlMarginLeft, para_pr)
            HtmlBlockReader.set_margin(elementDeclarations, "margin-right", paraattr.HtmlMarginRight, para_pr)
            HtmlBlockReader.set_margin(elementDeclarations, "margin-top", paraattr.HtmlMarginTop, para_pr)
            HtmlBlockReader.set_margin(elementDeclarations, "margin-bottom", paraattr.HtmlMarginBottom, para_pr)
            return

        # SetMargin(elementDeclarations, propertyName, paraAttr, paraPr)
        property_name = paraPr
        para_attr = paraAttr
        para_pr = paraPr_4

        if elementDeclarations.get_identifier(property_name) == "auto":
            # The 'auto' margin value should be converted to zero.
            margin_value_in_twips = 0
        else:
            margin_value_in_points = elementDeclarations.get_length(property_name)
            if mathutil.is_min_value(margin_value_in_points):
                # MS Word uses the percentage value as the absolute margin value in twips.
                # The maximum allowed value is 500%.
                margin_value_in_twips = min(500, elementDeclarations.get_percentage(property_name))
            else:
                # According to ECMA-376-1:2016 17.15.2.26 marLeft (Left Margin for HTML div).
                margin_value_in_twips = convertutilcore.point_to_twip(margin_value_in_points)

        if not mathutil.is_min_value(margin_value_in_twips):
            # Top and Bottom margins should be positive or zero.
            accept_negative_values = (property_name != "margin-top") and (property_name != "margin-bottom")

            if mathutil.is_greater_or_equal(margin_value_in_twips, 0) or accept_negative_values:
                # MS Word limits the max value for the margins:
                # 21600 twips for the left and the right.
                # 18928 twips for the up and the down.
                margin_limit = 21600 if (property_name == "margin-left" or property_name == "margin-right") else 18928
                para_pr.set_attr(para_attr, min(margin_limit, mathutil.double_to_int(margin_value_in_twips)))
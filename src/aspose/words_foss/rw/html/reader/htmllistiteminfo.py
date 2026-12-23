from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.boxmodel import csslength
    from aspose.words_foss.rw.html.css.boxmodel.csslength import CssLength
else:
    csslength = _lazy_import(globals(), 'csslength', 'aspose.words_foss.rw.html.css.boxmodel', 'csslength')

if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.text.paragraph import Paragraph


class HtmlListItemInfo:
    def __init__(self, paragraph: "Paragraph", wholeListLeftIndent: CssLength, leftIndent: CssLength, padding: CssLength, markerToTextDistance: CssLength, isMarkerPositionInside: bool, isListItemNoneListStyle: bool) -> None:

        self.__paragraph = paragraph
        self.__whole_list_left_indent = wholeListLeftIndent
        self.__left_indent = leftIndent
        self.__padding = padding
        self.__marker_to_text_distance = markerToTextDistance

        self.__is_marker_position_inside = isMarkerPositionInside
        self.__is_list_item_none_list_style = isListItemNoneListStyle

    def get_first_line_indent(self, leftIndent: CssLength, textIndent: CssLength) -> CssLength:
        if self.is_marker_position_inside:
            return textIndent
        return self.get_first_line_indent_for_outside_position(leftIndent)

    def get_first_line_indent_for_outside_position(self, leftIndent: CssLength) -> CssLength:
        return csslength.CssLength.op_unary_negation(
            csslength.CssLength.op_addition(
                csslength.CssLength.op_addition(self.marker_to_text_distance, self.padding),
                csslength.CssLength.op_subtraction(leftIndent, self.left_indent)))

    def get_left_indent(self, leftIndent: CssLength, textIndent: CssLength) -> CssLength:
        return csslength.CssLength.op_addition(leftIndent, self.whole_list_left_indent)

    def get_tab_stop(self, leftIndent: CssLength, textIndent: CssLength, listLevel: "ListLevel") -> CssLength:
        raise NotImplementedError

    @property
    def is_list_item_none_list_style(self) -> bool:
        return self.__is_list_item_none_list_style

    @property
    def is_marker_position_inside(self) -> bool:
        return self.__is_marker_position_inside

    @property
    def left_indent(self) -> CssLength:
        return self.__left_indent

    @property
    def marker_to_text_distance(self) -> CssLength:
        return self.__marker_to_text_distance

    @property
    def padding(self) -> CssLength:
        return self.__padding

    @property
    def paragraph(self) -> "Paragraph":
        return self.__paragraph

    @property
    def whole_list_left_indent(self) -> CssLength:
        return self.__whole_list_left_indent
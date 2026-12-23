from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.html.reader.htmllistiteminfo import HtmlListItemInfo
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.boxmodel.csslength import CssLength
else:
    CssLength = _lazy_import(globals(), 'CssLength', 'aspose.words_foss.rw.html.css.boxmodel.csslength', 'CssLength')

if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.text.paragraph import Paragraph


class HtmlPseudoElementListItemInfo(HtmlListItemInfo):

    def __init__(self, paragraph: 'Paragraph', wholeListLeftIndent: CssLength, leftIndent: CssLength, bulletPaddingFromPseudoElement: CssLength, markerToTextDistance: CssLength, isMarkerPositionInside: bool, isListItemNoneListStyle: bool) -> None:
        # Empty constructor.
        super().__init__(
            paragraph,
            wholeListLeftIndent,
            leftIndent,
            bulletPaddingFromPseudoElement,
            markerToTextDistance,
            isMarkerPositionInside,
            isListItemNoneListStyle)

    def get_left_indent(self, leftIndent: CssLength, textIndent: CssLength) -> CssLength:
        text_left_indent = super().get_left_indent(leftIndent, textIndent)
        if self.is_marker_position_inside:
            return text_left_indent

        return CssLength.op_addition(
            CssLength.op_addition(
                CssLength.op_addition(text_left_indent, self.padding),
                self.marker_to_text_distance),
            textIndent)

    def get_tab_stop(self, leftIndent: CssLength, textIndent: CssLength, listLevel: 'ListLevel') -> CssLength:
        if not self.is_marker_position_inside:
            return None

        text_left_indent = super().get_left_indent(leftIndent, textIndent)
        return CssLength.op_addition(
            CssLength.op_addition(
                CssLength.op_addition(text_left_indent, self.padding),
                self.marker_to_text_distance),
            textIndent)
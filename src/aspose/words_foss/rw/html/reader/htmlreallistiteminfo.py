from __future__ import annotations
from aspose.words_foss.rw.html.reader.htmllistiteminfo import HtmlListItemInfo
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css.boxmodel.csslength import CssLength
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listtrailingcharacter import ListTrailingCharacter
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CssLength = _lazy_import(globals(), 'CssLength', 'aspose.words_foss.rw.html.css.boxmodel.csslength', 'CssLength')
    ListTrailingCharacter = _lazy_import(globals(), 'ListTrailingCharacter', 'aspose.words_foss.model.lists.listtrailingcharacter', 'ListTrailingCharacter')


class HtmlRealListItemInfo(HtmlListItemInfo):
    def __init__(self, paragraph: Paragraph, wholeListLeftIndent: CssLength, leftIndent: CssLength, padding: CssLength, markerToTextDistance: CssLength, isMarkerPositionInside: bool, isListItemNoneListStyle: bool) -> None:
        super().__init__(paragraph, wholeListLeftIndent, leftIndent, padding, markerToTextDistance, isMarkerPositionInside, isListItemNoneListStyle)

    def get_tab_stop(self, leftIndent: CssLength, textIndent: CssLength, listLevel: ListLevel) -> CssLength:
        if self.is_marker_position_inside and (listLevel is not None):
            if listLevel.trailing_character == ListTrailingCharacter.Tab:
                return CssLength.op_addition(
                    CssLength.op_addition(
                        CssLength.op_addition(self.whole_list_left_indent, leftIndent),
                        self.marker_to_text_distance),
                    textIndent)
        elif not mathutil.is_zero(textIndent.value):
            return CssLength.op_addition(
                CssLength.op_addition(self.whole_list_left_indent, leftIndent),
                textIndent)
        return None
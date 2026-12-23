from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.boxmodel.cssboxmargin import CssBoxMargin
from aspose.words_foss.rw.html.css.boxmodel.cssboxmargincollapsing import CssBoxMarginCollapsing
from aspose.words_foss.rw.html.css.boxmodel.csslength import CssLength
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.boxmodel.cssboxmarginside import CssBoxMarginSide
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
else:
    CssBoxMarginSide = _lazy_import(globals(), 'CssBoxMarginSide', 'aspose.words_foss.rw.html.css.boxmodel.cssboxmarginside', 'CssBoxMarginSide')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')


class CssBox:
    __zero_margin: CssBoxMargin = CssBoxMargin.create(
        CssLength.ZeroDefault,
        CssBoxMarginCollapsing.Collapse,
        True)

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, left: CssBoxMargin, right: CssBoxMargin, top: CssBoxMargin, bottom: CssBoxMargin, startsWithImplicitBox: bool, endsWithImplicitBox: bool, bottomMarginIsCollapsible: bool, isInsideTableCell: bool, canContainImplicitTextBoxes: bool, /) -> None: ...
    def __init__(self, left: CssBoxMargin = ..., right: CssBoxMargin = ..., top: CssBoxMargin = ..., bottom: CssBoxMargin = ..., startsWithImplicitBox: bool = ..., endsWithImplicitBox: bool = ..., bottomMarginIsCollapsible: bool = ..., isInsideTableCell: bool = ..., canContainImplicitTextBoxes: bool = ..., /) -> None:
        if left is ...:
            # Empty constructor: this(gZeroMargin x4, false, false, true, false, true).
            left = right = top = bottom = CssBox.__zero_margin
            startsWithImplicitBox = False
            endsWithImplicitBox = False
            bottomMarginIsCollapsible = True
            isInsideTableCell = False
            canContainImplicitTextBoxes = True
        self.DisplayType = CssDisplayType(0)
        self.Name = None
        self.__is_empty_block = False
        self.__left_margin = left
        self.__right_margin = right
        self.__top_margin = top
        self.__bottom_margin = bottom
        self.__child_top_margin_collapsing = CssBoxMarginCollapsing.Collapse
        self.__child_bottom_margin_collapsing = CssBoxMarginCollapsing.Collapse
        self.__starts_with_implicit_box = startsWithImplicitBox
        self.__ends_with_implicit_box = endsWithImplicitBox
        self.__bottom_margin_is_collapsible = bottomMarginIsCollapsible
        self.__is_inside_table_cell = isInsideTableCell
        self.__can_contain_implicit_text_boxes = canContainImplicitTextBoxes

    @property
    def bottom_margin_is_collapsible(self) -> bool:
        return self.__bottom_margin_is_collapsible

    @property
    def can_contain_implicit_text_boxes(self) -> bool:
        return self.__can_contain_implicit_text_boxes

    @property
    def child_bottom_margin_collapsing(self) -> CssBoxMarginCollapsing:
        return self.__child_bottom_margin_collapsing

    @child_bottom_margin_collapsing.setter
    def child_bottom_margin_collapsing(self, value: CssBoxMarginCollapsing) -> None:
        self.__child_bottom_margin_collapsing = value

    @property
    def child_top_margin_collapsing(self) -> CssBoxMarginCollapsing:
        return self.__child_top_margin_collapsing

    @child_top_margin_collapsing.setter
    def child_top_margin_collapsing(self, value: CssBoxMarginCollapsing) -> None:
        self.__child_top_margin_collapsing = value

    @property
    def ends_with_implicit_box(self) -> bool:
        return self.__ends_with_implicit_box

    def get_margin(self, side: CssBoxMarginSide) -> CssBoxMargin:
        if side == CssBoxMarginSide.Left:
            return self.__left_margin
        if side == CssBoxMarginSide.Right:
            return self.__right_margin
        if side == CssBoxMarginSide.Top:
            return self.__top_margin
        if side == CssBoxMarginSide.Bottom:
            return self.__bottom_margin
        return CssBox.__zero_margin

    @property
    def is_empty_block(self) -> bool:
        return self.__is_empty_block

    @is_empty_block.setter
    def is_empty_block(self, value: bool) -> None:
        self.__is_empty_block = value

    @property
    def is_inside_table_cell(self) -> bool:
        return self.__is_inside_table_cell

    @property
    def starts_with_implicit_box(self) -> bool:
        return self.__starts_with_implicit_box
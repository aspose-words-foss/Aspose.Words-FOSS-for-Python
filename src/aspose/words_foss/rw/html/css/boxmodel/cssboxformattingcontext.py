from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.boxmodel.cssbox import CssBox
    from aspose.words_foss.rw.html.css.boxmodel.cssboxmarginmanualcollapsing import CssBoxMarginManualCollapsing
    from aspose.words_foss.rw.html.css.boxmodel.csslength import CssLength
else:
    CssBoxMarginManualCollapsing = _lazy_import(globals(), 'CssBoxMarginManualCollapsing', 'aspose.words_foss.rw.html.css.boxmodel.cssboxmarginmanualcollapsing', 'CssBoxMarginManualCollapsing')


class CssBoxFormattingContext:
    def __init__(self, rootBox: CssBox, isFullWidthBox: bool) -> None:
        self.__root_box: CssBox = rootBox
        self.__is_full_width_box: bool = isFullWidthBox
        self.__current_box_top_margin_manual_collapsing: CssBoxMarginManualCollapsing = CssBoxMarginManualCollapsing(0)
        self.__previous_box_bottom_margin: float = 0.0
        self.__current_box_bottom_margin: float = 0.0
        self.__empty_block_margin_before: CssLength = None

    @property
    def current_box_bottom_margin(self) -> float:
        return self.__current_box_bottom_margin

    @current_box_bottom_margin.setter
    def current_box_bottom_margin(self, value: float) -> None:
        self.__current_box_bottom_margin = value

    @property
    def current_box_top_margin_manual_collapsing(self) -> CssBoxMarginManualCollapsing:
        return self.__current_box_top_margin_manual_collapsing

    @current_box_top_margin_manual_collapsing.setter
    def current_box_top_margin_manual_collapsing(self, value: CssBoxMarginManualCollapsing) -> None:
        self.__current_box_top_margin_manual_collapsing = value

    @property
    def empty_block_margin_before(self) -> CssLength:
        return self.__empty_block_margin_before

    @empty_block_margin_before.setter
    def empty_block_margin_before(self, value: CssLength) -> None:
        self.__empty_block_margin_before = value

    @property
    def is_full_width_box(self) -> bool:
        return self.__is_full_width_box

    @property
    def previous_box_bottom_margin(self) -> float:
        return self.__previous_box_bottom_margin

    @previous_box_bottom_margin.setter
    def previous_box_bottom_margin(self, value: float) -> None:
        self.__previous_box_bottom_margin = value

    @property
    def root_box(self) -> CssBox:
        return self.__root_box
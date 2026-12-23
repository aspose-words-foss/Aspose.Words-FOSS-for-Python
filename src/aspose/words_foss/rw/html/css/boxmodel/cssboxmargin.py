from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.boxmodel.csslength import CssLength
    from aspose.words_foss.rw.html.css.boxmodel.cssboxmargincollapsing import CssBoxMarginCollapsing
else:
    CssLength = _lazy_import(globals(), 'CssLength', 'aspose.words_foss.rw.html.css.boxmodel.csslength', 'CssLength')
    CssBoxMarginCollapsing = _lazy_import(globals(), 'CssBoxMarginCollapsing', 'aspose.words_foss.rw.html.css.boxmodel.cssboxmargincollapsing', 'CssBoxMarginCollapsing')


class CssBoxMargin:
    __zero_add: CssBoxMargin
    __zero_collapse: CssBoxMargin
    __zero_separate: CssBoxMargin

    def __init__(
        self,
        length: CssLength,
        collapsingWithParentMargin: CssBoxMarginCollapsing,
        zeroDefaultCollapsedMargins: bool,
    ) -> None:
        self.__length = length
        self.__collapsing_with_parent_margin = collapsingWithParentMargin
        self.__zero_default_collapsed_margins = zeroDefaultCollapsedMargins

    @property
    def collapsing_with_parent_margin(self) -> CssBoxMarginCollapsing:
        return self.__collapsing_with_parent_margin

    @staticmethod
    def create(
        length: CssLength,
        collapsingWithParentMargin: CssBoxMarginCollapsing,
        zeroDefaultCollapsedMargins: bool,
    ) -> CssBoxMargin:
        if (length == CssLength.ZeroDefault) and not zeroDefaultCollapsedMargins:
            # Memory optimization: use instanced objects to reduce memory allocations.
            if collapsingWithParentMargin == CssBoxMarginCollapsing.Add:
                return CssBoxMargin.__zero_add
            if collapsingWithParentMargin == CssBoxMarginCollapsing.Collapse:
                return CssBoxMargin.__zero_collapse
            if collapsingWithParentMargin == CssBoxMarginCollapsing.Separate:
                return CssBoxMargin.__zero_separate
            return CssBoxMargin.__zero_separate

        return CssBoxMargin(length, collapsingWithParentMargin, zeroDefaultCollapsedMargins)

    @property
    def length(self) -> CssLength:
        return self.__length

    @property
    def zero_default_collapsed_margins(self) -> bool:
        return self.__zero_default_collapsed_margins

    @classmethod
    def _static_init(cls) -> None:
        cls.__zero_add = CssBoxMargin(CssLength.ZeroDefault, CssBoxMarginCollapsing.Add, False)
        cls.__zero_collapse = CssBoxMargin(CssLength.ZeroDefault, CssBoxMarginCollapsing.Collapse, False)
        cls.__zero_separate = CssBoxMargin(CssLength.ZeroDefault, CssBoxMarginCollapsing.Separate, False)


CssBoxMargin._static_init()
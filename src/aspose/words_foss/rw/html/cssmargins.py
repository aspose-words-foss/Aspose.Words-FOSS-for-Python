from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.cssdimensions import CssDimensions
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.cssblockflowdirection import CssBlockFlowDirection
    from aspose.words_foss.rw.html.css.cssstyle import CssStyle
else:
    CssStyle = _lazy_import(globals(), 'CssStyle', 'aspose.words_foss.rw.html.css.cssstyle', 'CssStyle')


class CssMargins(CssDimensions):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, top: float, right: float, bottom: float, left: float, /) -> None: ...
    @overload
    def __init__(self, style: CssStyle, /) -> None: ...
    @overload
    def __init__(self, other: CssMargins, /) -> None: ...
    def __init__(self, top: float | CssStyle | CssMargins = ..., right: float = ..., bottom: float = ..., left: float = ..., /) -> None:
        if top is ...:
            # CssMargins() : base("margin-")
            super().__init__("margin-")
        elif isinstance(top, CssMargins):
            # private CssMargins(CssMargins other) : base(other)
            super().__init__(top)
        elif top is None or isinstance(top, CssStyle):
            # internal CssMargins(CssStyle style) : this()
            super().__init__("margin-")
            self.from_style(top)
        else:
            # internal CssMargins(double top, double right, double bottom, double left) : this()
            super().__init__("margin-")
            self.top = top
            self.right = right
            self.bottom = bottom
            self.left = left

    def clone(self) -> object:
        return CssMargins(self)

    def to_logical_margins(self, blockFlowDirection: CssBlockFlowDirection, rtl: bool) -> CssMargins:
        return self.to_logical(blockFlowDirection, rtl)

    def to_phisical_margins(self, blockFlowDirection: CssBlockFlowDirection, rtl: bool) -> CssMargins:
        return self.to_phisical(blockFlowDirection, rtl)
from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.cssblockflowdirection import CssBlockFlowDirection
    from aspose.words_foss.rw.html.css.cssstyle import CssStyle
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CssBlockFlowDirection = _lazy_import(globals(), 'CssBlockFlowDirection', 'aspose.words_foss.rw.html.cssblockflowdirection', 'CssBlockFlowDirection')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')


class CssDimensions:
    @overload
    def __init__(self, edgeCssPropertyPrefix: str, /) -> None: ...
    @overload
    def __init__(self, other: CssDimensions, /) -> None: ...
    def __init__(self, edgeCssPropertyPrefix: str | CssDimensions, /) -> None:
        self.__edge_css_property_prefix: str = ""
        self.__top: float = 0.0
        self.__use_top: bool = False
        self.__right: float = 0.0
        self.__use_right: bool = False
        self.__bottom: float = 0.0
        self.__use_bottom: bool = False
        self.__left: float = 0.0
        self.__use_left: bool = False
        if isinstance(edgeCssPropertyPrefix, CssDimensions):
            other = edgeCssPropertyPrefix
            self.__edge_css_property_prefix = other.__edge_css_property_prefix
            self.__top = other.top
            self.__use_top = other.use_top
            self.__right = other.right
            self.__use_right = other.use_right
            self.__bottom = other.bottom
            self.__use_bottom = other.use_bottom
            self.__left = other.left
            self.__use_left = other.use_left
        else:
            self.__edge_css_property_prefix = edgeCssPropertyPrefix

    @property
    def bottom(self) -> float:
        return self.__bottom

    @bottom.setter
    def bottom(self, value: float) -> None:
        self.__bottom = value
        self.__use_bottom = True

    def clone(self) -> object:
        raise NotImplementedError

    def from_style(self, style: CssStyle) -> None:
        declarations = style.get_declarations()
        top_value = declarations.get_length(self.__edge_css_property_prefix + "top")
        if not mathutil.is_min_value(top_value):
            self.top = top_value
        right_value = declarations.get_length(self.__edge_css_property_prefix + "right")
        if not mathutil.is_min_value(right_value):
            self.right = right_value
        bottom_value = declarations.get_length(self.__edge_css_property_prefix + "bottom")
        if not mathutil.is_min_value(bottom_value):
            self.bottom = bottom_value
        left_value = declarations.get_length(self.__edge_css_property_prefix + "left")
        if not mathutil.is_min_value(left_value):
            self.left = left_value

    @property
    def left(self) -> float:
        return self.__left

    @left.setter
    def left(self, value: float) -> None:
        self.__left = value
        self.__use_left = True

    @property
    def right(self) -> float:
        return self.__right

    @right.setter
    def right(self, value: float) -> None:
        self.__right = value
        self.__use_right = True

    def to_logical(self, blockFlowDirection: CssBlockFlowDirection, rtl: bool) -> CssDimensions:
        logical_box = self.clone()
        if blockFlowDirection == CssBlockFlowDirection.HorizontalTb:
            if rtl:
                logical_box.right = self.__left
                logical_box.use_right = self.__use_left
                logical_box.left = self.__right
                logical_box.use_left = self.__use_right
        elif blockFlowDirection in (CssBlockFlowDirection.VerticalRl, CssBlockFlowDirection.VerticalLr):
            logical_box.top = self.__right
            logical_box.use_top = self.__use_right
            logical_box.right = self.__top if rtl else self.__bottom
            logical_box.use_right = self.__use_top if rtl else self.__use_bottom
            logical_box.bottom = self.__left
            logical_box.use_bottom = self.__use_left
            logical_box.left = self.__bottom if rtl else self.__top
            logical_box.use_left = self.__use_bottom if rtl else self.__use_top
        else:
            pass
        return logical_box

    def to_phisical(self, blockFlowDirection: CssBlockFlowDirection, rtl: bool) -> CssDimensions:
        physical_box = self.clone()
        if blockFlowDirection == CssBlockFlowDirection.HorizontalTb:
            if rtl:
                physical_box.right = self.__left
                physical_box.use_right = self.__use_left
                physical_box.left = self.__right
                physical_box.use_left = self.__use_right
        elif blockFlowDirection in (CssBlockFlowDirection.VerticalRl, CssBlockFlowDirection.VerticalLr):
            physical_box.top = self.__right if rtl else self.__left
            physical_box.use_top = self.__use_right if rtl else self.__use_left
            physical_box.right = self.__top
            physical_box.use_right = self.__use_top
            physical_box.bottom = self.__left if rtl else self.__right
            physical_box.use_bottom = self.__use_left if rtl else self.__use_right
            physical_box.left = self.__bottom
            physical_box.use_left = self.__use_bottom
        else:
            pass
        return physical_box

    def to_style(self, style: CssStyle) -> None:
        if self.__use_top:
            style.set_length(self.__edge_css_property_prefix + "top", self.__top, CssUnit.Pt)
        if self.__use_right:
            style.set_length(self.__edge_css_property_prefix + "right", self.__right, CssUnit.Pt)
        if self.__use_bottom:
            style.set_length(self.__edge_css_property_prefix + "bottom", self.__bottom, CssUnit.Pt)
        if self.__use_left:
            style.set_length(self.__edge_css_property_prefix + "left", self.__left, CssUnit.Pt)

    @property
    def top(self) -> float:
        return self.__top

    @top.setter
    def top(self, value: float) -> None:
        self.__top = value
        self.__use_top = True

    @property
    def use_all(self) -> bool:
        return self.__use_top and self.__use_right and self.__use_bottom and self.__use_left

    @property
    def use_bottom(self) -> bool:
        return self.__use_bottom

    @use_bottom.setter
    def use_bottom(self, value: bool) -> None:
        self.__use_bottom = value

    @property
    def use_left(self) -> bool:
        return self.__use_left

    @use_left.setter
    def use_left(self, value: bool) -> None:
        self.__use_left = value

    @property
    def use_right(self) -> bool:
        return self.__use_right

    @use_right.setter
    def use_right(self, value: bool) -> None:
        self.__use_right = value

    @property
    def use_top(self) -> bool:
        return self.__use_top

    @use_top.setter
    def use_top(self, value: bool) -> None:
        self.__use_top = value
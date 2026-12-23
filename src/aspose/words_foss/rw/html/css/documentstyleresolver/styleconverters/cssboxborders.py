from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.borders.bordercollection import BorderCollection
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from dotnet.exceptions import InvalidOperationException
else:
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    CssBorder = _lazy_import(globals(), 'CssBorder', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder', 'CssBorder')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class CssBoxBorders:
    def __init__(self, top: CssBorder, right: CssBorder, bottom: CssBorder, left: CssBorder) -> None:
        self.__top: CssBorder = top
        self.__right: CssBorder = right
        self.__bottom: CssBorder = bottom
        self.__left: CssBorder = left

    @property
    def bottom(self) -> CssBorder:
        return self.__bottom

    @staticmethod
    def create_borders(declarations: CssDeclarationCollection, invertInsetOutsetLineStyle: bool) -> CssBoxBorders:
        top = CssBorder.create_border(declarations, BorderType.Top, invertInsetOutsetLineStyle)
        right = CssBorder.create_border(declarations, BorderType.Right, invertInsetOutsetLineStyle)
        bottom = CssBorder.create_border(declarations, BorderType.Bottom, invertInsetOutsetLineStyle)
        left = CssBorder.create_border(declarations, BorderType.Left, invertInsetOutsetLineStyle)
        return CssBoxBorders(top, right, bottom, left)

    @staticmethod
    def create_empty() -> CssBoxBorders:
        empty = CssBorder.empty()
        return CssBoxBorders(empty, empty, empty, empty)

    @property
    def left(self) -> CssBorder:
        return self.__left

    @property
    def right(self) -> CssBorder:
        return self.__right

    def to_model_borders(self, modelBorders: BorderCollection) -> None:
        self.__top.to_model_border(modelBorders.top)
        self.__right.to_model_border(modelBorders.right)
        self.__bottom.to_model_border(modelBorders.bottom)
        self.__left.to_model_border(modelBorders.left)

    @property
    def top(self) -> CssBorder:
        return self.__top

    def __getitem__(self, borderType: BorderType) -> CssBorder:
        if borderType == BorderType.Top:
            return self.__top
        if borderType == BorderType.Right:
            return self.__right
        if borderType == BorderType.Bottom:
            return self.__bottom
        if borderType == BorderType.Left:
            return self.__left
        raise InvalidOperationException("Unknown border type.")
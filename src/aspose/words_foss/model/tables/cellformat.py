from __future__ import annotations

from aspose.words_foss.model.formatting.iborderattrsource import IBorderAttrSource
from aspose.words_foss.model.formatting.ishadingattrsource import IShadingAttrSource
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.tables import cellpr
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.borders.bordercollection import BorderCollection
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tables.cellverticalalignment import CellVerticalAlignment
    from dotnet.collections import SortedList
    from aspose.words_foss.model.formatting.icellattrsource import ICellAttrSource
    from aspose.words_foss.model.text.textorientation import TextOrientation
else:
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    cellpr = _lazy_import(globals(), 'cellpr', 'aspose.words_foss.model.tables', 'cellpr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    BorderCollection = _lazy_import(globals(), 'BorderCollection', 'aspose.words_foss.model.borders.bordercollection', 'BorderCollection')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    CellVerticalAlignment = _lazy_import(globals(), 'CellVerticalAlignment', 'aspose.words_foss.model.tables.cellverticalalignment', 'CellVerticalAlignment')
    TextOrientation = _lazy_import(globals(), 'TextOrientation', 'aspose.words_foss.model.text.textorientation', 'TextOrientation')


class CellFormat(IBorderAttrSource, IShadingAttrSource):
    def __init__(self, parent: ICellAttrSource) -> None:
        self.__parent: ICellAttrSource = parent
        self.__borders: BorderCollection = None

    @property
    def borders(self) -> BorderCollection:
        if self.__borders is None:
            self.__borders = BorderCollection(self)
        return self.__borders

    @property
    def bottom_padding(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(cellattr.BottomPadding)))

    @bottom_padding.setter
    def bottom_padding(self, value: float) -> None:
        self.__parent.set_cell_attr(cellattr.BottomPadding, convertutilcore.point_to_twip(value))

    def clear_all_formatting(self) -> None:
        self.__parent.clear_cell_attrs()

    def clear_formatting(self) -> None:
        # WORDSNET-1277 Clearing cell format should not really change the cell width.
        saved_width = self.__parent.get_direct_cell_attr(cellattr.Width)
        saved_preferred_width = self.__parent.get_direct_cell_attr(cellattr.PreferredWidth)

        self.__parent.clear_cell_attrs()

        if saved_width is not None:
            self.__parent.set_cell_attr(cellattr.Width, saved_width)
        if saved_preferred_width is not None:
            self.__parent.set_cell_attr(cellattr.PreferredWidth, saved_preferred_width)

    def fetch_attr(self, key: int) -> object:
        value = self.__parent.get_direct_cell_attr(key)
        return value if value is not None else self.__parent.fetch_inherited_cell_attr(key)

    def fetch_inherited_border_attr(self, key: int) -> object:
        return self.__parent.fetch_inherited_cell_attr(key)

    def fetch_inherited_shading_attr(self, key: int) -> object:
        return self.__parent.fetch_inherited_cell_attr(key)

    @property
    def fit_text(self) -> bool:
        return bool(self.fetch_attr(cellattr.FitText))

    @fit_text.setter
    def fit_text(self, value: bool) -> None:
        self.__parent.set_cell_attr(cellattr.FitText, value)

    def get_direct_border_attr(self, key: int) -> object:
        return self.__parent.get_direct_cell_attr(key)

    @property
    def hide_mark(self) -> bool:
        return bool(self.fetch_attr(cellattr.HideMark))

    @hide_mark.setter
    def hide_mark(self, value: bool) -> None:
        self.__parent.set_cell_attr(cellattr.HideMark, value)

    @property
    def horizontal_merge(self) -> CellMerge:
        return CellMerge(self.fetch_attr(cellattr.HorizontalMerge))

    @horizontal_merge.setter
    def horizontal_merge(self, value: CellMerge) -> None:
        self.__parent.set_cell_attr(cellattr.HorizontalMerge, value)

    @property
    def left_padding(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(cellattr.LeftPadding)))

    @left_padding.setter
    def left_padding(self, value: float) -> None:
        self.__parent.set_cell_attr(cellattr.LeftPadding, convertutilcore.point_to_twip(value))

    @property
    def orientation(self) -> TextOrientation:
        return TextOrientation(self.fetch_attr(cellattr.Orientation))

    @orientation.setter
    def orientation(self, value: TextOrientation) -> None:
        self.__parent.set_cell_attr(cellattr.Orientation, value)

    @property
    def possible_border_keys(self) -> SortedList[BorderType, int]:
        return cellpr.CellPr.PossibleBorderKeys

    @property
    def preferred_width(self) -> PreferredWidth:
        return self.fetch_attr(cellattr.PreferredWidth)

    @preferred_width.setter
    def preferred_width(self, value: PreferredWidth) -> None:
        self.__parent.set_cell_attr(cellattr.PreferredWidth, value)

    @property
    def right_padding(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(cellattr.RightPadding)))

    @right_padding.setter
    def right_padding(self, value: float) -> None:
        self.__parent.set_cell_attr(cellattr.RightPadding, convertutilcore.point_to_twip(value))

    def set_border_attr(self, key: int, value: object) -> None:
        self.__parent.set_cell_attr(key, value)

    def set_paddings(self, leftPadding: float, topPadding: float, rightPadding: float, bottomPadding: float) -> None:
        self.left_padding = leftPadding
        self.top_padding = topPadding
        self.right_padding = rightPadding
        self.bottom_padding = bottomPadding

    @property
    def shading(self) -> Shading:
        # <<GetOrCreateComplexAttr>> pattern
        shading = self.__parent.get_direct_cell_attr(cellattr.Shading)
        if shading is None:
            parent = self
            shading = Shading(parent, cellattr.Shading)
            self.__parent.set_cell_attr(cellattr.Shading, shading)
        return shading

    @property
    def top_padding(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(cellattr.TopPadding)))

    @top_padding.setter
    def top_padding(self, value: float) -> None:
        self.__parent.set_cell_attr(cellattr.TopPadding, convertutilcore.point_to_twip(value))

    @property
    def vertical_alignment(self) -> CellVerticalAlignment:
        return CellVerticalAlignment(self.fetch_attr(cellattr.VerticalAlignment))

    @vertical_alignment.setter
    def vertical_alignment(self, value: CellVerticalAlignment) -> None:
        self.__parent.set_cell_attr(cellattr.VerticalAlignment, value)

    @property
    def vertical_merge(self) -> CellMerge:
        return CellMerge(self.fetch_attr(cellattr.VerticalMerge))

    @vertical_merge.setter
    def vertical_merge(self, value: CellMerge) -> None:
        self.__parent.set_cell_attr(cellattr.VerticalMerge, value)

    @property
    def width(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(cellattr.Width)))

    @width.setter
    def width(self, value: float) -> None:
        value_twips = convertutilcore.point_to_twip(value)
        self.__parent.set_cell_attr(cellattr.Width, value_twips)

        preferred = PreferredWidth.from_twips_safe(value_twips)
        self.__parent.set_cell_attr(cellattr.PreferredWidth, preferred)

    @property
    def wrap_text(self) -> bool:
        return bool(self.fetch_attr(cellattr.WrapText))

    @wrap_text.setter
    def wrap_text(self, value: bool) -> None:
        self.__parent.set_cell_attr(cellattr.WrapText, value)


from inspect import getattr_static as _static

CellFormat.set_paddings = _api.keywords(_static(CellFormat, 'set_paddings'), False, [['leftPadding', 'topPadding', 'rightPadding', 'bottomPadding']])

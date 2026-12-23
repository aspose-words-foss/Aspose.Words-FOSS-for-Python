from __future__ import annotations

from aspose.words_foss.model.formatting.iborderattrsource import IBorderAttrSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import tableattr
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.borders.bordercollection import BorderCollection
    from aspose.words_foss.model.borders.bordertype import BorderType
    from dotnet.collections import SortedList
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.formatting.irowattrsource import IRowAttrSource
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    BorderCollection = _lazy_import(globals(), 'BorderCollection', 'aspose.words_foss.model.borders.bordercollection', 'BorderCollection')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')


class RowFormat(IBorderAttrSource):
    def __init__(self, parent: IRowAttrSource) -> None:
        self.__parent: IRowAttrSource = parent
        self.__borders: BorderCollection = None

    @property
    def allow_break_across_pages(self) -> bool:
        return bool(self.fetch_attr(tableattr.AllowBreakAcrossPages))

    @allow_break_across_pages.setter
    def allow_break_across_pages(self, value: bool) -> None:
        self.__parent.set_row_attr(tableattr.AllowBreakAcrossPages, value)

    @property
    def borders(self) -> BorderCollection:
        if self.__borders is None:
            self.__borders = BorderCollection(self)
        return self.__borders

    def clear_formatting(self) -> None:
        self.__parent.reset_to_default_attrs()

    def fetch_attr(self, key: int) -> object:
        return self.__parent.fetch_row_attr(key)

    def fetch_inherited_border_attr(self, key: int) -> object:
        return self.__parent.fetch_inherited_row_attr(key)

    def fetch_or_create_complex_row_attr(self, key: int) -> object:
        direct_value = self.__parent.get_direct_row_attr(key)
        if direct_value is not None:
            return direct_value
        default_value = TablePr.fetch_default_attr(key)
        cloned_value = default_value.deep_clone_complex_attr()
        self.__parent.set_row_attr(key, cloned_value)
        return cloned_value

    def get_direct_border_attr(self, key: int) -> object:
        return self.__parent.get_direct_row_attr(key)

    @property
    def heading_format(self) -> bool:
        return bool(self.fetch_attr(tableattr.HeadingFormat))

    @heading_format.setter
    def heading_format(self, value: bool) -> None:
        self.__parent.set_row_attr(tableattr.HeadingFormat, value)

    @property
    def height(self) -> float:
        height = self.__parent.fetch_row_attr(tableattr.RowHeight)
        return convertutilcore.twip_to_point(height.value)

    @height.setter
    def height(self, value: float) -> None:
        height = self.fetch_or_create_complex_row_attr(tableattr.RowHeight)
        height.value = convertutilcore.point_to_twip(value)

    @property
    def height_rule(self) -> HeightRule:
        height = self.__parent.fetch_row_attr(tableattr.RowHeight)
        return height.rule

    @height_rule.setter
    def height_rule(self, value: HeightRule) -> None:
        height = self.fetch_or_create_complex_row_attr(tableattr.RowHeight)
        height.rule = value

    @property
    def possible_border_keys(self) -> SortedList[BorderType, int]:
        return TablePr.PossibleBorderKeys

    def set_border_attr(self, key: int, value: object) -> None:
        self.__parent.set_row_attr(key, value)
from __future__ import annotations
import math

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import sectattr
    from aspose.foundation.base import convertutilcore
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.sections.pagesetup import PageSetup
    from aspose.words_foss.model.sections.textcolumn import TextColumn
    from aspose.words_foss.model.sections.textcolumncollectioninternal import TextColumnCollectionInternal
else:
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    TextColumnCollectionInternal = _lazy_import(globals(), 'TextColumnCollectionInternal', 'aspose.words_foss.model.sections.textcolumncollectioninternal', 'TextColumnCollectionInternal')


class TextColumnCollection:
    MinColumns: int = 1
    MaxColumns: int = 45  # As per Word 2003.

    def __init__(self, pageSetup: PageSetup) -> None:
        self.__page_setup: PageSetup = pageSetup

    @property
    def columns(self) -> TextColumnCollectionInternal:
        columns = self.__page_setup.parent.get_direct_section_attr(sectattr.Columns)
        if columns is None:
            columns = TextColumnCollectionInternal()
            columns.set_count(self.columns_count)
            self.__page_setup.parent.set_section_attr(sectattr.Columns, columns)
        return columns

    @property
    def columns_count(self) -> int:
        return int(self.fetch_attr(sectattr.ColumnsCount))

    @columns_count.setter
    def columns_count(self, value: int) -> None:
        self.__page_setup.parent.set_section_attr(sectattr.ColumnsCount, value)

    @property
    def count(self) -> int:
        return self.columns_count

    @property
    def evenly_spaced(self) -> bool:
        return bool(self.fetch_attr(sectattr.ColumnsEvenlySpaced))

    @evenly_spaced.setter
    def evenly_spaced(self, value: bool) -> None:
        self.set_attr(sectattr.ColumnsEvenlySpaced, value)

    def fetch_attr(self, key: int) -> object:
        return self.__page_setup.parent.fetch_section_attr(key)

    @property
    def line_between(self) -> bool:
        return bool(self.fetch_attr(sectattr.ColumnsLineBetween))

    @line_between.setter
    def line_between(self, value: bool) -> None:
        self.__page_setup.parent.set_section_attr(sectattr.ColumnsLineBetween, value)

    def set_attr(self, key: int, value: object) -> None:
        if key == sectattr.ColumnsCount:
            newCount = int(value)

            # Keep the column counter and the actual number of columns in sync.
            self.columns_count = newCount
            self.columns.set_count(newCount)
        else:
            self.__page_setup.parent.set_section_attr(key, value)

    def set_count(self, newCount: int) -> None:
        if (newCount < self.MinColumns) or (newCount > self.MaxColumns):
            raise ArgumentOutOfRangeException("newCount")

        self.set_attr(sectattr.ColumnsCount, newCount)

    @property
    def spacing(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(sectattr.ColumnsSpacing)))

    @spacing.setter
    def spacing(self, value: float) -> None:
        self.set_attr(sectattr.ColumnsSpacing, convertutilcore.point_to_twip(value))

    @property
    def width(self) -> float:
        contentWidth = self.__page_setup.content_width_in_text_direction
        totalColumnsWidth = contentWidth - self.spacing * (self.count - 1)
        count = self.count
        if count == 0:
            if totalColumnsWidth == 0 or math.isnan(totalColumnsWidth):
                return math.nan
            return math.copysign(math.inf, totalColumnsWidth)
        return totalColumnsWidth / count

    def __getitem__(self, index: int) -> TextColumn:
        return self.columns[index]


from inspect import getattr_static as _static

TextColumnCollection.__init__ = _api.keywords(_static(TextColumnCollection, '__init__'), False, [['pageSetup']])
TextColumnCollection.set_count = _api.keywords(_static(TextColumnCollection, 'set_count'), False, [['newCount']])

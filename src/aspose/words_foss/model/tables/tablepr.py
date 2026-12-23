from __future__ import annotations
from aspose.words_foss.model.tables.tablepr_partial_part_1 import TablePr_partial_part_1

from dotnet.collections import SortedList
from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
from aspose.words_foss.model.formatting.irowattrsource import IRowAttrSource
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.text.height import Height
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.tables.tablealignment import TableAlignment
    from aspose.words_foss.model.tables.tablestyleoptions import TableStyleOptions
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.formatting import tableattr
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    Height = _lazy_import(globals(), 'Height', 'aspose.words_foss.model.text.height', 'Height')
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')
    TableAlignment = _lazy_import(globals(), 'TableAlignment', 'aspose.words_foss.model.tables.tablealignment', 'TableAlignment')
    TableStyleOptions = _lazy_import(globals(), 'TableStyleOptions', 'aspose.words_foss.model.tables.tablestyleoptions', 'TableStyleOptions')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')


class TablePr(TablePr_partial_part_1, WordAttrCollection, IRowAttrSource):
    __defaults: TablePr
    PossibleBorderKeys: SortedList[BorderType, int] = SortedList()

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = TablePr()

        # These are complex attributes. Be careful not to modify the actual values in them.
        cls.__defaults.add(tableattr.BorderTop, Border())
        cls.__defaults.add(tableattr.BorderLeft, Border())
        cls.__defaults.add(tableattr.BorderBottom, Border())
        cls.__defaults.add(tableattr.BorderRight, Border())
        cls.__defaults.add(tableattr.BorderHorizontal, Border())
        cls.__defaults.add(tableattr.BorderVertical, Border())
        cls.__defaults.add(tableattr.Shading, Shading())

        cls.__defaults.add(tableattr.Istd, styleindex.TableNormal)
        cls.__defaults.add(tableattr.StyleOptions, TableStyleOptions.Default)

        cls.__defaults.add(tableattr.PreferredWidth, PreferredWidth.Auto)
        cls.__defaults.add(tableattr.AllowAutoFit, False)
        cls.__defaults.add(tableattr.LeftIndent, 0)
        cls.__defaults.add(tableattr.WidthBeforeOriginal, PreferredWidth.Auto)
        cls.__defaults.add(tableattr.WidthBefore, PreferredWidth.Auto)
        cls.__defaults.add(tableattr.WidthAfter, PreferredWidth.Auto)
        cls.__defaults.add(tableattr.WidthAfterOriginal, PreferredWidth.Auto)
        cls.__defaults.add(tableattr.Alignment, TableAlignment.Left)
        cls.__defaults.add(tableattr.Bidi, False)

        cls.__defaults.add(tableattr.TopPadding, 0)
        cls.__defaults.add(tableattr.BottomPadding, 0)
        cls.__defaults.add(tableattr.LeftPadding, 0)
        cls.__defaults.add(tableattr.RightPadding, 0)

        cls.__defaults.add(tableattr.CellSpacing, PreferredWidth.ZeroTwips)

        # TODO RK MS-OI29500 2.1.179 Part 1 Section 17.4.81, trHeight (Table Row Height)
        # a. The standard states that if the hRule attribute is omitted, then its value is assumed to be auto.
        # In Word, if the hRule attribute is omitted, then its value is assumed to be atLeast.
        #
        # Auto is equivalent to (AtLeast rule with 0 value).
        cls.__defaults.add(tableattr.RowHeight, Height(HeightRule.Auto, 0))
        cls.__defaults.add(tableattr.AllowBreakAcrossPages, True)
        cls.__defaults.add(tableattr.HeadingFormat, False)

        cls.__defaults.add(tableattr.AllowOverlap, True)
        cls.__defaults.add(tableattr.FrameDistanceFromTop, 0)
        cls.__defaults.add(tableattr.FrameDistanceFromBottom, 0)
        cls.__defaults.add(tableattr.FrameDistanceFromLeft, 0)
        cls.__defaults.add(tableattr.FrameDistanceFromRight, 0)
        cls.__defaults.add(tableattr.RelativeHorizontalPosition, RelativeHorizontalPosition.Default)
        cls.__defaults.add(tableattr.RelativeVerticalPosition, RelativeVerticalPosition.TableDefault)
        cls.__defaults.add(tableattr.FrameLeft, 0)
        cls.__defaults.add(tableattr.FrameTop, 0)
        cls.__defaults.add(tableattr.HorizontalAlignment, HorizontalAlignment.None_)
        cls.__defaults.add(tableattr.VerticalAlignment, VerticalAlignment.None_)

        # Defaults are zero as per the DII implementation notes.
        cls.__defaults.add(tableattr.StyleRowBandSize, 0)
        cls.__defaults.add(tableattr.StyleColBandSize, 0)

        cls.__defaults.add(tableattr.Title, "")
        cls.__defaults.add(tableattr.Description, "")

        cls.__defaults.add(tableattr.Hidden, False)
        cls.__defaults.add(tableattr.HtmlBlockId, 0)

        cls.__defaults.add(tableattr.Sys_GridBefore, 0)
        cls.__defaults.add(tableattr.Sys_GridAfter, 0)
        cls.__defaults.add(tableattr.Sys_LeftIndent97, 0)
        cls.__defaults.add(tableattr.Sys_LeftIndent97Base, 0)
        cls.__defaults.add(tableattr.Sys_Word97Logic, False)
        cls.__defaults.add(tableattr.Sys_DxaLeft, 0)
        cls.__defaults.add(tableattr.Sys_DxaGapHalf, 0)
        cls.__defaults.add(tableattr.Sys_Alignment97, TableAlignment.Left)

        cls.PossibleBorderKeys.add(BorderType.Top, tableattr.BorderTop)
        cls.PossibleBorderKeys.add(BorderType.Left, tableattr.BorderLeft)
        cls.PossibleBorderKeys.add(BorderType.Bottom, tableattr.BorderBottom)
        cls.PossibleBorderKeys.add(BorderType.Right, tableattr.BorderRight)
        cls.PossibleBorderKeys.add(BorderType.Horizontal, tableattr.BorderHorizontal)
        cls.PossibleBorderKeys.add(BorderType.Vertical, tableattr.BorderVertical)

    @property
    def alignment(self) -> TableAlignment:
        return TableAlignment(self.fetch_attr(tableattr.Alignment))

    @alignment.setter
    def alignment(self, value: TableAlignment) -> None:
        self.set_attr(tableattr.Alignment, value)

    @property
    def allow_auto_fit(self) -> bool:
        return bool(self.fetch_attr(tableattr.AllowAutoFit))

    @allow_auto_fit.setter
    def allow_auto_fit(self, value: bool) -> None:
        self.set_attr(tableattr.AllowAutoFit, value)

    @property
    def allow_break_across_pages(self) -> bool:
        return bool(self.fetch_attr(tableattr.AllowBreakAcrossPages))

    @property
    def allow_overlap(self) -> bool:
        return bool(self.fetch_attr(tableattr.AllowOverlap))

    @property
    def bidi(self) -> bool:
        return bool(self.fetch_attr(tableattr.Bidi))

    @bidi.setter
    def bidi(self, value: bool) -> None:
        self.set_attr(tableattr.Bidi, value)

    @property
    def border_bottom(self) -> Border:
        return self.get_direct_attr(tableattr.BorderBottom)

    @property
    def border_horizontal(self) -> Border:
        return self.get_direct_attr(tableattr.BorderHorizontal)

    @property
    def border_left(self) -> Border:
        return self.get_direct_attr(tableattr.BorderLeft)

    @property
    def border_right(self) -> Border:
        return self.get_direct_attr(tableattr.BorderRight)

    @property
    def border_top(self) -> Border:
        return self.get_direct_attr(tableattr.BorderTop)

    @property
    def border_vertical(self) -> Border:
        return self.get_direct_attr(tableattr.BorderVertical)

    @property
    def bottom_padding(self) -> int:
        return int(self.fetch_attr(tableattr.BottomPadding))

    @bottom_padding.setter
    def bottom_padding(self, value: int) -> None:
        self.set_attr(tableattr.BottomPadding, value)

    @property
    def cell_spacing(self) -> PreferredWidth:
        return self.fetch_attr(tableattr.CellSpacing)

    @staticmethod
    def create_ms_word_looking() -> TablePr:
        result = TablePr()

        default_left_and_right_cell_padding = 108
        result.left_padding = default_left_and_right_cell_padding
        result.right_padding = default_left_and_right_cell_padding

        result.allow_auto_fit = True

        # Although MS Word does not actually set table preferred width to 100% on table creation, it sort of behaves that way.
        # We cannot directly emulate this behavior and hence the next best option is to set preferred width to 100% so
        # any table created by the user in AW will occupy the available width.
        result.preferred_width = PreferredWidth.from_percent(100)

        # This is the default thin black border that MS Word creates.
        for key in TablePr.PossibleBorderKeys.values:
            result.set_attr(key, Border(LineStyle.Single, 4, DrColor.Empty))

        return result

    @property
    def frame_distance_from_bottom(self) -> int:
        return int(self.fetch_attr(tableattr.FrameDistanceFromBottom))

    @property
    def frame_distance_from_left(self) -> int:
        return int(self.fetch_attr(tableattr.FrameDistanceFromLeft))

    @property
    def frame_distance_from_right(self) -> int:
        return int(self.fetch_attr(tableattr.FrameDistanceFromRight))

    @property
    def frame_distance_from_top(self) -> int:
        return int(self.fetch_attr(tableattr.FrameDistanceFromTop))

    @property
    def grid_after(self) -> int:
        return int(self.fetch_attr(tableattr.Sys_GridAfter))

    @property
    def grid_before(self) -> int:
        return int(self.fetch_attr(tableattr.Sys_GridBefore))

    @property
    def has_borders(self) -> bool:
        return (
            self.contains_key(tableattr.BorderTop)
            or self.contains_key(tableattr.BorderLeft)
            or self.contains_key(tableattr.BorderBottom)
            or self.contains_key(tableattr.BorderRight)
            or self.contains_key(tableattr.BorderHorizontal)
            or self.contains_key(tableattr.BorderVertical)
        )

    @property
    def heading_format(self) -> bool:
        return bool(self.fetch_attr(tableattr.HeadingFormat))

    @property
    def height(self) -> int:
        return self.fetch_attr(tableattr.RowHeight).value

    @height.setter
    def height(self, value: int) -> None:
        self.get_or_create_complex_attr(tableattr.RowHeight).value = value

    @property
    def height_rule(self) -> HeightRule:
        return self.fetch_attr(tableattr.RowHeight).rule

    @height_rule.setter
    def height_rule(self, value: HeightRule) -> None:
        self.get_or_create_complex_attr(tableattr.RowHeight).rule = value

    @staticmethod
    def invert_table_bands(options: TableStyleOptions) -> TableStyleOptions:
        return options ^ (TableStyleOptions.RowBands | TableStyleOptions.ColumnBands)

    @property
    def istd(self) -> int:
        return int(self.fetch_attr(tableattr.Istd))

    @istd.setter
    def istd(self, value: int) -> None:
        self.set_attr(tableattr.Istd, value)

    @property
    def left_indent(self) -> int:
        return int(self.fetch_attr(tableattr.LeftIndent))

    @left_indent.setter
    def left_indent(self, value: int) -> None:
        self.set_attr(tableattr.LeftIndent, value)

    @property
    def left_padding(self) -> int:
        return int(self.fetch_attr(tableattr.LeftPadding))

    @left_padding.setter
    def left_padding(self, value: int) -> None:
        self.set_attr(tableattr.LeftPadding, value)

    @property
    def preferred_width(self) -> PreferredWidth:
        return self.fetch_attr(tableattr.PreferredWidth)

    @preferred_width.setter
    def preferred_width(self, value: PreferredWidth) -> None:
        self.set_attr(tableattr.PreferredWidth, value)

    def remove_borders(self) -> None:
        for key in TablePr.PossibleBorderKeys.values:
            self.remove(key)

    def remove_shading(self) -> None:
        self.remove(tableattr.Shading)

    @staticmethod
    def reverse_alignment(alignment: TableAlignment) -> TableAlignment:
        if alignment == TableAlignment.Left:
            return TableAlignment.Right
        elif alignment == TableAlignment.Right:
            return TableAlignment.Left
        else:
            return alignment

    @property
    def right_padding(self) -> int:
        return int(self.fetch_attr(tableattr.RightPadding))

    @right_padding.setter
    def right_padding(self, value: int) -> None:
        self.set_attr(tableattr.RightPadding, value)

    @property
    def shading(self) -> Shading:
        return self.get_direct_attr(tableattr.Shading)

    @shading.setter
    def shading(self, value: Shading) -> None:
        self.set_attr(tableattr.Shading, value)

    @property
    def style_col_band_size(self) -> int:
        return int(self.fetch_attr(tableattr.StyleColBandSize))

    @property
    def style_options(self) -> TableStyleOptions:
        return TableStyleOptions(self.fetch_attr(tableattr.StyleOptions))

    @property
    def style_row_band_size(self) -> int:
        return int(self.fetch_attr(tableattr.StyleRowBandSize))

    @property
    def top_padding(self) -> int:
        return int(self.fetch_attr(tableattr.TopPadding))

    @top_padding.setter
    def top_padding(self, value: int) -> None:
        self.set_attr(tableattr.TopPadding, value)


TablePr._static_init()
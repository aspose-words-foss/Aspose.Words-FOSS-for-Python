from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.tables.tablegridattr import TableGridAttr
    from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    WordAttrCollection = _lazy_import(globals(), 'WordAttrCollection', 'aspose.words_foss.model.formatting.wordattrcollection', 'WordAttrCollection')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.tablepr import TablePr


class TablePr_partial_part_1:
    @property
    def calculated_grid(self) -> TableGridAttr:
        return self.get_direct_attr(tableattr.Sys_CalculatedTableGrid)

    @calculated_grid.setter
    def calculated_grid(self, value: TableGridAttr) -> None:
        self.set_attr(tableattr.Sys_CalculatedTableGrid, value)

    @property
    def cells_pr(self) -> 'CellPrCollection':
        from aspose.words_foss.model.tables.cellprcollection import CellPrCollection
        return self.get_direct_attr(tableattr.Sys_Cells)

    def clear_row_attrs(self) -> None:
        WordAttrCollection.clear(self)

    @property
    def description(self) -> str:
        return self.fetch_attr(tableattr.Description)

    @description.setter
    def description(self, value: str) -> None:
        self.set_attr(tableattr.Description, value)

    @staticmethod
    def fetch_default_attr(key: int) -> object:
        from aspose.words_foss.model.tables.tablepr import TablePr
        return TablePr._TablePr__defaults.fetch_attr(key)

    def fetch_inherited_row_attr(self, key: int) -> object:
        return WordAttrCollection.fetch_inherited_attr(self, key)

    def fetch_row_attr(self, key: int) -> object:
        return WordAttrCollection.fetch_attr(self, key)

    @property
    def final_pr(self) -> 'TablePr':
        if not self.has_format_revision:
            return self
        final_pr_copy = attrcollectionextension.clone(self)
        final_pr_copy.accept_format_revision()
        return final_pr_copy

    @property
    def frame_left(self) -> int:
        return self.fetch_attr(tableattr.FrameLeft)

    @frame_left.setter
    def frame_left(self, value: int) -> None:
        self.set_attr(tableattr.FrameLeft, value)

    @property
    def frame_top(self) -> int:
        return self.fetch_attr(tableattr.FrameTop)

    @frame_top.setter
    def frame_top(self, value: int) -> None:
        self.set_attr(tableattr.FrameTop, value)

    def get_defaults(self) -> AttrCollection:
        from aspose.words_foss.model.tables.tablepr import TablePr
        return TablePr._TablePr__defaults

    def get_direct_row_attr(self, key: int) -> object:
        return WordAttrCollection.get_direct_attr(self, key)

    def get_direct_width_before_after_value(self, attributeKey: int) -> PreferredWidth:
        return self.get_direct_attr(attributeKey)

    def get_distance_from_table_left_to_text(self, firstCellPr: CellPr, isNested: bool) -> int:
        if isNested:
            s = -self.get_left_border_width(firstCellPr)
            quotient = abs(s) // 2
            return quotient if s >= 0 else -quotient

        left_padding = self.get_first_cell_left_padding(firstCellPr)
        full_cell_spacing = self.cell_spacing.value_raw * 2

        if left_padding == 0 or full_cell_spacing > 0:
            left_border_width = self.get_left_border_width(firstCellPr)
        else:
            left_border_width = 0

        if full_cell_spacing == 0:
            quotient = abs(left_border_width) // 2
            left_border_width = quotient if left_border_width >= 0 else -quotient

        effective_full_cell_spacing = full_cell_spacing if full_cell_spacing > 0 else 0

        return left_padding + effective_full_cell_spacing + left_border_width

    def get_first_cell_left_padding(self, firstCellPr: CellPr) -> int:
        first_cell_left_padding = firstCellPr.get_direct_attr(cellattr.LeftPadding)
        return int(first_cell_left_padding) if first_cell_left_padding is not None else self.left_padding

    def get_left_border_width(self, firstCellPr: CellPr) -> int:
        left_cell_border = firstCellPr.border_left
        if left_cell_border is None:
            left_cell_border = self.border_left
        if left_cell_border is not None:
            return convertutilcore.eights_point_to_twip(left_cell_border.raw_line_width)
        return 0

    def get_table_left(self, firstCellPr: CellPr, isNested: bool) -> int:
        return self.left_indent - self.get_distance_from_table_left_to_text(firstCellPr, isNested)

    @property
    def has_frame_left(self) -> bool:
        return self.contains_key(tableattr.FrameLeft)

    @property
    def has_frame_top(self) -> bool:
        return self.contains_key(tableattr.FrameTop)

    @property
    def has_nondefault_horizontal_alignment(self) -> bool:
        return self.contains_key(tableattr.HorizontalAlignment) and (self.horizontal_alignment != HorizontalAlignment.Default)

    @property
    def has_nondefault_relative_horizontal_position(self) -> bool:
        return self.contains_key(tableattr.RelativeHorizontalPosition) and (self.relative_horizontal_position != RelativeHorizontalPosition.Default)

    @property
    def has_nondefault_relative_vertical_position(self) -> bool:
        return self.contains_key(tableattr.RelativeVerticalPosition) and (self.relative_vertical_position != RelativeVerticalPosition.TableDefault)

    @property
    def has_nondefault_vertical_alignment(self) -> bool:
        return self.contains_key(tableattr.VerticalAlignment) and (self.vertical_alignment != VerticalAlignment.Default)

    @property
    def hidden(self) -> bool:
        return self.fetch_attr(tableattr.Hidden)

    @hidden.setter
    def hidden(self, value: bool) -> None:
        self.set_attr(tableattr.Hidden, value)

    @property
    def horizontal_alignment(self) -> HorizontalAlignment:
        return HorizontalAlignment(self.fetch_attr(tableattr.HorizontalAlignment))

    @property
    def html_block_id(self) -> int:
        return self.fetch_attr(tableattr.HtmlBlockId)

    @html_block_id.setter
    def html_block_id(self, value: int) -> None:
        self.set_attr(tableattr.HtmlBlockId, value)

    @property
    def is_floating(self) -> bool:
        has_floating_attribute = (
            self.has_frame_left
            or self.has_frame_top
            or self.has_nondefault_relative_horizontal_position
            or self.has_nondefault_horizontal_alignment
            or self.has_nondefault_vertical_alignment
        )
        return has_floating_attribute or (
            self.has_nondefault_relative_vertical_position
            and (self.relative_vertical_position != RelativeVerticalPosition.Page)
        )

    def is_same_floating_positioning(self, rhs: 'TablePr') -> bool:
        is_apo1 = self.is_floating
        is_apo2 = rhs.is_floating

        if not is_apo1 and not is_apo2:
            return True

        if is_apo1 != is_apo2:
            return False

        if self.allow_overlap != rhs.allow_overlap:
            return False

        if self.relative_horizontal_position != rhs.relative_horizontal_position:
            return False

        if self.relative_vertical_position != rhs.relative_vertical_position:
            return False

        if self.frame_left != rhs.frame_left:
            return False

        if self.frame_top != rhs.frame_top:
            return False

        if self.horizontal_alignment != rhs.horizontal_alignment:
            return False

        if self.vertical_alignment != rhs.vertical_alignment:
            return False

        return True

    @property
    def relative_horizontal_position(self) -> RelativeHorizontalPosition:
        return RelativeHorizontalPosition(self.fetch_attr(tableattr.RelativeHorizontalPosition))

    @relative_horizontal_position.setter
    def relative_horizontal_position(self, value: RelativeHorizontalPosition) -> None:
        self.set_attr(tableattr.RelativeHorizontalPosition, value)

    @property
    def relative_vertical_position(self) -> RelativeVerticalPosition:
        return RelativeVerticalPosition(self.fetch_attr(tableattr.RelativeVerticalPosition))

    @relative_vertical_position.setter
    def relative_vertical_position(self, value: RelativeVerticalPosition) -> None:
        self.set_attr(tableattr.RelativeVerticalPosition, value)

    def remove_cells_pr(self) -> None:
        self.remove(tableattr.Sys_Cells)

        rev = self.format_revision
        if rev is not None:
            rev.rev_pr.remove(tableattr.Sys_Cells)

    def reset_to_default_attrs(self) -> None:
        self.clear_row_attrs()

    @property
    def revised_pr(self) -> 'TablePr':
        if self.has_format_revision:
            return self.format_revision.rev_pr
        return self

    def set_row_attr(self, key: int, value: object) -> None:
        WordAttrCollection.set_attr(self, key, value)

    @property
    def title(self) -> str:
        return self.fetch_attr(tableattr.Title)

    @title.setter
    def title(self, value: str) -> None:
        self.set_attr(tableattr.Title, value)

    @property
    def vertical_alignment(self) -> VerticalAlignment:
        return VerticalAlignment(self.fetch_attr(tableattr.VerticalAlignment))

    @property
    def width_after(self) -> PreferredWidth:
        return self.fetch_attr(tableattr.WidthAfter)

    @width_after.setter
    def width_after(self, value: PreferredWidth) -> None:
        self.set_attr(tableattr.WidthAfter, value)

    @property
    def width_after_twips(self) -> int:
        return self.fetch_attr(tableattr.WidthAfter).value_twips_safe

    @width_after_twips.setter
    def width_after_twips(self, value: int) -> None:
        typed_value = PreferredWidth.from_twips_safe(value) if value > 0 else PreferredWidth.Auto
        self.set_attr(tableattr.WidthAfter, typed_value)

    @property
    def width_before(self) -> PreferredWidth:
        return self.fetch_attr(tableattr.WidthBefore)

    @width_before.setter
    def width_before(self, value: PreferredWidth) -> None:
        self.set_attr(tableattr.WidthBefore, value)

    @property
    def width_before_original(self) -> PreferredWidth:
        return self.fetch_attr(tableattr.WidthBeforeOriginal)

    @property
    def width_before_twips(self) -> int:
        return self.fetch_attr(tableattr.WidthBefore).value_twips_safe

    @width_before_twips.setter
    def width_before_twips(self, value: int) -> None:
        typed_value = PreferredWidth.from_twips_safe(value) if value > 0 else PreferredWidth.Auto
        self.set_attr(tableattr.WidthBefore, typed_value)
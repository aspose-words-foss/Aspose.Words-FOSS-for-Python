from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss import _conversion_cache
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import cellattr
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.styles.attrcollectiontype import AttrCollectionType
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.tables.tablestyleoptions import TableStyleOptions
    from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType
else:
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    AttrCollectionType = _lazy_import(globals(), 'AttrCollectionType', 'aspose.words_foss.model.styles.attrcollectiontype', 'AttrCollectionType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    TableStyleOptions = _lazy_import(globals(), 'TableStyleOptions', 'aspose.words_foss.model.tables.tablestyleoptions', 'TableStyleOptions')
    TableStyleOverrideType = _lazy_import(globals(), 'TableStyleOverrideType', 'aspose.words_foss.model.styles.tablestyleoverridetype', 'TableStyleOverrideType')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cell import Cell
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.styles.conditionalstyle import ConditionalStyle
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection


class TableStyle_partial_part_2:
    @overload
    def expand_cell_pr(self, cell: Cell, dstCellPr: CellPr, /) -> None: ...
    @overload
    def expand_cell_pr(self, dstCellPr: CellPr, /) -> None: ...
    def expand_cell_pr(self, cell: Cell | CellPr, dstCellPr: CellPr = ..., /) -> None:
        if dstCellPr is ...:
            # ExpandCellPr(dstCellPr): the base style first, then this style's own formatting.
            dst = cell
            base_style = self.get_base_style()
            if base_style is not None:
                base_style.expand_cell_pr(dst)
            if self._TableStyle__cell_pr is not None:
                self._TableStyle__cell_pr.expand_to(dst)
            return

        # ExpandCellPr(cell, dstCellPr): the whole formatting, then the conditional styles that apply.
        self.expand_cell_pr(dstCellPr)
        conditional_style = self.next_table_style_pr_desc(None)
        while conditional_style is not None:
            if conditional_style.cell_pr is not None and self.is_applicable(cell, conditional_style):
                conditional_style.cell_pr.expand_to(dstCellPr)
            conditional_style = self.next_table_style_pr_desc(conditional_style)

    @overload
    def expand_para_pr(self, cell: Cell, dstParaPr: ParaPr, /) -> None: ...
    @overload
    def expand_para_pr(self, dstParaPr: ParaPr, flags: ParaPrExpandFlags, /) -> None: ...
    def expand_para_pr(self, cell: Cell | ParaPr, dstParaPr: ParaPr | ParaPrExpandFlags, /) -> None:
        from aspose.words_foss.model.tables.cell import Cell

        if cell is not None and not isinstance(cell, Cell):
            # The overload Style declares: expand_para_pr(dstParaPr, flags).
            from aspose.words_foss.model.styles.style import Style

            Style.expand_para_pr(self, cell, dstParaPr)
            return

        base_style = self.get_base_style()
        if base_style is not None:
            base_style.expand_para_pr(cell, dstParaPr)

        # Expand whole formatting first.
        self.para_pr.expand_to(dstParaPr)

        # Expand conditional formatting.
        conditional_style = self.next_table_style_pr_desc(None)
        while conditional_style is not None:
            if conditional_style.para_pr is not None and self.is_applicable(cell, conditional_style):
                conditional_style.para_pr.expand_to(dstParaPr)
            conditional_style = self.next_table_style_pr_desc(conditional_style)

    @overload
    def expand_run_pr(self, cell: Cell, dstRunPr: RunPr, /) -> None: ...
    @overload
    def expand_run_pr(self, dstRunPr: RunPr, flags: RunPrExpandFlags, /) -> None: ...
    def expand_run_pr(self, cell: Cell | RunPr, dstRunPr: RunPr | RunPrExpandFlags, /) -> None:
        from aspose.words_foss.model.tables.cell import Cell

        if cell is not None and not isinstance(cell, Cell):
            # The overload Style declares: expand_run_pr(dstRunPr, flags).
            from aspose.words_foss.model.styles.style import Style

            Style.expand_run_pr(self, cell, dstRunPr)
            return

        base_style = self.get_base_style()
        if base_style is not None:
            base_style.expand_run_pr(cell, dstRunPr)

        # Expand whole formatting first.
        self.run_pr.expand_to(dstRunPr)

        # Expand conditional formatting.
        conditional_style = self.next_table_style_pr_desc(None)
        while conditional_style is not None:
            if conditional_style.run_pr is not None and self.is_applicable(cell, conditional_style):
                conditional_style.run_pr.expand_to(dstRunPr)
            conditional_style = self.next_table_style_pr_desc(conditional_style)

    def fetch_conditional_style_pr(self, type: TableStyleOverrideType, prType: AttrCollectionType) -> WordAttrCollection:
        conditional_style = self.conditional_styles[type]

        if prType == AttrCollectionType.CellPr:
            return conditional_style.cell_pr
        if prType == AttrCollectionType.ParaPr:
            return conditional_style.para_pr
        if prType == AttrCollectionType.RunPr:
            return conditional_style.run_pr
        raise InvalidOperationException("Unknown AttrCollectionType value.")

    def get_attr(self, key: int, cell: Cell, type: AttrCollectionType) -> object:
        c = _conversion_cache.CURRENT.get()
        if c is None or cell is None:
            return self._get_attr_port(key, cell, type)
        ck = (id(self), id(cell), key, type)
        value = c.cell_attr.get(ck, _conversion_cache.MISS)
        if value is not _conversion_cache.MISS:
            return value

        value = None
        # Try conditional formatting first.
        for conditional_style in c.applicable(self, cell):
            pr = conditional_style.get_collection(type)
            if pr is not None:
                # Before get property we might need to transform key.
                value = pr[self.transform_cell_border_key(conditional_style.override_type, cell, key)]
                if value is not None:
                    break

        # Get whole table formatting if no conditional formatting was found.
        if value is None:
            pr = self.get_collection(type)
            if pr is not None:
                value = pr[key]

        if value is None:
            from aspose.words_foss.model.styles.tablestyle import TableStyle

            base_style = self.get_base_style()
            if isinstance(base_style, TableStyle):
                value = base_style.get_attr(key, cell, type)

        c.cell_attr[ck] = value
        c.hold(self, cell)
        return value

    def _get_attr_port(self, key: int, cell: Cell, type: AttrCollectionType) -> object:
        from aspose.words_foss.model.styles.tablestyle import TableStyle

        value = None

        # Try conditional formatting first.
        if self.has_conditional_formatting:
            conditional_style = self.next_conditional_style(None)
            while conditional_style is not None:
                pr = conditional_style.get_collection(type)

                if pr is not None and self.is_applicable(cell, conditional_style):
                    # Before get property we might need to transform key.
                    new_key = self.transform_cell_border_key(conditional_style.override_type, cell, key)

                    value = pr[new_key]

                    if value is not None:
                        return value

                conditional_style = self.next_conditional_style(conditional_style)

        # Get whole table formatting if no conditional formatting was found.
        pr = self.get_collection(type)
        if pr is not None:
            value = pr[key]

        if value is not None:
            return value

        base_style = self.get_base_style()
        if not isinstance(base_style, TableStyle):
            base_style = None
        return base_style.get_attr(key, cell, type) if base_style is not None else None

    def get_cell_attr(self, key: int, cell: Cell) -> object:
        return self.get_attr(key, cell, AttrCollectionType.CellPr)

    def get_collection(self, type: AttrCollectionType) -> WordAttrCollection:
        if type == AttrCollectionType.RunPr:
            return self.run_pr
        if type == AttrCollectionType.ParaPr:
            return self.para_pr
        if type == AttrCollectionType.CellPr:
            return self.cell_pr
        raise InvalidOperationException("Unexpected AttrCollectionType value.")

    def get_expanded_cell_pr(self) -> CellPr:
        from aspose.words_foss.model.tables.cellpr import CellPr

        dst_cell_pr = CellPr()
        self.expand_cell_pr(dst_cell_pr)
        return dst_cell_pr

    def get_expanded_conditional_style(self, type: TableStyleOverrideType) -> ConditionalStyle:
        from aspose.words_foss.model.styles.conditionalstyle import ConditionalStyle

        base_style = self.get_base_style()

        expanded_conditional_style = None

        if base_style is not None:
            expanded_conditional_style = base_style.get_expanded_conditional_style(type)

        if expanded_conditional_style is None:
            expanded_conditional_style = ConditionalStyle(type)

        if self.conditional_styles.contains_table_style_override(type):
            this_conditional_style = self.conditional_styles[type]
            if this_conditional_style.has_run_formatting:
                this_conditional_style.run_pr.expand_to(expanded_conditional_style.run_pr)
                this_conditional_style.run_pr.theme_color_inheritance_hack(expanded_conditional_style.run_pr)

            if this_conditional_style.has_cell_formatting:
                this_conditional_style.cell_pr.expand_to(expanded_conditional_style.cell_pr)

            if this_conditional_style.has_paragraph_formatting:
                this_conditional_style.para_pr.expand_to(expanded_conditional_style.para_pr)

            if this_conditional_style.has_table_formatting:
                this_conditional_style.table_pr.expand_to(expanded_conditional_style.table_pr)

            if this_conditional_style.has_row_formatting:
                this_conditional_style.row_pr.expand_to(expanded_conditional_style.row_pr)

        return expanded_conditional_style

    @overload
    def get_para_attr(self, key: int, cell: Cell, /) -> object: ...
    @overload
    def get_para_attr(self, key: int, view: RevisionsView, /) -> object: ...
    def get_para_attr(self, key: int, cell: Cell | RevisionsView, /) -> object:
        from aspose.words_foss.model.tables.cell import Cell

        if cell is None or isinstance(cell, Cell):
            return self.get_attr(key, cell, AttrCollectionType.ParaPr)

        from aspose.words_foss.model.styles.style import Style

        return Style.get_para_attr(self, key, cell)

    def get_run_attr(self, key: int, cell: Cell) -> object:
        return self.get_attr(key, cell, AttrCollectionType.RunPr)

    def is_applicable(self, cell: Cell, conditionalStyle: ConditionalStyle) -> bool:
        row = cell.parent_row
        if row is None:
            return False
        table_pr = row.table_pr
        if table_pr is None:
            return False

        options = table_pr.style_options
        t = conditionalStyle.override_type

        if t == TableStyleOverrideType.BottomRightCell:
            return ((options & TableStyleOptions.LastRow) != 0 and (options & TableStyleOptions.LastColumn) != 0
                    and row.is_last_row and cell.is_last_cell)
        if t == TableStyleOverrideType.BottomLeftCell:
            return ((options & TableStyleOptions.LastRow) != 0 and (options & TableStyleOptions.FirstColumn) != 0
                    and row.is_last_row and cell.is_first_cell)
        if t == TableStyleOverrideType.TopRightCell:
            return ((options & TableStyleOptions.FirstRow) != 0 and (options & TableStyleOptions.LastColumn) != 0
                    and (row.is_first_row or row.is_heading_row) and cell.is_last_cell)
        if t == TableStyleOverrideType.TopLeftCell:
            return ((options & TableStyleOptions.FirstRow) != 0 and (options & TableStyleOptions.FirstColumn) != 0
                    and (row.is_first_row or row.is_heading_row) and cell.is_first_cell)
        if t == TableStyleOverrideType.LastRow:
            return (options & TableStyleOptions.LastRow) != 0 and row.is_last_row
        if t == TableStyleOverrideType.FirstRow:
            return (options & TableStyleOptions.FirstRow) != 0 and (row.is_first_row or row.is_heading_row)
        if t == TableStyleOverrideType.LastColumn:
            return (options & TableStyleOptions.LastColumn) != 0 and cell.is_last_cell
        if t == TableStyleOverrideType.FirstColumn:
            return (options & TableStyleOptions.FirstColumn) != 0 and cell.is_first_cell

        # Row and cell indexes are not negative and band sizes are at least 1, so // is C# integer division here.
        if t == TableStyleOverrideType.OddRowBanding or t == TableStyleOverrideType.EvenRowBanding:
            if (options & TableStyleOptions.RowBands) == 0:
                return False
            if (options & TableStyleOptions.LastRow) != 0 and row.is_last_row:
                return False
            style_row_band_size = self.table_pr.style_row_band_size
            row_band_size = style_row_band_size if style_row_band_size > 0 else 1
            # Table has first row/column only if table style specifies conditional formatting for the first row.
            # WORDSNET-20751, 21796. MS Word excludes rows marked as repeated on every new page (hasHeadingRow) from
            # banding regardless of whether the First Row conditional style is enabled or not. Do the same.
            has_first_row = ((options & TableStyleOptions.FirstRow) != 0 or row.parent_table.first_row.is_heading_row) and (
                self.conditional_styles.contains_table_style_override(TableStyleOverrideType.FirstRow))
            is_odd_row_band = mathutil.is_odd((row.row_index + (0 if has_first_row else 1)) // row_band_size)
            return is_odd_row_band if t == TableStyleOverrideType.OddRowBanding else not is_odd_row_band
        if t == TableStyleOverrideType.OddColumnBanding or t == TableStyleOverrideType.EvenColumnBanding:
            if (options & TableStyleOptions.ColumnBands) == 0:
                return False
            style_col_band_size = self.table_pr.style_col_band_size
            col_band_size = style_col_band_size if style_col_band_size > 0 else 1
            has_first_col = (options & TableStyleOptions.FirstColumn) != 0 and (
                self.conditional_styles.contains_table_style_override(TableStyleOverrideType.FirstColumn))
            is_odd_col_band = mathutil.is_odd((cell.column_index + (0 if has_first_col else 1)) // col_band_size)
            return is_odd_col_band if t == TableStyleOverrideType.OddColumnBanding else not is_odd_col_band
        raise InvalidOperationException("Unexpected TableStyleOverrideType value.")

    @staticmethod
    def transform_cell_border_key(type: TableStyleOverrideType, cell: Cell, key: int) -> int:
        new_key = key
        if type in (
            TableStyleOverrideType.FirstRow,
            TableStyleOverrideType.LastRow,
            TableStyleOverrideType.OddRowBanding,
            TableStyleOverrideType.EvenRowBanding,
        ):
            if key == cellattr.BorderRight and not cell.is_last_cell:
                new_key = cellattr.BorderVertical
            elif key == cellattr.BorderLeft and not cell.is_first_cell:
                new_key = cellattr.BorderVertical
        elif type in (
            TableStyleOverrideType.FirstColumn,
            TableStyleOverrideType.LastColumn,
            TableStyleOverrideType.OddColumnBanding,
            TableStyleOverrideType.EvenColumnBanding,
        ):
            if key == cellattr.BorderBottom and not cell.parent_row.is_last_row:
                new_key = cellattr.BorderHorizontal
            elif key == cellattr.BorderTop and not cell.parent_row.is_first_row:
                new_key = cellattr.BorderHorizontal

        return new_key
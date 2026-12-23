from __future__ import annotations
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.styles.conditionalstyle import ConditionalStyle
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.styles.tablestyle import TableStyle
    from aspose.words_foss.model.tables.tablestyleoptions import TableStyleOptions
    from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    CellPr = _lazy_import(globals(), 'CellPr', 'aspose.words_foss.model.tables.cellpr', 'CellPr')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')
    TableStyle = _lazy_import(globals(), 'TableStyle', 'aspose.words_foss.model.styles.tablestyle', 'TableStyle')
    TableStyleOptions = _lazy_import(globals(), 'TableStyleOptions', 'aspose.words_foss.model.tables.tablestyleoptions', 'TableStyleOptions')
    TableStyleOverrideType = _lazy_import(globals(), 'TableStyleOverrideType', 'aspose.words_foss.model.styles.tablestyleoverridetype', 'TableStyleOverrideType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class TableFormattingExpander_partial_part_1:
    def calc_parts_to_apply(self, options: TableStyleOptions) -> None:
        self._TableFormattingExpander__is_apply_first_row = (options & TableStyleOptions.FirstRow) != 0
        self._TableFormattingExpander__is_apply_last_row = (options & TableStyleOptions.LastRow) != 0
        self._TableFormattingExpander__is_apply_first_col = (options & TableStyleOptions.FirstColumn) != 0
        self._TableFormattingExpander__is_apply_last_col = (options & TableStyleOptions.LastColumn) != 0
        self._TableFormattingExpander__is_apply_row_band = (
            (options & TableStyleOptions.RowBands) != 0
            and self._TableFormattingExpander__row_band_size > 0
        )
        self._TableFormattingExpander__is_apply_col_band = (
            (options & TableStyleOptions.ColumnBands) != 0
            and self._TableFormattingExpander__col_band_size > 0
        )

        # WORDSNET-27004 Despite of table can have StyleLook with FirstRow, LastRow, etc turned on
        # table style itself can have no formatting defined for these conditions.
        # Word treats it as formatting is off for the condition.
        # Note we should apply corner cells as recently i.e relay on TableStyleLook.

        # First preserve "corners" look. It should be applied regardless conditional formatting are present for FirstRow, FirstCol etc.
        self._TableFormattingExpander__is_apply_nw = (
            self._TableFormattingExpander__is_apply_first_row
            and self._TableFormattingExpander__is_apply_first_col
        )
        self._TableFormattingExpander__is_apply_ne = (
            self._TableFormattingExpander__is_apply_first_row
            and self._TableFormattingExpander__is_apply_last_col
        )
        self._TableFormattingExpander__is_apply_sw = (
            self._TableFormattingExpander__is_apply_last_row
            and self._TableFormattingExpander__is_apply_first_col
        )
        self._TableFormattingExpander__is_apply_se = (
            self._TableFormattingExpander__is_apply_last_row
            and self._TableFormattingExpander__is_apply_last_col
        )

        # WORDSNET-21775 If 'Use Word 2002 Table Style Rules' option is on,
        # table style for the nwCell should not be applied,
        # despite the firstRow and the firstColumn is enabled in the tblLook.
        if (
            self._TableFormattingExpander__table.document
            .fetch_document_or_glossary_main()
            .compatibility_options
            .use_word_2002_table_style_rules
        ):
            self._TableFormattingExpander__is_apply_nw = False

        # Then consider presence of conditional formatting defined.
        self._TableFormattingExpander__is_apply_first_row = (
            self._TableFormattingExpander__is_apply_first_row
            and (self.get_conditional_style(TableStyleOverrideType.FirstRow) is not None)
        )
        self._TableFormattingExpander__is_apply_last_row = (
            self._TableFormattingExpander__is_apply_last_row
            and (self.get_conditional_style(TableStyleOverrideType.LastRow) is not None)
        )
        self._TableFormattingExpander__is_apply_first_col = (
            self._TableFormattingExpander__is_apply_first_col
            and (self.get_conditional_style(TableStyleOverrideType.FirstColumn) is not None)
        )
        self._TableFormattingExpander__is_apply_last_col = (
            self._TableFormattingExpander__is_apply_last_col
            and (self.get_conditional_style(TableStyleOverrideType.LastColumn) is not None)
        )

    def expand_para_pr(self, para: Paragraph) -> None:
        new_para_pr = ParaPr()

        # Whole table formatting.
        self._TableFormattingExpander__style_para_pr.expand_to(new_para_pr)

        # Conditional formatting.
        self._TableFormattingExpander__para_pr_expander.expand(self, new_para_pr)

        # Save direct attrs.
        para.para_pr.sys_direct_attrs = attrcollectionextension.clone(para.para_pr)
        self._TableFormattingExpander__affected_nodes.append(para)

        # This is the "normal" expansion procedure for a paragraph that is not in a table.
        para.expand_para_pr(new_para_pr, ParaPrExpandFlags.Normal)

        para.para_pr = new_para_pr

    def expand_paragraph_break_run_pr(self, para: Paragraph) -> None:
        new_run_pr = attrcollectionextension.clone(para.document.styles.default_run_pr)

        # Remove attributes which are inherited from global defaults to reduce affected golds.
        new_run_pr.remove_global_defaults()

        # Whole table formatting.
        self._TableFormattingExpander__style_run_pr.expand_to(new_run_pr)

        # Conditional formatting.
        self._TableFormattingExpander__run_pr_expander.expand(self, new_run_pr)

        # Save direct attrs. Don't add this para to ExpandedNodes array because it was added in ExpandParaPr.
        para.paragraph_break_run_pr.sys_direct_attrs = attrcollectionextension.clone(
            para.paragraph_break_run_pr
        )

        # WORDSNET-24396 When there is no revision in direct properties, it still can be found in
        # inherited ones. This means we should use Revised flag, otherwise we will get wrong
        # attributes from the original properties.
        exp_flag = RunPrExpandFlags.NoTableStyle
        if not para.paragraph_break_run_pr.has_format_revision:
            exp_flag |= RunPrExpandFlags.Revised

        # Paragraph and character styles and direct formatting.
        # Table style is already expanded so use appropriate flag.
        para.expand_paragraph_break_run_pr(new_run_pr, exp_flag)

        # WORDSNET-24396 Apply formatting revision just as we do it already
        # in the related WORDSNET-23975 and WORDSNET-24237 in ExpandRunPr().
        if new_run_pr.has_format_revision:
            rev_run_pr = new_run_pr.format_revision.rev_pr
            para.expand_paragraph_break_run_pr(rev_run_pr, exp_flag | RunPrExpandFlags.Revised)
            rev_run_pr.collapse(para.paragraph_break_run_pr)
            rev_run_pr.remove_ignorable_on_collapse_values()

        para.paragraph_break_run_pr = new_run_pr

    def expand_run_pr(self, run: Run) -> None:
        new_run_pr = attrcollectionextension.clone(run.document.styles.default_run_pr)

        # Remove attributes which are inherited from global defaults to reduce affected golds.
        new_run_pr.remove_global_defaults()

        # Whole table formatting.
        self._TableFormattingExpander__style_run_pr.expand_to(new_run_pr)

        # Conditional formatting.
        self._TableFormattingExpander__run_pr_expander.expand(self, new_run_pr)

        # Save direct attrs.
        run.run_pr.sys_direct_attrs = attrcollectionextension.clone(run.run_pr)
        self._TableFormattingExpander__affected_nodes.append(run)

        # Paragraph and character styles and direct formatting.
        # Table style is already expanded so use appropriate flag.
        exp_flag = RunPrExpandFlags.NoTableStyle
        # WORDSNET-16276 Word ignores the "Hyperlink" style when the run locates inside TOC field.
        if self._TableFormattingExpander__is_in_toc_field:
            exp_flag |= RunPrExpandFlags.IgnoreHyperlinkCharStyle

        # WORDSNET-24396 When there is no revision in direct properties, it still can be found in
        # inherited ones. This means we should use Revised flag, otherwise we will get wrong
        # attributes from the original properties.
        if not run.run_pr.has_format_revision:
            exp_flag |= RunPrExpandFlags.Revised

        run.expand_run_pr(new_run_pr, exp_flag)

        # WORDSNET-23975 Apply formatting revision.
        if new_run_pr.has_format_revision:
            rev_run_pr = new_run_pr.format_revision.rev_pr
            run.expand_run_pr(rev_run_pr, exp_flag | RunPrExpandFlags.Revised)

            # WORDSNET-24237 Need to collapse revised properties here.
            rev_run_pr.collapse(run.run_pr)
            rev_run_pr.remove_ignorable_on_collapse_values()

        run.run_pr = new_run_pr

    def get_conditional_style(self, type: TableStyleOverrideType) -> ConditionalStyle:
        return self._TableFormattingExpander__conditional_styles[int(type)]

    @staticmethod
    def is_first_in_band(index: int, bandSize: int) -> bool:
        band_index = abs(index) // abs(bandSize)
        if (index < 0) != (bandSize < 0):
            band_index = -band_index
        return (band_index * bandSize) == index

    @staticmethod
    def is_last_in_band(index: int, bandSize: int) -> bool:
        band_index = abs(index) // abs(bandSize)
        if (index < 0) != (bandSize < 0):
            band_index = -band_index
        return (band_index * bandSize + bandSize - 1) == index

    @staticmethod
    def override_inherited_cell_borders(cell: Cell, newCellPr: CellPr) -> None:
        from aspose.words_foss.model.tables.tableformattingexpander import TableFormattingExpander

        row = cell.parent_row

        # Directly specified table borders are backed up at this moment.
        table_pr = row.table_pr.sys_direct_attrs

        TableFormattingExpander.override_inherited_cell_border(
            table_pr[tableattr.BorderTop if row.is_first_row else tableattr.BorderHorizontal],
            newCellPr,
            cellattr.BorderTop,
        )
        TableFormattingExpander.override_inherited_cell_border(
            table_pr[tableattr.BorderBottom if row.is_last_row else tableattr.BorderHorizontal],
            newCellPr,
            cellattr.BorderBottom,
        )
        TableFormattingExpander.override_inherited_cell_border(
            table_pr[tableattr.BorderLeft if cell.is_first_cell else tableattr.BorderVertical],
            newCellPr,
            cellattr.BorderLeft,
        )
        TableFormattingExpander.override_inherited_cell_border(
            table_pr[tableattr.BorderRight if cell.is_last_cell else tableattr.BorderVertical],
            newCellPr,
            cellattr.BorderRight,
        )

    def visit_cell_end(self, cell: Cell) -> VisitorAction:
        self._TableFormattingExpander__cell_index += 1
        return VisitorAction.Continue

    def visit_cell_start(self, cell: Cell) -> VisitorAction:
        self._TableFormattingExpander__is_first_col = cell.is_first_cell
        self._TableFormattingExpander__is_last_col = cell.is_last_cell

        if self._TableFormattingExpander__is_apply_col_band:
            self._TableFormattingExpander__is_first_col_in_band = self.is_first_in_band(
                self.data_col_index, self._TableFormattingExpander__col_band_size
            )
            self._TableFormattingExpander__is_last_col_in_band = self.is_last_in_band(
                self.data_col_index, self._TableFormattingExpander__col_band_size
            )

        new_cell_pr = CellPr()

        # Whole table formatting.
        self._TableFormattingExpander__style_cell_pr.expand_to(new_cell_pr)

        # WORDSNET-28945 Override inherited cell borders by table borders.
        self.override_inherited_cell_borders(cell, new_cell_pr)

        # Conditional formatting.
        self._TableFormattingExpander__cell_pr_expander.expand(self, new_cell_pr)

        # Direct formatting.
        cell.cell_pr.expand_to(new_cell_pr)

        new_cell_pr.sys_direct_attrs = attrcollectionextension.clone(cell.cell_pr)
        self._TableFormattingExpander__affected_nodes.append(cell)

        cell.cell_pr = new_cell_pr
        return VisitorAction.Continue

    def visit_row_end(self, row: Row) -> VisitorAction:
        self._TableFormattingExpander__row_index += 1
        return VisitorAction.Continue

    def visit_row_start(self, row: Row) -> VisitorAction:
        # Table can have more than one heading row but they must be in continuous range.
        self._TableFormattingExpander__is_first_row = (
            not self._TableFormattingExpander__is_body_row_occurred
            and (bool(row.fetch_row_attr(tableattr.HeadingFormat)) or row.is_first_row)
        )
        self._TableFormattingExpander__is_last_row = row.is_last_row

        if not self.is_first_row:
            self._TableFormattingExpander__is_body_row_occurred = True

        if self._TableFormattingExpander__is_first_row:
            self._TableFormattingExpander__heading_row_count = self._TableFormattingExpander__row_index + 1

        if self._TableFormattingExpander__is_apply_row_band:
            self._TableFormattingExpander__is_first_row_in_band = self.is_first_in_band(
                self.data_row_index, self._TableFormattingExpander__row_band_size
            )
            self._TableFormattingExpander__is_last_row_in_band = self.is_last_in_band(
                self.data_row_index, self._TableFormattingExpander__row_band_size
            )

        self._TableFormattingExpander__cell_index = 0
        self._TableFormattingExpander__is_first_col = False
        self._TableFormattingExpander__is_last_col = False

        new_row_pr = TablePr()

        # Whole table formatting.
        self._TableFormattingExpander__style_table_pr.expand_to(new_row_pr)
        self._TableFormattingExpander__style_row_pr.expand_to(new_row_pr)

        # Conditional formatting.
        self._TableFormattingExpander__row_pr_expander.expand(self, new_row_pr)

        # It seems that this attribute is not inheritable.
        new_row_pr.remove(tableattr.Hidden)

        # Direct formatting.
        row.table_pr.expand_to(new_row_pr)

        new_row_pr.sys_direct_attrs = attrcollectionextension.clone(row.table_pr)
        self._TableFormattingExpander__affected_nodes.append(row)

        row.table_pr = new_row_pr
        return VisitorAction.Continue

    def visit_run(self, run: Run) -> VisitorAction:
        self.expand_run_pr(run)
        return VisitorAction.Continue

    def visit_table_start(self, table: Table) -> VisitorAction:
        self._TableFormattingExpander__heading_row_count = 1
        self._TableFormattingExpander__is_body_row_occurred = False

        # It could be a nested table, skip it because we just want to expand one table at a time.
        if table is not self._TableFormattingExpander__table:
            return VisitorAction.SkipThisNode

        # Use the first row to get the table formatting, because in the current model, the
        # table formatting is said to be "stored" in the first row.
        row = table.first_row
        if row is None:
            return VisitorAction.SkipThisNode

        # Expand table style properties that are for the whole table.
        # Use dynamic casting for safety because in invalid documents it might return a paragraph style for example.
        table_style = row.document.styles.fetch_by_istd(row.table_pr.istd, styleindex.TableNormal)
        if not isinstance(table_style, TableStyle):
            return VisitorAction.SkipThisNode

        self._TableFormattingExpander__style_table_pr = table_style.get_expanded_table_pr()
        self._TableFormattingExpander__style_row_pr = table_style.get_expanded_row_pr()
        self._TableFormattingExpander__style_cell_pr = table_style.get_expanded_cell_pr()
        self._TableFormattingExpander__style_para_pr = table_style.get_expanded_para_pr(ParaPrExpandFlags.Normal)
        self._TableFormattingExpander__style_run_pr = table_style.get_expanded_run_pr(RunPrExpandFlags.Normal)

        # Collect types of defined conditional styles.
        defined_override_types = []
        style = table_style
        while style is not None:
            for conditional_style in style.conditional_styles.defined_styles:
                if conditional_style.override_type not in defined_override_types:
                    defined_override_types.append(conditional_style.override_type)

            base_style = style.get_base_style()
            style = base_style if isinstance(base_style, TableStyle) else None

        # Build a hashtable of conditional formatting so we can find needed table style prs fast.
        from aspose.words_foss.model.tables.tableformattingexpander import TableFormattingExpander

        self._TableFormattingExpander__conditional_styles = [
            None
        ] * TableFormattingExpander._TableFormattingExpander__table_style_override_type_count
        for override_type in defined_override_types:
            self._TableFormattingExpander__conditional_styles[int(override_type)] = (
                table_style.get_expanded_conditional_style(override_type)
            )

        self._TableFormattingExpander__row_band_size = self._TableFormattingExpander__style_table_pr.style_row_band_size
        self._TableFormattingExpander__col_band_size = self._TableFormattingExpander__style_table_pr.style_col_band_size
        self._TableFormattingExpander__is_heading_row = row.is_heading_row and (
            self.get_conditional_style(TableStyleOverrideType.FirstRow) is not None
        )

        self.calc_parts_to_apply(row.table_pr.style_options)

        self._TableFormattingExpander__row_index = 0

        return VisitorAction.Continue
from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.saving.markdownexportashtml import MarkdownExportAsHtml
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.rw.markdown.cellblock import CellBlock
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tables.cellverticalalignment import CellVerticalAlignment
    from aspose.words_foss.model.saving.markdownemptyparagraphexportmode import MarkdownEmptyParagraphExportMode
    from aspose.words_foss.rw.markdown.writer.markdownparagraphwriter import MarkdownParagraphWriter
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.saving.tablecontentalignment import TableContentAlignment
    from aspose.words_foss.model.formatting import tableattr
else:
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    CellBlock = _lazy_import(globals(), 'CellBlock', 'aspose.words_foss.rw.markdown.cellblock', 'CellBlock')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    CellVerticalAlignment = _lazy_import(globals(), 'CellVerticalAlignment', 'aspose.words_foss.model.tables.cellverticalalignment', 'CellVerticalAlignment')
    MarkdownEmptyParagraphExportMode = _lazy_import(globals(), 'MarkdownEmptyParagraphExportMode', 'aspose.words_foss.model.saving.markdownemptyparagraphexportmode', 'MarkdownEmptyParagraphExportMode')
    MarkdownParagraphWriter = _lazy_import(globals(), 'MarkdownParagraphWriter', 'aspose.words_foss.rw.markdown.writer.markdownparagraphwriter', 'MarkdownParagraphWriter')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    TableContentAlignment = _lazy_import(globals(), 'TableContentAlignment', 'aspose.words_foss.model.saving.tablecontentalignment', 'TableContentAlignment')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cell import Cell
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.markdown.writer.markdownwriter import MarkdownWriter
    from aspose.words_foss.model.tables.row import Row
    from aspose.words_foss.model.tables.table import Table


class MarkdownTableWriter:
    __html_para_open: str = "<p>"
    __html_para_close: str = "</p>"

    def __init__(self, table: Table, writer: MarkdownWriter) -> None:
        self.__paragraphs: list[MarkdownParagraphWriter] = []
        self.__cols_count: int = -1
        self.__indent: str = ""
        self.__cur_cell: Cell | None = None
        self.__split_cell: Cell | None = None


        self.__writer: MarkdownWriter = writer
        self.__table: Table = table

    def add_paragraph(self, paragraphWriter: MarkdownParagraphWriter) -> None:
        self.__paragraphs.append(paragraphWriter)

    @property
    def builder(self) -> StringBuilder:
        return self.__writer.builder

    @property
    def cols_count(self) -> int:
        if self.__cols_count == -1:
            # First try to get from TableGrid.
            cols_widths = self.__table.table_pr[tableattr.Sys_TableGrid]
            if cols_widths is not None:
                self.__cols_count = cols_widths.count
            # Then try to get from First row cells.
            elif self.first_row is not None:
                self.__cols_count = self.first_row.cells.count

            if self.__cols_count < 0:
                self.__cols_count = 0

        return self.__cols_count

    @property
    def cur_cell(self) -> Cell:
        return self.first_row.first_cell if self.__cur_cell is None else self.__cur_cell

    @property
    def first_row(self) -> Row:
        return self.__table.first_row if self.__split_cell is None else self.__split_cell.parent_row

    def flush_paragraphs(self) -> None:
        for paragraph in self.__paragraphs:
            if (
                self.__writer.save_options.empty_paragraph_export_mode == MarkdownEmptyParagraphExportMode.None_
                and paragraph.is_empty
            ):
                continue

            # Write HTML paragraph opening element, if this is multi-paragraph cell.
            if len(self.__paragraphs) > 1:
                self.builder.append(self.__html_para_open)

            paragraph.write()

            # Write HTML paragraph closing element, if this is multi-paragraph cell.
            if len(self.__paragraphs) > 1:
                self.builder.append(self.__html_para_close)

        self.__paragraphs.clear()

    @staticmethod
    def get_horizontal_merged_cell_count(cell: Cell) -> int:
        result = 1

        # If the Sys_CellSpan attribute is set, we prefer to use it.
        if cell.cell_pr[cellattr.Sys_CellSpan] is not None:
            return int(cell.cell_pr[cellattr.Sys_CellSpan])

        cur_cell = cell.next_cell
        while cur_cell is not None and cur_cell.cell_pr.horizontal_merge == CellMerge.Previous:
            result += 1
            cur_cell = cur_cell.next_cell

        return result

    def get_paragraph_alignment(self, paragraph: Paragraph) -> ParagraphAlignment:
        align = self.__writer.save_options.table_content_alignment
        if align == TableContentAlignment.Left:
            return ParagraphAlignment.Left
        if align == TableContentAlignment.Center:
            return ParagraphAlignment.Center
        if align == TableContentAlignment.Right:
            return ParagraphAlignment.Right
        return paragraph.para_pr.alignment

    def get_vertical_align(self) -> str:
        if self.__cur_cell.cell_pr.vertical_alignment == CellVerticalAlignment.Center:
            return ""

        side = "top" if self.__cur_cell.cell_pr.vertical_alignment == CellVerticalAlignment.Top else "bottom"
        return ' valign="' + side + '"'

    @staticmethod
    def get_vertical_merged_cell_count(cell: Cell) -> int:
        result = 1
        col_index = cell.column_index

        row = cell.parent_row.next_row
        # WORDSNET-25335 Get rid of row.NextRow in clause to avoid null reference exception.
        while (
            row is not None
            and row.cells[col_index] is not None
            and row.cells[col_index].cell_pr.vertical_merge == CellMerge.Previous
        ):
            result += 1
            row = row.next_row

        return result

    @property
    def has_merged_cells(self) -> bool:
        for row in self.__table.rows:
            for cell in row.cells:
                if cell.cell_pr.is_merged_to_previous:
                    return True

        return False

    @property
    def html_syntax_required(self) -> bool:
        # WORDSNET-28289 Added a new flag into MarkdownExportAsHtml.
        if (
            self.__writer.save_options is not None
            and (self.__writer.save_options.export_as_html & MarkdownExportAsHtml.NonCompatibleTables) == 0
        ):
            return False

        # Markdown does not support nested table in Html syntax.
        has_nested_table = self.__table.get_child(NodeType.Table, 0, True) is not None

        return self.has_merged_cells and not has_nested_table

    @property
    def is_export_as_html(self) -> bool:
        return (
            self.__writer.save_options is not None
            and (self.__writer.save_options.export_as_html & MarkdownExportAsHtml.Tables) != 0
        )

    def on_cell_end(self, cell: Cell) -> None:
        # When this option is enabled, whole table is processed in 'OnTableStart()', so just exit.
        if self.is_export_as_html:
            return

        self.flush_paragraphs()
        if self.use_html_syntax and not cell.cell_pr.is_merged_to_previous:
            cell_tag = "th" if cell.parent_row is self.first_row else "td"
            self.builder.append_format("</{0}>", cell_tag)

    def on_cell_start(self, cell: Cell) -> None:
        # When this option is enabled, whole table is processed in 'OnTableStart()', so just exit.
        if self.is_export_as_html:
            return

        self.__cur_cell = cell

        if self.use_html_syntax:
            if cell.cell_pr.is_merged_to_previous:
                return

            cell_tag = "th" if cell.parent_row is self.first_row else "td"
            row_span = ""
            col_span = ""

            if (
                cell.cell_pr.horizontal_merge == CellMerge.First
                or cell.cell_pr[cellattr.Sys_CellSpan] is not None
            ):
                col_span = ' colspan="' + str(self.get_horizontal_merged_cell_count(cell)) + '"'
            if cell.cell_pr.vertical_merge == CellMerge.First:
                row_span = ' rowspan="' + str(self.get_vertical_merged_cell_count(cell)) + '"'

            self.builder.append(f"<{cell_tag}{col_span}{row_span}{self.get_vertical_align()}>")
        else:
            self.builder.append(CellBlock.SeparatorChar)

    def on_nested_table_end(self) -> None:
        # When this option is enabled, whole table is processed in 'OnTableStart()', so just exit.
        if self.is_export_as_html:
            return

        # Add one blank line after nested table.
        self.builder.append(self.paragraph_break)

        # Fill current row with empty cells to the split cell.
        cells_count_before = self.__split_cell.column_index + 1
        self.builder.append(CellBlock.SeparatorChar, cells_count_before)

        # Write collected paragraphs into the current cell.
        self.flush_paragraphs()

    def on_row_end(self, row: Row) -> None:
        # When this option is enabled, whole table is processed in 'OnTableStart()', so just exit.
        if self.is_export_as_html:
            return

        if self.use_html_syntax:
            self.builder.append("</tr>")
            self.builder.append(self.paragraph_break)
        else:
            # Close last cell.
            # WORDSNET-25339 Resilience when number of columns in table cannot be determined properly.
            self.builder.append(
                CellBlock.SeparatorChar,
                max(1, self.cols_count - self.cur_cell.column_index),
            )
            self.builder.append(self.paragraph_break)

            if row is self.first_row:
                self.write_delimiter_row(row)
                self.builder.append(self.paragraph_break)

    def on_row_start(self, row: Row) -> None:
        # When this option is enabled, whole table is processed in 'OnTableStart()', so just exit.
        if self.is_export_as_html:
            return

        # WORDSNET-26757 Add left indent to the table if it falls into a list.
        self.builder.append(self.__indent)

        if self.use_html_syntax:
            self.builder.append("<tr>")

    def on_table_end(self) -> None:
        # When this option is enabled, whole table is processed in 'OnTableStart()', so just exit.
        if self.is_export_as_html:
            return

        if self.use_html_syntax:
            self.builder.append("</table>")
            self.builder.append(self.paragraph_break)

    def on_table_start(self) -> None:
        # WORDSNET-27382 Handle a new implemented option.
        if self.is_export_as_html:
            table_as_raw_html = self.__table.to_string(self.__writer.RawHtmlSaveOptions)
            self.builder.append(table_as_raw_html)
            self.builder.append_line()
            return

        # Add one blank line before the table.
        if not self.__table.is_first_child:
            # WORDSNET-26064 We have allowed blank paragraphs in Document,
            # and they are natural separators in Markdown. So, no need to
            # add another one blank line if it has been existed there already.
            prev_para = self.__table.previous_sibling
            if isinstance(prev_para, Paragraph) and prev_para.has_child_nodes:
                self.builder.append(self.paragraph_break)

        if self.use_html_syntax:
            self.builder.append("<table>")

        # WORDSNET-26757 Allow table to fall under a previous list item,
        # if it has the same left indent as this list item and thus make
        # appropriate left indent for the table.
        list_item_source = MarkdownParagraphWriter.get_list_item_source(self.__table)
        list_item_source_writer = self.__writer.get_paragraph_writer_by_node(list_item_source)
        if list_item_source_writer is not None:
            indent_length = 0
            for list_label in list_item_source_writer.list_labels:
                if list_label is not None:
                    indent_length += len(list_label.encode("utf-16-le", "surrogatepass")) // 2
            self.__indent = " " * indent_length

    @property
    def paragraph_break(self) -> str:
        return self.__writer.save_options.paragraph_break

    def start_nested_table(self, table: Table) -> MarkdownTableWriter:
        # When this option is enabled, nested tables are processed in 'OnTableStart()' of parent table.
        if not self.is_export_as_html:
            # Write collected paragraphs into current cell.
            self.flush_paragraphs()

            # Fill with empty cells to the end and finish split row.
            # WORDSNET-25339 Resilience when number of columns in table cannot be determined properly.
            self.builder.append(
                CellBlock.SeparatorChar,
                max(0, self.cols_count - self.cur_cell.column_index),
            )
            self.builder.append(self.paragraph_break)

            # Write delimiter row for split part of the table, if it is not written yet.
            if self.cur_cell.parent_row is self.first_row:
                self.write_delimiter_row(self.first_row)
                self.builder.append(self.paragraph_break)

            # Add one blank line before nested table.
            self.builder.append(self.paragraph_break)

            # Remember cell where nested table is inserted.
            self.__split_cell = self.cur_cell

        return MarkdownTableWriter(table, self.__writer)

    @property
    def use_html_syntax(self) -> bool:
        return self.__writer.use_html_syntax

    def write_delimiter_row(self, row: Row) -> None:
        # WORDSNET-26757 Add left indent to the table if it falls into a list.
        self.builder.append(self.__indent)

        self.builder.append(CellBlock.SeparatorChar)

        # WORDSNET-25339 Loop through the all columns of table
        # instead of all cells of the current row.
        i = 0
        while i < self.cols_count:
            # It is not necessary, but lets add one indentation space for better looking.
            self.builder.append(" ")

            # WORDSNET-20425 New option is introduced to control over alignment of the tables content.
            alignment = ParagraphAlignment.Left
            if i < row.cells.count and row.cells[i].first_paragraph is not None:
                alignment = self.get_paragraph_alignment(row.cells[i].first_paragraph)

            if alignment == ParagraphAlignment.Left or alignment == ParagraphAlignment.Center:
                self.builder.append(CellBlock.AlignmentChar)

            self.builder.append(CellBlock.ContentChar)

            if alignment == ParagraphAlignment.Right or alignment == ParagraphAlignment.Center:
                self.builder.append(CellBlock.AlignmentChar)

            # It is not necessary, but lets add one indentation space for better looking.
            self.builder.append(" ")
            self.builder.append(CellBlock.SeparatorChar)

            i += 1
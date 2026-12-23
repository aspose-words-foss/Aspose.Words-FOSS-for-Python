from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.foundation.collections import stackextension
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.tables.rowformat import RowFormat
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    RowFormat = _lazy_import(globals(), 'RowFormat', 'aspose.words_foss.model.tables.rowformat', 'RowFormat')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.row import Row
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.tables.table import Table
    from aspose.words_foss.model.document.tablebuilder import TableBuilder


class DocumentBuilder_partial_part_1:
    @property
    def cur_table_builder(self) -> "TableBuilder":
        return stackextension.top(self._DocumentBuilder__table_builders)

    def end_row(self) -> "Row":
        if self.cur_table_builder is None:
            raise InvalidOperationException("Cannot end a row while not building a table.")

        row = self.cur_table_builder.end_row()

        # WORDSNET-13772 Update row hidden attribute to get unified behavior.
        if self._DocumentBuilder__font is not None and self._DocumentBuilder__font.hidden:
            row.table_pr.hidden = True

        return row

    def end_table(self) -> "Table":
        if self.cur_table_builder is None:
            raise InvalidOperationException("Cannot end a table while not building a table.")

        table = self.cur_table_builder.end_table()
        self._DocumentBuilder__table_builders.pop()

        return table

    def get_run_pr_copy(self) -> "RunPr":
        return attrcollectionextension.clone(self._DocumentBuilder__run_pr)

    def insert_style_separator(self) -> None:
        from aspose.words_foss.model.document.styleseparatorinserter import StyleSeparatorInserter

        StyleSeparatorInserter.insert_style_separator(self)

    def pop_run_pr(self) -> None:
        if len(self.run_pr_stack) > 0:
            # Don't request need cloning of these attrs since they are not connected to the model.
            self.set_font(self.run_pr_stack.pop(), False)

    def push_run_pr(self) -> None:
        self.run_pr_stack.append(self.get_run_pr_copy())

    @property
    def row_format(self) -> RowFormat:
        if self._DocumentBuilder__row_format is None:
            self._DocumentBuilder__row_format = RowFormat(self)
        return self._DocumentBuilder__row_format

    @property
    def run_pr_stack(self) -> "list[RunPr]":
        if self._DocumentBuilder__run_pr_stack is None:
            self._DocumentBuilder__run_pr_stack = []
        return self._DocumentBuilder__run_pr_stack

    def start_table(self) -> "Table":
        from aspose.words_foss.model.document.tablebuilder import TableBuilder

        self._DocumentBuilder__table_builders.append(
            TableBuilder(
                self,
                self._DocumentBuilder__document_builder_options.context_table_formatting,
            )
        )
        return self.cur_table_builder.start_table()
from __future__ import annotations
from typing import overload

from aspose.foundation.base.language import Language
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.text.run import Run
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.foundation.base import argumentutil
    from aspose.foundation.bidi.bidiparagraph import BidiParagraph
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.tables.cellformat import CellFormat
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.validation.complexscriptrunupdater import ComplexScriptRunUpdater
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.document.importformatoptions import ImportFormatOptions
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.document.tablestate import TableState
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    BidiParagraph = _lazy_import(globals(), 'BidiParagraph', 'aspose.foundation.bidi.bidiparagraph', 'BidiParagraph')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    CellFormat = _lazy_import(globals(), 'CellFormat', 'aspose.words_foss.model.tables.cellformat', 'CellFormat')
    ComplexScriptRunUpdater = _lazy_import(globals(), 'ComplexScriptRunUpdater', 'aspose.words_foss.model.validation.complexscriptrunupdater', 'ComplexScriptRunUpdater')
    ImportFormatOptions = _lazy_import(globals(), 'ImportFormatOptions', 'aspose.words_foss.model.document.importformatoptions', 'ImportFormatOptions')
    TableState = _lazy_import(globals(), 'TableState', 'aspose.words_foss.model.document.tablestate', 'TableState')


class DocumentBuilder_partial_part_5:
    @property
    def cell_format(self) -> CellFormat:
        if self._DocumentBuilder__cell_format is None:
            self._DocumentBuilder__cell_format = CellFormat(self)
        return self._DocumentBuilder__cell_format

    @property
    def cell_pr(self) -> CellPr:
        # We are not started any cell yet. Hence we can't change formatting of cells and we get it from the builder.
        if self.cur_table_builder is not None and self.cur_table_builder.table_state != TableState.InCell:
            return self._DocumentBuilder__cell_pr
        # We have started a cell.
        # If we are inside of any cell it means we should work with cell formatting of its table.
        if self.current_paragraph is not None and self.current_paragraph.is_in_cell:
            return self.current_paragraph.parent_cell.cell_pr

        return self._DocumentBuilder__cell_pr

    def clear_row_attrs(self) -> None:
        self.table_pr.clear_row_attrs()

    @property
    def current_cell(self) -> Cell:
        if self.current_paragraph is None:
            return None

        return self.current_paragraph.parent_cell

    def fetch_cell_attr(self, key: int) -> object:
        return self.cell_pr.fetch_attr(key)

    def fetch_inherited_cell_attr(self, key: int) -> object:
        return self.cell_pr.fetch_inherited_attr(key)

    def fetch_inherited_row_attr(self, key: int) -> object:
        return self.table_pr.fetch_inherited_attr(key)

    def fetch_row_attr(self, key: int) -> object:
        return self.table_pr.fetch_attr(key)

    def get_cell_pr_copy(self) -> CellPr:
        return attrcollectionextension.clone(self.cell_pr)

    def get_direct_cell_attr(self, key: int) -> object:
        return self.cell_pr.get_direct_attr(key)

    def get_direct_row_attr(self, key: int) -> object:
        return self.table_pr.get_direct_attr(key)

    def get_table_pr_copy(self) -> TablePr:
        return attrcollectionextension.clone(self.table_pr)

    def insert_before_cur_para(self, node: Node) -> None:
        self.current_paragraph.insert_previous(node)

    def insert_bidi_aware_run(self, text: str) -> None:
        if self.is_need_bidi_explicitly(text):
            # We are not using BidiParagraph.BidiRuns here, because this performs compatibility text normalization
            # which replaces some special characters. As we prepare the text for output to a document and not
            # to a screen, we are using BidiParagraph.GetBidiRunsInMsWordOrder(), which allows to specify canonical
            # normalization for the text in Unicode BiDi algorithm explicitly and therefore leaves characters unchanged.
            bidi_paragraph = BidiParagraph(text, 1 if self.paragraph_format.bidi else 0, None)
            for bidi_run in bidi_paragraph.get_bidi_runs_in_ms_word_order(self.paragraph_format.bidi):
                new_bidi = AttrBoolEx.from_bool(bidi_run.rtl)

                run_pr = self.get_run_pr_copy()
                run_pr.set_attr(fontattr.Bidi, new_bidi)

                # WORDSNET-13550 We have to set bidi locale to 'he-IL' on RTL runs containing numbers with any of
                # the following number separator characters: '+', '-', and '/'.
                if bidi_run.requires_hebrew_locale_bi:
                    run_pr.locale_id_bi = int(Language.HebrewIsrael)

                new_run_node = Run(self._DocumentBuilder__doc, bidi_run.text, run_pr)
                self.insert_node(new_run_node)
                ComplexScriptRunUpdater.do_process(new_run_node)
        else:
            self.insert_run(text)

    def insert_cell(self) -> Cell:
        self.ensure_current_run_is_split_by_char_offset()

        # Calling StartTable is implicit for the first level table.
        if self.cur_table_builder is None:
            self.start_table()

        # User never gets to call StartRow, we always do it.
        if self.cur_table_builder.table_state == TableState.InTable:
            self.cur_table_builder.start_row()

        # User never gets to call EndCell, we always do it.
        if self.cur_table_builder.table_state == TableState.InCell:
            self.cur_table_builder.end_cell()

        return self.cur_table_builder.start_cell()

    @overload
    def insert_document(self, srcDoc: Document, importFormatMode: ImportFormatMode, /) -> Node: ...
    @overload
    def insert_document(self, srcDoc: Document, importFormatMode: ImportFormatMode, importFormatOptions: ImportFormatOptions, /) -> Node: ...
    def insert_document(self, srcDoc: Document, importFormatMode: ImportFormatMode, importFormatOptions: ImportFormatOptions = ..., /) -> Node:
        if importFormatOptions is ...:
            importFormatOptions = ImportFormatOptions()
        argumentutil.check_not_null(importFormatOptions, "ImportFormatOptions")
        self.ensure_current_run_is_split_by_char_offset()
        from aspose.words_foss.model.document.documentinserter import DocumentInserter
        return DocumentInserter.insert_document(self, srcDoc, importFormatMode, importFormatOptions)

    def insert_document_inline(self, srcDoc: Document, importFormatMode: ImportFormatMode, importFormatOptions: ImportFormatOptions) -> Node:
        argumentutil.check_not_null(importFormatOptions, "ImportFormatOptions")
        self.ensure_current_run_is_split_by_char_offset()

        importFormatOptions.inline_mode = True
        from aspose.words_foss.model.document.documentinserter import DocumentInserter
        node = DocumentInserter.insert_document(self, srcDoc, importFormatMode, importFormatOptions)
        importFormatOptions.inline_mode = False

        return node

    def insert_node(self, node: Node) -> None:
        self.ensure_current_run_is_split_by_char_offset()

        # This is a hangover from the previous version where we end tables implicitly
        # whenever user starts inserting text after end of a table row.
        if self.cur_table_builder is not None and self.cur_table_builder.table_state == TableState.InTable:
            self.end_table()

        if self.is_at_end_of_paragraph:
            self.current_paragraph.append_child(node)
        elif self.is_at_end_of_structured_document_tag:
            self.current_structured_document_tag.append_child(node)
        else:
            self.cursor.insert_previous(node)

    def insert_run(self, text: str) -> Run:
        new_run_node = Run(self._DocumentBuilder__doc, text, self.get_run_pr_copy())
        self.insert_node(new_run_node)
        ComplexScriptRunUpdater.do_process(new_run_node)

        return new_run_node

    def save_cur_cell_formatting(self) -> None:
        current_cell = self.current_cell
        if current_cell is not None:
            curr_cell_pr = current_cell.cell_pr
            self._DocumentBuilder__cell_pr = attrcollectionextension.clone(curr_cell_pr)
            # Clone() removes inherited complex attributes,
            # such as borders, so let's copy them explicitly.
            curr_cell_pr.copy_borders_to(self._DocumentBuilder__cell_pr)

    def set_cell_attr(self, key: int, value: object) -> None:
        # Border is complex attribute. We should explicitly set its parent because DocumentBuilder
        # can have various cellPr source depending on where is builder's Cursor at the moment.
        border = value if isinstance(value, Border) else None
        if border is not None:
            current_cell = self.current_cell
            cell_format = current_cell.cell_format if current_cell is not None else self.cell_format
            border.set_parent(cell_format)

        self.cell_pr.set_attr(key, value)

    def set_row_attr(self, key: int, value: object) -> None:
        self.table_pr.set_attr(key, value)

    @property
    def table_pr(self) -> TablePr:
        # We are not started any row yet. Hence we can't change formatting of rows and we get it from the builder.
        if self.cur_table_builder is not None and self.cur_table_builder.table_state == TableState.InTable:
            return self._DocumentBuilder__table_pr
        # We have started a row.
        # If we are inside of any cell it means we should work with row formatting of its table.
        if self.current_paragraph is not None and self.current_paragraph.is_in_cell:
            return self.current_paragraph.parent_row.table_pr

        return self._DocumentBuilder__table_pr


from inspect import getattr_static as _static

DocumentBuilder_partial_part_5.insert_document = _api.keywords(_static(DocumentBuilder_partial_part_5, 'insert_document'), False, [['srcDoc', 'importFormatMode'], ['srcDoc', 'importFormatMode', 'importFormatOptions']])
DocumentBuilder_partial_part_5.insert_document_inline = _api.keywords(_static(DocumentBuilder_partial_part_5, 'insert_document_inline'), False, [['srcDoc', 'importFormatMode', 'importFormatOptions']])

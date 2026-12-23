from __future__ import annotations

from typing import TypeVar, overload

from aspose.words_foss.model.formatting import fontattr
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.fields.format.resultformat.mergeformat.resultenumerator import ResultEnumerator
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import revisionattr
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.format.resultformat.mergeformat.oldresultenumerator import OldResultEnumerator
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    OldResultEnumerator = _lazy_import(globals(), 'OldResultEnumerator', 'aspose.words_foss.model.fields.format.resultformat.mergeformat.oldresultenumerator', 'OldResultEnumerator')

T = TypeVar("T")


class NewResultEnumerator(ResultEnumerator):
    __run_pr_keys_to_ignore_in_comparison: list[int] = [
        fontattr.RsidRPr,
        fontattr.RsidR,
        fontattr.Bidi,
    ]

    def __init__(self, resultNodes: list[Node], startParagraph: Paragraph, endParagraph: Paragraph, oldResultEnumerator: OldResultEnumerator) -> None:
        self.__current_token_builder: StringBuilder = StringBuilder()
        self.__next_token_builder: StringBuilder = StringBuilder()
        self.__last_inserted_run_text_builder: StringBuilder = StringBuilder()
        self.__runs_to_remove: list[Run] = []
        self.__is_processing_locked: bool = False
        self.__last_inserted_run: Run = None
        self.__run_to_edit: Run = None
        self.__next_run_to_edit: Run = None
        super().__init__(resultNodes, startParagraph)
        self.__end_paragraph: Paragraph = endParagraph
        self.__old_result_enumerator: OldResultEnumerator = oldResultEnumerator

    def apply_next(self) -> None:
        if self.__is_processing_locked:
            return

        self.apply_next_run_to_edit(self.__next_run_to_edit)
        self.__next_run_to_edit = None

        self.clear_current_text()
        builder = self.__current_token_builder
        self.__current_token_builder = self.__next_token_builder
        self.__next_token_builder = builder

    def apply_next_run_to_edit(self, nextRunToEdit: Run) -> bool:
        if self.__run_to_edit is nextRunToEdit:
            return False

        if self.__run_to_edit is not None:
            self.__runs_to_remove.append(self.__run_to_edit)

        # Reference equality check is enough for RunPr.Bidi as AttrBoolEx is multiton.
        if (self.__run_to_edit is not None and nextRunToEdit is not None
                and (self.__run_to_edit.run_pr.bidi is not nextRunToEdit.run_pr.bidi
                     or NewResultEnumerator.are_nodes_belong_to_different_std_containers(self.__run_to_edit, nextRunToEdit))):
            # Insert current text if its BIDI direction was changed.
            self.insert_current_text(self.__old_result_enumerator.run_pr, True)

        self.__run_to_edit = nextRunToEdit
        return True

    @staticmethod
    def are_nodes_belong_to_different_std_containers(x: Node, y: Node) -> bool:
        return (x.parent_node is not y.parent_node) and (
            (x.parent_node.node_type == NodeType.StructuredDocumentTag)
            or (y.parent_node.node_type == NodeType.StructuredDocumentTag))

    def clear_current_text(self) -> None:
        self.__current_token_builder.length = 0

    @overload
    @staticmethod
    def clone_attr_collection_revisions_aware(source: T, /) -> T: ...
    @overload
    @staticmethod
    def clone_attr_collection_revisions_aware(source: T, trimRevisions: bool, /) -> T: ...
    @staticmethod
    def clone_attr_collection_revisions_aware(source: T, trimRevisions: bool = ..., /) -> T:
        if trimRevisions is ...:
            return NewResultEnumerator.clone_attr_collection_revisions_aware(source, True)

        result = attrcollectionextension.clone(source)

        if trimRevisions:
            # WORDSNET-18892 Trim result nodes revisions.
            result.remove(revisionattr.DeleteRevision)
            result.remove(revisionattr.InsertRevision)
            result.accept_format_revision()

        return result

    def finalize_last_inserted_run(self) -> None:
        if self.__last_inserted_run is None:
            return

        self.__last_inserted_run.text = self.__last_inserted_run_text_builder.to_string()
        self.__last_inserted_run_text_builder.length = 0

    def finalize_processing(self) -> None:
        # If we are in the middle of the run, cut its text, otherwise remove edited run.
        if not self.apply_next_run_to_edit(self.__next_run_to_edit):
            self.finalize_run_to_edit()

        self.__run_to_edit = None
        self.__next_run_to_edit = None

        self.finalize_last_inserted_run()
        self.__last_inserted_run = None

        self.clear_current_text()
        self.__next_token_builder.length = 0

    def finalize_run_to_edit(self) -> None:
        if self.__run_to_edit is None:
            return

        text = self.__run_to_edit.text
        self.__run_to_edit.text = text[self.next_text_position:]

    def initialize_processing(self) -> None:
        if self.is_next_node_run:
            self.on_next_char_core(self.next_run.text[self.next_text_position])

    def insert_current_text(self, runPr: RunPr, forceFinalize: bool) -> None:
        if (self.__last_inserted_run is None
                or not self.__last_inserted_run.run_pr.equals(runPr, NewResultEnumerator.__run_pr_keys_to_ignore_in_comparison)
                or NewResultEnumerator.are_nodes_belong_to_different_std_containers(self.__last_inserted_run, self.__run_to_edit)):
            # If current formatting is changed then last inserted run must be finalized.
            self.finalize_last_inserted_run()

            if self.__current_token_builder.length == 0:
                self.__last_inserted_run = None
                # Last inserted run is finalized and text to insert is empty, so there's nothing left to do.
                return

            self.__last_inserted_run = Run(
                self.__run_to_edit.document,
                "",
                NewResultEnumerator.merge_run_pr(runPr, self.__run_to_edit.run_pr))
            self.__run_to_edit.insert_previous(self.__last_inserted_run)

            # WORDSNET-16372 Apply old formatting to STD container.
            if self.__run_to_edit.parent_node.node_type == NodeType.StructuredDocumentTag:
                std = self.__run_to_edit.parent_node
                std.contents_run_pr = NewResultEnumerator.merge_run_pr(runPr, std.contents_run_pr)

        if self.__current_token_builder.length != 0:
            self.__last_inserted_run_text_builder.append(self.__current_token_builder)
            self.clear_current_text()

        if forceFinalize or self.is_next_node_paragraph:
            # Force finalization of last inserted run in case when paragraph break is met,
            # as run can not cross parapraph borders or in case when it need to be forced.
            self.finalize_last_inserted_run()
            self.__last_inserted_run = None

    @property
    def is_suspended(self) -> bool:
        return False

    def lock_processing(self) -> None:
        if self.__is_processing_locked:
            return

        self.finalize_processing()
        self.__is_processing_locked = True

    @staticmethod
    def merge_cell(newResultCell: Cell, oldResultCell: Cell) -> None:
        newResultCell.cell_pr = NewResultEnumerator.clone_attr_collection_revisions_aware(oldResultCell.cell_pr)

        newResultNodes = NodeRange(newResultCell.first_paragraph, newResultCell.last_paragraph)

        oldResultEnumerator = OldResultEnumerator(
            NodeRange(oldResultCell.first_paragraph, oldResultCell.last_paragraph),
            oldResultCell.first_paragraph)

        NewResultEnumerator.merge_format(
            newResultNodes,
            newResultCell.first_paragraph,
            newResultCell.last_paragraph,
            oldResultEnumerator,
            oldResultCell.last_paragraph if newResultCell.first_paragraph is not newResultCell.last_paragraph else None)

    @overload
    @staticmethod
    def merge_format(resultNodes: list[Node], startParagraph: Paragraph, endParagraph: Paragraph, oldResultEnumerator: OldResultEnumerator, oldEndParagraph: Paragraph, /) -> None: ...
    @overload
    @staticmethod
    def merge_format(self, oldEndParagraph: Paragraph, /) -> None: ...
    @staticmethod
    def merge_format(resultNodes: list[Node] | Paragraph, startParagraph: Paragraph = ..., endParagraph: Paragraph = ..., oldResultEnumerator: OldResultEnumerator = ..., oldEndParagraph: Paragraph = ..., /) -> None:
        new_result_enumerator = NewResultEnumerator(resultNodes, startParagraph, endParagraph, oldResultEnumerator)
        new_result_enumerator.__merge_format_instance(oldEndParagraph)

    def __merge_format_instance(self, oldEndParagraph: Paragraph) -> None:
        # mOldResultEnumerator must be moved first we to have an opportunity to use its RunPr property
        # while moving current enumerator.
        while self.move_results_next():
            if self.is_current_token_paragraph_break:
                old_result_paragraph = (
                    self.__old_result_enumerator.last_paragraph
                    if self.__old_result_enumerator.is_current_token_paragraph_break
                    else self.__old_result_enumerator.current_paragraph)

                self.set_last_paragraph_pr(old_result_paragraph)

                # New result paragraph is reached. Unlock processing if it has been locked previously.
                self.unlock_processing()
                self.__old_result_enumerator.unsuspend()
            elif self.is_current_token_table:
                NewResultEnumerator.merge_tables(self.current_table, self.__old_result_enumerator.current_table)
            elif not self.__is_processing_locked:
                self.insert_current_text(self.__old_result_enumerator.run_pr, False)

                if self.__old_result_enumerator.is_current_token_paragraph_break:
                    # Old result paragraph is reached while new is not.
                    # Lock processing until new result paragraph is reached too.
                    self.lock_processing()
                    self.__old_result_enumerator.suspend()

        self.finalize_processing()
        self.remove_runs()

        # It seems like new result end paragraph formatting is always equal to old result end paragraph's one.
        if oldEndParagraph is not None:
            NewResultEnumerator.set_para_pr(
                self.__end_paragraph,
                oldEndParagraph.para_pr,
                oldEndParagraph.paragraph_break_run_pr)

        # If old result has paragraphs less than new one then new result current paragraph properties must be set.
        if (self.current_paragraph is not None
                and self.current_paragraph is not self.__end_paragraph
                and self.__old_result_enumerator.current_paragraph is not None):
            NewResultEnumerator.set_para_pr(
                self.current_paragraph,
                self.__old_result_enumerator.current_paragraph.para_pr,
                None)

    @staticmethod
    def merge_row(newResultRow: Row, oldResultRow: Row) -> None:
        newResultRow.table_pr = NewResultEnumerator.clone_attr_collection_revisions_aware(oldResultRow.table_pr)

        newResultCells = newResultRow.cells.get_node_enumerator()
        oldResultCells = oldResultRow.cells.get_node_enumerator()

        while newResultCells.move_next() and oldResultCells.move_next():
            newResultCell = newResultCells.current
            oldResultCell = oldResultCells.current

            NewResultEnumerator.merge_cell(newResultCell, oldResultCell)

    @overload
    @staticmethod
    def merge_run_pr(oldRunPr: RunPr, newRunPr: RunPr, /) -> RunPr: ...
    @overload
    @staticmethod
    def merge_run_pr(oldRunPr: RunPr, newRunPr: RunPr, trimRevisions: bool, /) -> RunPr: ...
    @staticmethod
    def merge_run_pr(oldRunPr: RunPr, newRunPr: RunPr, trimRevisions: bool = ..., /) -> RunPr:
        if trimRevisions is ...:
            return NewResultEnumerator.merge_run_pr(oldRunPr, newRunPr, True)

        mergedRunPr = NewResultEnumerator.clone_attr_collection_revisions_aware(oldRunPr, trimRevisions)
        newRunPr.mirror_to(mergedRunPr, fontattr.Bidi)
        return mergedRunPr

    @staticmethod
    def merge_tables(newResultTable: Table, oldResultTable: Table) -> None:
        newResultTable.table_pr.clear()
        NewResultEnumerator.clone_attr_collection_revisions_aware(oldResultTable.table_pr).copy_to(newResultTable.table_pr)

        oldResultRows = oldResultTable.rows.get_node_enumerator()
        oldResultRow = None

        for newResultRow in newResultTable.rows:
            if oldResultRows.move_next():
                oldResultRow = oldResultRows.current
            elif oldResultRow is None:
                return

            NewResultEnumerator.merge_row(newResultRow, oldResultRow)

    def move_results_next(self) -> bool:
        if not self.__old_result_enumerator.move_next():
            return False

        if not self.move_next():
            return False

        if not self.__old_result_enumerator.is_current_token_table and not self.is_current_token_table:
            return True

        paragraph = self.__old_result_enumerator.last_paragraph
        if paragraph is None:
            paragraph = self.__old_result_enumerator.current_paragraph
        self.set_last_paragraph_pr(paragraph)

        self.lock_processing()

        return (NewResultEnumerator.move_to_table(self.__old_result_enumerator)
                and NewResultEnumerator.move_to_table(self))

    @staticmethod
    def move_to_table(enumerator: ResultEnumerator) -> bool:
        # WORDSNET-19826 If the enumerator is suspended, there's no point in MoveNext() because it causes infinite loop.
        if enumerator.is_suspended:
            return enumerator.is_current_token_table

        while not enumerator.is_current_token_table:
            if not enumerator.move_next():
                return False

        return True

    def on_char(self, c: str) -> None:
        if self.__is_processing_locked:
            return

        self.apply_next_run_to_edit(self.next_run)
        # Character must be appended after next run to edit to be applied for the case of BIDI text direction change.
        self.__current_token_builder.append(c)

    def on_field_result_boundary(self) -> None:
        if self.__is_processing_locked:
            return

        # Due to the certain circumstances sometimes a field result contains not only nested field results
        # but the whole fields instead. To avoid these fields' updating collisions, we need to separate
        # the results of every of those fields in the individual runs, even if the formatting before, inside
        # and after the corresponding field result is the same.
        self.insert_current_text(self.__old_result_enumerator.run_pr, True)

    def on_next_char(self, c: str) -> None:
        if self.__is_processing_locked:
            return

        self.on_next_char_core(c)

    def on_next_char_core(self, c: str) -> None:
        self.__next_token_builder.append(c)
        self.__next_run_to_edit = self.next_run

    def remove_runs(self) -> None:
        for run in self.__runs_to_remove:
            run.remove()

    def set_last_paragraph_pr(self, oldResultParagraph: Paragraph) -> None:
        if self.last_paragraph is None:
            return

        NewResultEnumerator.set_para_pr(
            self.last_paragraph,
            oldResultParagraph.para_pr if oldResultParagraph is not None else None,
            self.__old_result_enumerator.run_pr)

    @staticmethod
    def set_para_pr(paragraph: Paragraph, paraPr: ParaPr, runPr: RunPr) -> None:
        if paraPr is not None:
            paragraph.para_pr = NewResultEnumerator.clone_attr_collection_revisions_aware(paraPr, False)

        if runPr is not None:
            paragraph.paragraph_break_run_pr = NewResultEnumerator.merge_run_pr(
                runPr, paragraph.paragraph_break_run_pr, False)

    def unlock_processing(self) -> None:
        if not self.__is_processing_locked:
            return

        self.initialize_processing()
        self.__is_processing_locked = False
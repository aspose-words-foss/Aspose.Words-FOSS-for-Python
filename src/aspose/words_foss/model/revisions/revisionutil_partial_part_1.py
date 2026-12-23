from __future__ import annotations
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.revisions.imovetrackablenode import IMoveTrackableNode
    from aspose.words_foss.model.revisions.moverevision.moverangerevisionhelper import MoveRangeRevisionHelper
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.revisions.revision import Revision
    from aspose.words_foss.model.revisions.revisionhandlingcontext import RevisionHandlingContext
    from aspose.words_foss.model.revisions.revisiontype import RevisionType
else:
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    IMoveTrackableNode = _lazy_import(globals(), 'IMoveTrackableNode', 'aspose.words_foss.model.revisions.imovetrackablenode', 'IMoveTrackableNode')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    RevisionType = _lazy_import(globals(), 'RevisionType', 'aspose.words_foss.model.revisions.revisiontype', 'RevisionType')


def check_cell_revision(cell: Cell, allRevisions: list[Revision], revisionType: RevisionType) -> bool:
    if allRevisions is None:
        return False

    for revision in allRevisions:
        if revision.revision_type != revisionType:
            continue

        if revision.parent_node is None:
            continue

        if cell.last_paragraph is not revision.parent_node:
            continue

        return True

    return False


def delayed_delete_cells(deletedCells: list[Node]) -> None:
    for cell in deletedCells:
        delete_node(cell)

    deletedCells.clear()


def delayed_delete_inlines(deletedInlines: list[Node], context: RevisionHandlingContext) -> None:
    for inline_node in deletedInlines:
        delete_inline(inline_node, context)

    deletedInlines.clear()


def delayed_delete_paras(deletedParas: list[Node], context: RevisionHandlingContext, deferredDeletionParagraphs: list[Node]) -> None:
    pending_paragraph = None
    for node in deletedParas:
        para = node
        if not delete_revised_paragraph(para, context, deferredDeletionParagraphs):
            pending_paragraph = para
            continue

        if pending_paragraph is not None:
            if delete_revised_paragraph(pending_paragraph, context, deferredDeletionParagraphs):
                pending_paragraph = None

    deletedParas.clear()


def delayed_delete_rows(deletedRows: list[Node]) -> None:
    for row in deletedRows:
        delete_node(row)

    deletedRows.clear()


def delayed_delete_sdts(deletedSdts: list[Node]) -> None:
    for sdt in deletedSdts:
        delete_sdt(sdt)

    deletedSdts.clear()


def delete_inline(inline: Node, context: RevisionHandlingContext) -> None:
    parent = inline.parent_node

    # Remove deleted/moved node.
    inline.remove()

    # WORDSNET-9525 If the content of a smart tag has been deleted, the smart tag is deleted too.
    if parent.node_type == NodeType.SmartTag or parent.node_type == NodeType.Comment:
        remove_empty_parent(parent, parent.node_type, context)


def delete_last_para_from_cell(para: Paragraph, context: RevisionHandlingContext) -> None:
    cell = para.parent_cell
    row = cell.parent_row
    table = row.parent_table

    cell.remove()

    if not row.is_removed:
        # AllRevisions was passed only on acceptance of all revisions, keep the old behaviour for now.
        revisions = context.all_revisions if context.is_acceptance else None
        if is_row_empty(row, revisions):
            row.remove()

    if table is not None and table.first_row is None:
        table.remove()


def delete_node(node: Node) -> None:
    if node.parent_node is not None:
        node.remove()


def delete_revised_paragraph(para: Paragraph, context: RevisionHandlingContext, deferredDeletionParagraphs: list[Node]) -> bool:
    from aspose.words_foss.model.revisions import revisionutil

    if para.is_end_of_cell:
        delete_last_para_from_cell(para, context)
        return True

    if para.is_end_of_section:
        revisionutil.delete_last_para_from_section(para, context)
        return True

    return revisionutil.delete_paragraph_core(para, context, deferredDeletionParagraphs)


def delete_sdt(sdt: StructuredDocumentTag) -> None:
    # IN. MS Word does not update content when it accepts deleted SDTs.
    sdt.remove_self_only(False)


def get_deepest_first_child(node: Node) -> Node:
    while node.is_composite and node.has_child_nodes:
        node = node.first_child
    return node


def get_next_node_of_move_range(node: Node, helper: MoveRangeRevisionHelper) -> Node:
    # WORDSNET-18520 Do not search inside empty MoveRange.
    if helper.range.is_empty:
        return None

    if not nodeutil.is_ancestor_or_self(helper.end_node, node) and node.next_sibling is not None:
        return get_deepest_first_child(node.next_sibling)

    parent_node = node.parent_node
    if parent_node is helper.range_parent:
        return get_deepest_first_child(helper.start_node)
    return parent_node


def has_move_revision(node: Node, checkForMoveTo: bool) -> bool:
    trackable = node if isinstance(node, IMoveTrackableNode) else None
    if trackable is None:
        return False

    if checkForMoveTo:
        return trackable.move_to_revision is not None
    return trackable.move_from_revision is not None


def has_no_move_revision(node: Node, checkForMoveTo: bool) -> bool:
    trackable = node if isinstance(node, IMoveTrackableNode) else None
    if trackable is None:
        return False

    if checkForMoveTo:
        return trackable.move_to_revision is None
    return trackable.move_from_revision is None


def has_unmoved_trackables(composite: CompositeNode, isMoveTo: bool) -> bool:
    for node in composite:
        if has_no_move_revision(node, isMoveTo):
            return True

        if node.is_composite and has_unmoved_trackables(node, isMoveTo):
            return True

    return False


def is_deleted_cell(cell: Cell, allRevisions: list[Revision]) -> bool:
    return check_cell_revision(cell, allRevisions, RevisionType.Deletion)


def is_inserted_cell(cell: Cell, allRevisions: list[Revision]) -> bool:
    return check_cell_revision(cell, allRevisions, RevisionType.Insertion)


def is_node_for_removal(node: Node, helper: MoveRangeRevisionHelper) -> bool:
    if node.node_type == NodeType.StructuredDocumentTag:
        sdt = node
        return (
            not helper.is_middle_sdt_preserved
            and not (helper.is_first_sdt_preserved and helper.is_first_sdt(sdt))
            and not (helper.is_last_sdt_preserved and helper.is_last_sdt(sdt))
        )

    if node.node_type == NodeType.Paragraph or isinstance(node, IInline):
        # If move range end is at this paragraph, then the paragraph is after move range, preserve it.
        if node.node_type == NodeType.Paragraph and helper.end_node.is_ancestor_node(node):
            return False

        # Unrevised inlines are preserved by MS Word with the same rules as "middle" paragraphs.
        if helper.is_middle_paragraph_preserved:
            return False

        if node.node_type != NodeType.Paragraph:
            return True

        if not helper.is_last_paragraph_preserved:
            return True

        if not helper.is_last_paragraph(node):
            return True

        return False

    # Cells/rows/tables are processed on paragraph removal.
    return False


def is_row_empty(row: Row, allRevisions: list[Revision]) -> bool:
    if row.first_cell is None:
        return True

    # WORDSNET-9656 If row contains deleted cell, consider this row is not empty.
    for cell in row.cells:
        if not is_inserted_cell(cell, allRevisions) or is_deleted_cell(cell, allRevisions):
            return False

    return True


def is_to_nest_in_first_sdt(node: Node, helper: MoveRangeRevisionHelper) -> bool:
    if node.node_type != NodeType.StructuredDocumentTag:
        return False

    if not helper.is_last_sdt_nested_in_first:
        return False

    if not helper.is_last_sdt(node):
        return False

    if helper.top_start_node.node_type != NodeType.StructuredDocumentTag:
        return False

    return True


def process_delayed_nodes(context: RevisionHandlingContext, document: DocumentBase) -> None:
    from aspose.words_foss.model.revisions import revisionutil

    deferred_deletion_paragraphs = []

    delayed_delete_sdts(context.delayed_sdts)
    delayed_delete_inlines(context.delayed_inlines, context)
    delayed_delete_paras(context.delayed_paragraphs, context, deferred_deletion_paragraphs)
    delayed_delete_rows(context.delayed_rows)
    delayed_delete_cells(context.delayed_cells)
    delayed_delete_paras(deferred_deletion_paragraphs, context, None)

    revisionutil.process_sdt_nesting(context)

    revisionutil.process_inlined_sdts(context.inlined_sdts)

    if context.is_single_revision:
        move_range = context.current_move_range
        if move_range is not None and move_range.is_empty:
            move_range.remove()
    else:
        revisionutil.delete_move_ranges(document)


def remove_empty_parent(compositeNode: CompositeNode, nodeType: NodeType, context: RevisionHandlingContext) -> None:
    if context.has_preserved_trackables(compositeNode, False):
        return

    if compositeNode.parent_node is None:
        return

    if compositeNode.parent_node.node_type == nodeType:
        remove_empty_parent(compositeNode.parent_node, nodeType, context)

    compositeNode.remove()
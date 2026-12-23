from __future__ import annotations
from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import has_move_revision, process_delayed_nodes
from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import get_node_formatting, handle_node_revision, has_revision

from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import check_cell_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import delayed_delete_cells
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import delayed_delete_inlines
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import delayed_delete_paras
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import delayed_delete_rows
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import delayed_delete_sdts
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import delete_inline
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import delete_last_para_from_cell
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import delete_node
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import delete_revised_paragraph
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import delete_sdt
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import get_deepest_first_child
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import get_next_node_of_move_range
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import has_no_move_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import has_unmoved_trackables
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import is_deleted_cell
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import is_inserted_cell
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import is_node_for_removal
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import is_row_empty
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import is_to_nest_in_first_sdt
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import remove_empty_parent
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import accept_inline_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import accept_paragraph_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import accept_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import add_delayed_field
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import are_all_next_paragraphs_deleted
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import is_fake_cell_format_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import need_delete_node_on_accepting
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import need_delete_node_on_rejecting
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import process_cell_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import process_deleting_paragraph
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import process_inline_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import process_next_unmoved_nodes
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import process_paragraph_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import process_row_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import process_sdt_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import process_section_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import reject_inline_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import reject_paragraph_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import reject_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import try_get_cell_attrs
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import try_get_inline_attrs
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import try_get_paragraph_attrs
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import try_get_row_attrs
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import try_get_sdt_attrs
    from aspose.words_foss.model.revisions.revisionutil_partial_part_2 import try_get_section_attrs
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.revisions.moverevision.moverange import MoveRange
    from aspose.words_foss.model.revisions.moverevision.moverangefinder import MoveRangeFinder
    from aspose.words_foss.model.revisions.moverevisiontype import MoveRevisionType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.revisions.revisionhandlingcontext import RevisionHandlingContext
    from aspose.words_foss.model.text.runpr import RunPr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    ITrackableNode = _lazy_import(globals(), 'ITrackableNode', 'aspose.words_foss.model.revisions.itrackablenode', 'ITrackableNode')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    MoveRange = _lazy_import(globals(), 'MoveRange', 'aspose.words_foss.model.revisions.moverevision.moverange', 'MoveRange')
    MoveRangeFinder = _lazy_import(globals(), 'MoveRangeFinder', 'aspose.words_foss.model.revisions.moverevision.moverangefinder', 'MoveRangeFinder')
    MoveRevisionType = _lazy_import(globals(), 'MoveRevisionType', 'aspose.words_foss.model.revisions.moverevisiontype', 'MoveRevisionType')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')


def can_nest_sdt(childSdt: StructuredDocumentTag, parentSdt: StructuredDocumentTag, context: RevisionHandlingContext) -> bool:
    # Checks whether there are preserved nodes between the SDTs.
    node = childSdt.previous_pre_order(parentSdt.document)
    while node is not None and not nodeutil.is_ancestor_or_self(node, parentSdt):
        if isinstance(node, ITrackableNode) and not context.is_deleting_node(node):
            return False

        node = node.previous_pre_order(parentSdt.document)

    if childSdt.level != MarkupLevel.Inline:  # case 7 of WORDSNET-15250
        return True
    if not context.can_nest_inline_sdts(parentSdt):  # case 8 of WORDSNET-15250
        return False

    move_range = MoveRangeFinder.find_move_range(childSdt, not context.is_acceptance)

    # Variations of case 2 of WORDSNET-15250
    if not move_range.is_defined:
        return True

    # Check presence of an opposite move range.
    move_revision_type = MoveRevisionType.MoveTo if context.is_acceptance else MoveRevisionType.MoveFrom
    if MoveRangeFinder.find_move_range_start_by_name(childSdt.document, move_range.start.name, move_revision_type) is None:
        return True

    # Checks whether the destination paragraph has runs.
    destination = childSdt.next_non_markup_composite_limited
    while destination is not None and (destination.node_type != NodeType.Paragraph or context.is_deleting_node(destination)):
        destination = destination.next_non_markup_composite_limited

    return destination is None or not context.has_preserved_trackables(destination, True)


def delete_last_para_from_section(para: Paragraph, context: RevisionHandlingContext) -> None:
    src_body = para.first_non_markup_parent_node
    src_section = src_body.parent_section

    dst_section = src_section.next_sibling
    if dst_section is not None:
        dst_body = dst_section.body
        dst_para = dst_body.first_paragraph

        # Move all inline nodes from the paragraph to the beginning of the first paragraph in the next section.
        if para.has_child_nodes:
            dst_para.insert_after(para.first_child, None, None)

        if para.parent_node is not src_body:
            # WORDSNET-15042 End of section paragraph is a child of SDT.
            dst_body.insert_after(src_body.first_child, None, None)
            para.paragraph_break_run_pr.remove(revisionattr.DeleteRevision)
        else:
            # Move all block-level nodes from the body to the beginning of the next section body.
            dst_body.insert_after(src_body.first_child, para, None)

        # Headers/footers are moved only if destination section has no headers/footers.
        if dst_section.headers_footers.count == 0:
            # Move headers and footers.
            while src_section.headers_footers.count > 0:
                src_header_footer = src_section.headers_footers[0]

                # Move whole header/footer to destination section.
                dst_section.insert_before(src_header_footer, dst_section.body)

        src_section.remove()
    else:
        if not delete_paragraph_core(para, context, None):
            remove_edit_revisions(para)


def delete_move_ranges(document: DocumentBase) -> None:
    remove_empty_move_ranges(document, NodeType.MoveFromRangeStart)
    remove_empty_move_ranges(document, NodeType.MoveToRangeStart)


def delete_paragraph_core(para: Paragraph, context: RevisionHandlingContext, deferredDeletionParagraphs: list[Node]) -> bool:
    next_node = para.next_non_markup_composite_limited
    next_para = next_node if isinstance(next_node, Paragraph) else None
    if next_para is not None:
        if is_individual_std_child(para, next_para):
            ancestor = Node.get_common_ancestor(para, next_para)
            para_ancestor = para if para.parent_node is ancestor else get_sdt_ancestor_as_child_of(para, ancestor)
            next_para_ancestor = next_para if next_para.parent_node is ancestor else get_sdt_ancestor_as_child_of(next_para, ancestor)

            should_process = need_process_deleting_paragraph_with_inlining_sdts(
                para_ancestor,
                next_para_ancestor,
                para,
                next_para,
                context,
            )

            if should_process:
                return process_deleting_paragraph_with_inlining_sdts(
                    para,
                    next_para,
                    para_ancestor,
                    next_para_ancestor,
                    context,
                )
    elif isinstance(next_node, Table):
        # If the next node is a table, delete the paragraph after rows/cells/paragraphs of the table will be
        # processed, since the table or its rows/cells may be deleted and contents of the currently deleting
        # paragraph will be lost.
        if deferredDeletionParagraphs is not None:
            deferredDeletionParagraphs.append(para)
            return True

        next_para = nodeutil.find_next_paragraph(para)

    move_next_non_sdt_annotations(para, next_para)
    move_children_and_remove(para, next_para)

    return True


def exchange_paragraph_with_ancestor_sdt(descendant: Paragraph, ancestor: StructuredDocumentTag, context: RevisionHandlingContext) -> None:

    parent = descendant.parent_node
    next_node = descendant.next_sibling

    # Make the ancestor SDT of the destination paragraph to be of the inline level and move contents of
    # the paragraph into it. Place the SDT into the paragraph.
    ancestor.insert_next(descendant)

    ancestor.remove()
    ancestor.set_level(MarkupLevel.Inline)

    parent.insert_before(descendant.first_child, None, next_node)

    descendant.append_child(ancestor)

    context.inlined_sdts.append(parent)


def get_deepest_nested_sdt(sdt: StructuredDocumentTag) -> StructuredDocumentTag:
    # Expect simple SDT chains only for now and take the last SDT.
    result = sdt.get_child(NodeType.StructuredDocumentTag, -1, True)
    return result if result is not None else sdt


def get_sdt_ancestor_as_child_of(node: Node, parent: CompositeNode) -> CompositeNode:
    if parent is None:
        return None

    while True:
        node = node.parent_node
        if node is None or node.node_type != NodeType.StructuredDocumentTag:
            return None
        if node.parent_node is parent:
            break

    return node


def has_revisions(node: Node) -> bool:
    from aspose.words_foss.model.nodes.nodematchers.revisionnodematcher import RevisionNodeMatcher

    return nodeutil.find_child_or_self(node, RevisionNodeMatcher()) is not None


def is_any_ancestor_sdt_destination_to_nest_block_sdts(node: Node, endAncestorSdt: CompositeNode, context: RevisionHandlingContext) -> bool:
    if endAncestorSdt.node_type != NodeType.StructuredDocumentTag:
        return False

    while True:
        node = node.parent_node
        if node is None or node.node_type != NodeType.StructuredDocumentTag:
            return False

        for child in context.get_moving_nested_sdts(node):
            for para in child.get_child_nodes(NodeType.Paragraph, True).to_node_list():
                if not context.is_deleting_node(para):
                    return True

        if node is endAncestorSdt:
            break

    return False


def is_individual_std_child(first: Node, second: Node) -> bool:
    first_parent = first.parent_node
    second_parent = second.parent_node

    if first_parent is second_parent:
        return False

    if first_parent.node_type == NodeType.StructuredDocumentTag:
        return True

    if second_parent.node_type == NodeType.StructuredDocumentTag:
        return True

    return False


def is_only_non_markup_composite_in_ancestor(node: CompositeNode, ancestor: CompositeNode) -> bool:
    return (
        ancestor.first_non_markup_composite_descendant is node
        and ancestor.last_non_markup_composite_descendant is node
    )


def move_children_and_remove(deletingPara: Paragraph, destinationPara: Paragraph) -> None:
    # Move all from the deleted paragraph into the next paragraph.
    if deletingPara.has_child_nodes and destinationPara is not None:
        destinationPara.insert_after(deletingPara.first_child, None, None)

    # If there is no suitable paragraph to place content in, leave this paragraph and just remove deletion mark.
    if deletingPara.has_child_nodes:
        remove_edit_revisions(deletingPara)
    else:
        if deletingPara.parent_node is not None:
            deletingPara.remove()


def move_next_non_sdt_annotations(referenceNode: Node, destinationNode: CompositeNode) -> None:
    if destinationNode is None:
        return

    next_node = referenceNode.next_sibling
    destination_ref_node = None

    while next_node is not None and nodeutil.is_cross_structure_annotation(next_node):
        moving_node = next_node
        next_node = next_node.next_sibling

        if nodeutil.is_structured_document_tag_node(moving_node):
            continue

        destinationNode.insert_after(moving_node, destination_ref_node)
        destination_ref_node = moving_node


def need_process_deleting_paragraph_with_inlining_sdts(paraAncestor: CompositeNode, nextParaAncestor: CompositeNode, para: Paragraph, nextPara: Paragraph, context: RevisionHandlingContext) -> bool:
    if paraAncestor is None:
        return False

    if nextParaAncestor is None:
        return False

    if paraAncestor is para and para.first_non_annotation_child is None:
        return False

    if is_any_ancestor_sdt_destination_to_nest_block_sdts(para, paraAncestor, context):
        return False

    if is_any_ancestor_sdt_destination_to_nest_block_sdts(nextPara, nextParaAncestor, context):
        return False

    return True


def process_deleting_paragraph_with_inlining_sdts(deletingPara: Paragraph, destinationPara: Paragraph, ancestorOfDeletingPara: CompositeNode, ancestorOfDestinationPara: CompositeNode, context: RevisionHandlingContext) -> bool:
    # Converts <sdt><p> node structure of the deleting paragraph and/or the destination paragraph into <p><sdt>
    # and moves contents of the deleting paragraph into the destination one.

    # If parent SDT either of the deleting paragraph or of the destination one is not only paragraph in SDT,
    # MS Word preserves deleting paragraph except special case on moving revisions.
    if ancestorOfDeletingPara is not deletingPara and not is_only_non_markup_composite_in_ancestor(deletingPara, ancestorOfDeletingPara):
        remove_edit_revisions(deletingPara)
        return True

    # A deleting paragraph may have no revisions at all if it is in a move range: check for delete and insert.
    is_move_revision = (
        not deletingPara.paragraph_break_run_pr.has_insert_revision
        and not deletingPara.paragraph_break_run_pr.has_delete_revision
    )
    if is_move_revision and ancestorOfDestinationPara is not destinationPara:
        # If available place to move an empty SDT to is in an SDT after a move range, MS Word doesn't move
        # the SDT, just keeps it empty. After resaving in MS Word, a new paragraph is created with formatting
        # of the next paragraph and the empty SDT is placed into it. Emulate the same.

        # Move range may be entirely in the deleting paragraph now after deletion of other nodes: start
        # searching from a child of the paragraph (from the last child since MoveRangeFinder searches backward).
        search_start = deletingPara.last_child if deletingPara.has_child_nodes else deletingPara
        move_range = MoveRangeFinder.find_move_range(search_start, not context.is_acceptance)
        if (
            move_range is not None
            and move_range.end is not None
            and (move_range.end.is_ancestor_node(destinationPara) or move_range.end.is_above(destinationPara))
        ):
            remove_edit_revisions(deletingPara, destinationPara)
            return True

    if ancestorOfDestinationPara is not destinationPara and not is_only_non_markup_composite_in_ancestor(destinationPara, ancestorOfDestinationPara):
        if is_move_revision:
            # The paragraph is not preserved if it is in a move revision/range: need to delete paragraphs of
            # the destination SDT at first.
            for para in ancestorOfDestinationPara.get_child_nodes(NodeType.Paragraph, True).to_node_list():
                if context.is_deleting_node(para):
                    return False

        remove_edit_revisions(deletingPara)
        return True

    # Check nodes between ancestors of the deleting and destination paragraphs.
    node = ancestorOfDeletingPara.next_sibling
    while node is not ancestorOfDestinationPara:
        if nodeutil.is_cross_structure_annotation(node):
            node = node.next_sibling
            continue

        if node.node_type == NodeType.StructuredDocumentTag and node.first_non_markup_composite_descendant is None:
            node = node.next_sibling
            continue

        remove_edit_revisions(deletingPara)
        return True

    if ancestorOfDeletingPara is not deletingPara:
        exchange_paragraph_with_ancestor_sdt(deletingPara, ancestorOfDeletingPara, context)
    if ancestorOfDestinationPara is not destinationPara:
        exchange_paragraph_with_ancestor_sdt(destinationPara, ancestorOfDestinationPara, context)

    # Move SDTs and annotations between the paragraphs into the destination paragraph to preserve original order.
    current_node = destinationPara.previous_sibling
    while current_node is not deletingPara:
        previous_node = current_node.previous_sibling

        if current_node.node_type == NodeType.StructuredDocumentTag:
            current_node.remove()
            current_node.set_level(MarkupLevel.Inline)

        destinationPara.insert_after(current_node, None)
        current_node = previous_node

    destinationPara.insert_after(deletingPara.first_child, None, None)
    deletingPara.remove()

    return True


def process_inlined_sdts(inlinedSdts: list[StructuredDocumentTag]) -> None:
    for sdt in inlinedSdts:
        destination = get_deepest_nested_sdt(sdt)
        destination.insert_default_content_if_empty()


def process_sdt_nesting(context: RevisionHandlingContext) -> None:
    for sdt in context.parents_for_nested_sdts:
        if sdt.first_non_markup_composite_descendant is not None:
            continue

        # If a destination is several nested SDTs, insert into the deepest child SDT.
        destination = get_deepest_nested_sdt(sdt)

        for child in context.get_moving_nested_sdts(sdt):
            if can_nest_sdt(child, sdt, context):
                destination.append_child(child)
            destination = child

        destination.insert_default_content_if_empty()


@overload
def remove_edit_revisions(runPr: RunPr, /) -> None: ...
@overload
def remove_edit_revisions(para: Paragraph, /) -> None: ...
@overload
def remove_edit_revisions(para: Paragraph, paraToCopyFormattingFrom: Paragraph, /) -> None: ...
def remove_edit_revisions(runPr: RunPr | Paragraph, paraToCopyFormattingFrom: Paragraph = ..., /) -> None:
    if paraToCopyFormattingFrom is ...:
        if isinstance(runPr, Paragraph):
            remove_edit_revisions(runPr.paragraph_break_run_pr)
            return

        runPr.remove(revisionattr.DeleteRevision)
        runPr.remove(revisionattr.InsertRevision)
        runPr.remove(revisionattr.MoveFromRevision)
        runPr.remove(revisionattr.MoveToRevision)
        return

    para = runPr
    para.paragraph_break_run_pr = attrcollectionextension.clone(paraToCopyFormattingFrom.paragraph_break_run_pr)
    para.para_pr = attrcollectionextension.clone(paraToCopyFormattingFrom.para_pr)

    remove_edit_revisions(para)


def remove_empty_move_ranges(document: DocumentBase, rangeStartNodeType: NodeType) -> None:
    range_starts = document.get_child_nodes(rangeStartNodeType, True).to_node_list()
    for start in range_starts:
        move_range = MoveRange(start)
        if move_range.is_empty:
            move_range.remove()


def remove_revisions(runPr: RunPr) -> None:
    remove_edit_revisions(runPr)
    runPr.remove(revisionattr.FormatRevision)
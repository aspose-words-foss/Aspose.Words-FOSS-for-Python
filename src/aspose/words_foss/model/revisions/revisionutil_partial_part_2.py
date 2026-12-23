from __future__ import annotations
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.formatting.revisionattr import DeleteRevision, FormatRevision, InsertRevision, MoveFromRevision, MoveToRevision, NumberRevision
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.revisions.imovetrackablenode import IMoveTrackableNode
    from aspose.words_foss.model.revisions.moverevision.moverangerevisionhelper import MoveRangeRevisionHelper
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.revisions.revisionhandlingcontext import RevisionHandlingContext
    from aspose.words_foss.model.revisions.revisiontype import RevisionType
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
    from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import get_next_node_of_move_range
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import has_move_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import has_no_move_revision
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import has_unmoved_trackables
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import is_node_for_removal
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import is_to_nest_in_first_sdt
    from aspose.words_foss.model.revisions.revisionutil_partial_part_1 import process_delayed_nodes
else:
    Field = _lazy_import(globals(), 'Field', 'aspose.words_foss.model.fields.field', 'Field')
    FieldBundle = _lazy_import(globals(), 'FieldBundle', 'aspose.words_foss.model.fields.nodes.fieldbundle', 'FieldBundle')
    FieldChar = _lazy_import(globals(), 'FieldChar', 'aspose.words_foss.model.fields.nodes.fieldchar', 'FieldChar')
    FieldEnd = _lazy_import(globals(), 'FieldEnd', 'aspose.words_foss.model.fields.nodes.fieldend', 'FieldEnd')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    IMoveTrackableNode = _lazy_import(globals(), 'IMoveTrackableNode', 'aspose.words_foss.model.revisions.imovetrackablenode', 'IMoveTrackableNode')
    MoveRangeRevisionHelper = _lazy_import(globals(), 'MoveRangeRevisionHelper', 'aspose.words_foss.model.revisions.moverevision.moverangerevisionhelper', 'MoveRangeRevisionHelper')
    RevisionType = _lazy_import(globals(), 'RevisionType', 'aspose.words_foss.model.revisions.revisiontype', 'RevisionType')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')
    get_next_node_of_move_range = _lazy_import(globals(), 'get_next_node_of_move_range', 'aspose.words_foss.model.revisions.revisionutil_partial_part_1', 'get_next_node_of_move_range')
    has_move_revision = _lazy_import(globals(), 'has_move_revision', 'aspose.words_foss.model.revisions.revisionutil_partial_part_1', 'has_move_revision')
    has_no_move_revision = _lazy_import(globals(), 'has_no_move_revision', 'aspose.words_foss.model.revisions.revisionutil_partial_part_1', 'has_no_move_revision')
    has_unmoved_trackables = _lazy_import(globals(), 'has_unmoved_trackables', 'aspose.words_foss.model.revisions.revisionutil_partial_part_1', 'has_unmoved_trackables')
    is_node_for_removal = _lazy_import(globals(), 'is_node_for_removal', 'aspose.words_foss.model.revisions.revisionutil_partial_part_1', 'is_node_for_removal')
    is_to_nest_in_first_sdt = _lazy_import(globals(), 'is_to_nest_in_first_sdt', 'aspose.words_foss.model.revisions.revisionutil_partial_part_1', 'is_to_nest_in_first_sdt')
    process_delayed_nodes = _lazy_import(globals(), 'process_delayed_nodes', 'aspose.words_foss.model.revisions.revisionutil_partial_part_1', 'process_delayed_nodes')


def accept_inline_revision(node: Node, context: RevisionHandlingContext) -> None:
    run_pr = node.run_pr_i_inline

    # To accept run formatting, apply the revision attributes.
    run_pr.accept_run_specific_format_revision(Run.is_symbolic_character(node.get_text()))

    run_pr.remove(NumberRevision)

    # WORDSNET-22956 Do not process other than formatting revisions
    # when requested to accept only formatting single revision.
    if not context.is_single_revision or (context.revision_type != RevisionType.FormatChange):
        # To accept an inserted/movedTo run simply remove the revision object.
        run_pr.remove(InsertRevision)
        run_pr.remove(MoveToRevision)

        # To accept a deleted/movedFrom inline, delete it. If cannot delete the inline, do it later.
        if need_delete_node_on_accepting(run_pr, context):
            # WORDSNET-11175 The customer document contains mail-merge field, in which field start and
            # field end nodes are marked as deleted, but field run is not. It should be deleted too.
            # WORDSNET-23209 Mark for deletion whole Field when accepting delete revision on any of FieldChar.
            if isinstance(node, FieldChar):
                add_delayed_field(node, context)
            else:
                context.add_delayed_node(node)

            if run_pr.has_move_from_revision:
                process_next_unmoved_nodes(context)


def accept_paragraph_revision(para: Paragraph, context: RevisionHandlingContext) -> None:
    # To accept paragraph formatting, apply the revision attributes.
    para.para_pr.accept_format_revision()

    # To accept bullet and numbered revision simply remove the revision object.
    para.para_pr.remove(NumberRevision)

    p_break_run_pr = para.paragraph_break_run_pr

    # To accept run formatting on the paragraph, apply the revision attributes.
    p_break_run_pr.accept_format_revision()

    # WORDSNET-22956 Do not process other than formatting revisions
    # when requested to accept only formatting single revision.
    if not context.is_single_revision or (context.revision_type != RevisionType.FormatChange):
        # To accept an inserted/movedTo paragraph simply remove the revision object.
        p_break_run_pr.remove(InsertRevision)
        p_break_run_pr.remove(MoveToRevision)

        # To accept a deleted paragraph, cannot delete the paragraph now, do it later.
        if need_delete_node_on_accepting(p_break_run_pr, context):
            process_deleting_paragraph(para, context, p_break_run_pr.has_move_from_revision)


def accept_revision(node: Node, properties: WordAttrCollection, context: RevisionHandlingContext) -> None:
    properties.accept_format_revision()

    # To accept an inserted/movedTo revision simply remove the revision object.
    properties.remove(InsertRevision)
    properties.remove(MoveToRevision)

    if need_delete_node_on_accepting(properties, context):
        context.add_delayed_node(node)
        if properties.has_move_from_revision:
            process_next_unmoved_nodes(context)


def add_delayed_field(fieldChar: FieldChar, context: RevisionHandlingContext) -> None:
    # Here "FieldEnd" marked as deleted. If there is inline content which has not revision or marked as "inserted",
    # then MSW removes whole field with the content, although other content is not marked as deleted.

    # WORDSNET-16242 Remove all inline content include nested fields, when "FieldEnd" element
    # was added to the "Delete" revision.
    bundle = FieldBundle.get_field_bundle(fieldChar)
    field = Field(bundle)

    for field_node in field.get_field_range():
        cur_inline = field_node if isinstance(field_node, IInline) else None
        cur_run_pr = cur_inline.run_pr_i_inline if cur_inline is not None else None

        if cur_run_pr is None:
            continue

        context.add_delayed_node(field_node)


def are_all_next_paragraphs_deleted(para: Paragraph, context: RevisionHandlingContext) -> bool:
    move_range = context.current_move_range

    node = para.next_non_markup_composite_limited
    while (node is not None) and node.is_above(move_range.end):
        if has_no_move_revision(node, move_range.is_move_to):
            return False

        node = node.next_non_markup_composite_limited

    return True


def get_node_formatting(node: Node) -> WordAttrCollection:
    result = try_get_inline_attrs(node)
    if result is None:
        result = try_get_paragraph_attrs(node)
    if result is None:
        result = try_get_section_attrs(node)
    if result is None:
        result = try_get_row_attrs(node)
    if result is None:
        result = try_get_cell_attrs(node)
    if result is None:
        result = try_get_sdt_attrs(node)
    return result


def handle_node_revision(node: Node, context: RevisionHandlingContext) -> None:
    context.current_node = node

    # Nodes should be actually inserted/deleted here so suspend tracking during this operation.
    with SuspendTrackRevisionsDocument(node.document):
        if isinstance(node, IInline):
            process_inline_revision(node, context)
        elif isinstance(node, Paragraph):
            process_paragraph_revision(node, context)
        elif isinstance(node, Section):
            process_section_revision(node, context)
        elif isinstance(node, Row):
            process_row_revision(node, context)
        elif isinstance(node, Cell):
            process_cell_revision(node, context)
        elif isinstance(node, StructuredDocumentTag):
            process_sdt_revision(node, context)
        else:
            pass

        if context.is_single_revision:
            process_delayed_nodes(context, node.document)


def has_revision(node: Node) -> bool:
    result = False
    formatting = get_node_formatting(node)
    if formatting is not None:
        result = formatting.has_revisions or formatting.has_empty_format_revision

    # Paragraph has extra formatting that is checked for revisions separately.
    if not result and isinstance(node, Paragraph):
        par = node
        result = par.has_revisions
        result = result | par.paragraph_break_run_pr.has_empty_format_revision

    if not result and isinstance(node, FieldEnd):
        field_end = node
        result = field_end.run_pr.has_number_revision

    if not result and isinstance(node, StructuredDocumentTag):
        sdt = node
        result = sdt.contents_run_pr.has_revisions or sdt.end_character_run_pr.has_revisions
        result = result | sdt.end_character_run_pr.has_empty_format_revision

    return result


def is_fake_cell_format_revision(cellPr: CellPr) -> bool:
    return (not cellPr.has_format_revision) and (cellPr.format_revision is not None)


def need_delete_node_on_accepting(attrCollection: WordAttrCollection, context: RevisionHandlingContext) -> bool:
    if context.is_single_revision:
        # Delete only for the processing revision.
        if (context.revision_type == RevisionType.Deletion) and attrCollection.has_delete_revision:
            return True

        if (context.revision_type == RevisionType.Moving) and attrCollection.has_move_from_revision:
            return True

        return False

    return attrCollection.has_delete_revision or attrCollection.has_move_from_revision


def need_delete_node_on_rejecting(attrCollection: WordAttrCollection, context: RevisionHandlingContext) -> bool:
    if context.is_single_revision:
        # Delete only for the processing revision.
        if (context.revision_type == RevisionType.Insertion) and attrCollection.has_insert_revision:
            return True

        if (context.revision_type == RevisionType.Moving) and attrCollection.has_move_to_revision:
            return True

        return False

    return attrCollection.has_insert_revision or attrCollection.has_move_to_revision


def process_cell_revision(node: Node, context: RevisionHandlingContext) -> None:
    cell = node
    if context.is_acceptance:
        accept_revision(cell, cell.cell_pr, context)
    else:
        reject_revision(cell, cell.cell_pr, context)


def process_deleting_paragraph(para: Paragraph, context: RevisionHandlingContext, isMove: bool) -> None:
    move_range = context.current_move_range
    if isMove and move_range.is_defined:
        helper = MoveRangeRevisionHelper(move_range)
        delay_deletion = (not helper.is_non_revised_node_preserved) or \
            (not has_unmoved_trackables(para, move_range.is_move_to)) or \
            are_all_next_paragraphs_deleted(para, context)
        if delay_deletion:
            context.add_delayed_node(para)
            process_next_unmoved_nodes(context)
        else:
            # Looks like Word removes the original paragraph and creates a new one with keeping
            # some formatting at this case.
            revision_attr = MoveToRevision if move_range.is_move_to else MoveFromRevision
            para.paragraph_break_run_pr.remove(revision_attr)

            # maybe it will be changed to removal of some particular attributes
            para.paragraph_break_run_pr.clear()
    else:
        context.add_delayed_node(para)


def process_inline_revision(node: Node, context: RevisionHandlingContext) -> None:
    if node.parent_node is None:
        return

    if context.is_acceptance:
        accept_inline_revision(node, context)
    else:
        reject_inline_revision(node, context)


def process_next_unmoved_nodes(context: RevisionHandlingContext) -> None:
    move_range = context.current_move_range
    if not move_range.is_defined:
        return

    helper = MoveRangeRevisionHelper(move_range)
    if helper.is_non_revised_node_preserved:
        return

    node = get_next_node_of_move_range(context.current_node, helper)
    while node is not None:
        if isinstance(node, IMoveTrackableNode):
            # Process nodes till the next move revision only.
            if has_move_revision(node, move_range.is_move_to):
                break

            if is_node_for_removal(node, helper):
                context.add_delayed_node(node)
            # Check preconditions whether the current node (SDT) may be nested in the first SDT of the move
            # range and store it in the context. Final decision about the nesting will be made after removing
            # child nodes of the SDTs. See the cases 7, 8 (nested) and 2 (not nested) of WORDSNET-15250
            elif is_to_nest_in_first_sdt(node, helper):
                context.add_sdt_nesting(
                    helper.top_start_node,
                    helper.top_end_node,
                    helper.can_nest_inline_sdts,
                )

        node = get_next_node_of_move_range(node, helper)

        if node is context.current_node:
            break


def process_paragraph_revision(node: Node, context: RevisionHandlingContext) -> None:
    para = node
    if context.is_acceptance:
        accept_paragraph_revision(para, context)
    else:
        reject_paragraph_revision(para, context)


def process_row_revision(node: Node, context: RevisionHandlingContext) -> None:
    row = node
    if context.is_acceptance:
        accept_revision(row, row.table_pr, context)
    else:
        reject_revision(row, row.table_pr, context)

    # In order to get typed access to row cells it is required to use row.Cells collection.
    for cell in row.cells:
        cell_pr = cell.cell_pr
        if is_fake_cell_format_revision(cell_pr):
            cell_pr.remove(FormatRevision)


def process_sdt_revision(node: Node, context: RevisionHandlingContext) -> None:
    sdt = node
    if context.is_acceptance:
        sdt.end_character_run_pr.accept_format_revision()
        accept_revision(sdt, sdt.contents_run_pr, context)
    else:
        sdt.end_character_run_pr.reject_format_revision()
        reject_revision(sdt, sdt.contents_run_pr, context)


def process_section_revision(node: Node, context: RevisionHandlingContext) -> None:
    sect_pr = node.sect_pr
    if context.is_acceptance:
        sect_pr.accept_format_revision()
    else:
        sect_pr.reject_format_revision()


def reject_inline_revision(node: Node, context: RevisionHandlingContext) -> None:
    run_pr = node.run_pr_i_inline

    # To reject run formatting, apply the revision attributes.
    run_pr.reject_format_revision()

    run_pr.remove(NumberRevision)

    # WORDSNET-22956 Do not process other than formatting revisions
    # when requested to reject only formatting single revision.
    if not context.is_single_revision or (context.revision_type != RevisionType.FormatChange):
        # To reject a deleted/moved run simply remove the revision object.
        run_pr.remove(DeleteRevision)
        run_pr.remove(MoveFromRevision)

        # To reject an inserted/moved inline delete it. if cannot delete the inline, do it later.
        if need_delete_node_on_rejecting(run_pr, context):
            # WORDSNET-23209 Mark for deletion whole Field when rejecting insert revision on any of FieldChar.
            if isinstance(node, FieldChar):
                add_delayed_field(node, context)
            else:
                context.add_delayed_node(node)

            if run_pr.has_move_to_revision:
                process_next_unmoved_nodes(context)


def reject_paragraph_revision(para: Paragraph, context: RevisionHandlingContext) -> None:
    # To reject paragraph formatting, remove the revision attributes.
    para.para_pr.reject_format_revision()

    # To reject bullet and numbered revision simply remove the revision object.
    para.para_pr.remove(NumberRevision)

    p_break_run_pr = para.paragraph_break_run_pr

    # To reject run formatting on the paragraph, remove the revision attributes.
    p_break_run_pr.reject_format_revision()

    # WORDSNET-22956 Do not process other than formatting revisions
    # when requested to reject only formatting single revision.
    if not context.is_single_revision or (context.revision_type != RevisionType.FormatChange):
        # To reject a deleted/moved paragraph simply remove the revision object.
        p_break_run_pr.remove(DeleteRevision)
        p_break_run_pr.remove(MoveFromRevision)

        # To reject an inserted paragraph, cannot delete the paragraph now, do it later.
        if need_delete_node_on_rejecting(p_break_run_pr, context):
            process_deleting_paragraph(para, context, p_break_run_pr.has_move_to_revision)


def reject_revision(node: Node, properties: WordAttrCollection, context: RevisionHandlingContext) -> None:
    properties.reject_format_revision()

    # To reject an deleted/movedFrom revision simply remove the revision object.
    properties.remove(DeleteRevision)
    properties.remove(MoveFromRevision)

    if need_delete_node_on_rejecting(properties, context):
        context.add_delayed_node(node)
        if properties.has_move_to_revision:
            process_next_unmoved_nodes(context)


def try_get_cell_attrs(node: Node) -> WordAttrCollection:
    cell = node if isinstance(node, Cell) else None
    return cell.cell_pr if cell is not None else None


def try_get_inline_attrs(node: Node) -> WordAttrCollection:
    inline = node if isinstance(node, IInline) else None
    return inline.run_pr_i_inline if inline is not None else None


def try_get_paragraph_attrs(node: Node) -> WordAttrCollection:
    para = node if isinstance(node, Paragraph) else None
    return para.para_pr if para is not None else None


def try_get_row_attrs(node: Node) -> WordAttrCollection:
    row = node if isinstance(node, Row) else None
    return row.table_pr if row is not None else None


def try_get_sdt_attrs(node: Node) -> WordAttrCollection:
    sdt = node if isinstance(node, StructuredDocumentTag) else None
    return sdt.contents_run_pr if sdt is not None else None


def try_get_section_attrs(node: Node) -> WordAttrCollection:
    section = node if isinstance(node, Section) else None
    return section.sect_pr if section is not None else None
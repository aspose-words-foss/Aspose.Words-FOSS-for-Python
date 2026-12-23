from __future__ import annotations
import re

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.revisions import revisionutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.markup.sdt.sdtcheckboxstateinfo import SdtCheckBoxStateInfo
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import copy_identifiers
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import copy_properties
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import create_reference_node
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import get_last_paragraph
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import insert_cell_row_content
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import insert_document
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import insert_inline_node
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import is_cell_or_block_level
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    revisionutil = _lazy_import(globals(), 'revisionutil', 'aspose.words_foss.model.revisions', 'revisionutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    SdtCheckBoxStateInfo = _lazy_import(globals(), 'SdtCheckBoxStateInfo', 'aspose.words_foss.model.markup.sdt.sdtcheckboxstateinfo', 'SdtCheckBoxStateInfo')
    copy_identifiers = _lazy_import(globals(), 'copy_identifiers', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1', 'copy_identifiers')
    copy_properties = _lazy_import(globals(), 'copy_properties', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1', 'copy_properties')
    create_reference_node = _lazy_import(globals(), 'create_reference_node', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1', 'create_reference_node')
    get_last_paragraph = _lazy_import(globals(), 'get_last_paragraph', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1', 'get_last_paragraph')
    insert_cell_row_content = _lazy_import(globals(), 'insert_cell_row_content', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1', 'insert_cell_row_content')
    insert_document = _lazy_import(globals(), 'insert_document', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1', 'insert_document')
    insert_inline_node = _lazy_import(globals(), 'insert_inline_node', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1', 'insert_inline_node')
    is_cell_or_block_level = _lazy_import(globals(), 'is_cell_or_block_level', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1', 'is_cell_or_block_level')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')


def clear(sdt: StructuredDocumentTag) -> None:
    # Removing contents of an SDT may cause that, for example, it will not be removed after accepting
    # revisions. Do nothing at this case.
    if revisionutil.has_revisions(sdt):
        return

    sdt_type = sdt.sdt_type

    # Do nothing for some SDT types if there is no placeholder.
    if not is_cleanable(sdt):
        return

    # Clear XML node only for simple type SDTs.
    if not sdt.xml_mapping.is_empty and not sdt.is_repeating_section and not sdt.is_repeating_section_item:
        try:
            sdt.xml_mapping.set_value(None)
        except Exception:
            # Catch exceptions since mapping may be incorrect.
            pass

    if sdt_type == SdtType.ComboBox or sdt_type == SdtType.DropDownList:
        sdt.control_properties.list_items.selected_value = None

    level = sdt.level
    if level == MarkupLevel.Row:
        # Placeholder of a row-level SDT works only on a single-column rows. If there are several cells,
        # MS Word raises an error on editing their contents.
        cells = sdt.get_child_nodes(NodeType.Cell, True)
        if cells.count == 1:
            clear_cell(cells[0], sdt)  # placeholder is inserted into a cell
        else:
            return  # skip setting IsShowingPlaceholderText
    elif level == MarkupLevel.Cell:
        cell = sdt.get_child(NodeType.Cell, 0, True)
        if cell is not None:
            clear_cell(cell, sdt)
    else:
        format_source_paragraph = get_last_paragraph(sdt)

        sdt.remove_all_children()
        insert_default_content(sdt, True)

        if sdt.count == 0:
            insert_content_for_empty_sdt(
                sdt,
                sdt.contents_run_pr,
                sdt.level == MarkupLevel.Block,
                sdt.end_character_run_pr)

        if format_source_paragraph is not None:
            paragraph = get_last_paragraph(sdt)
            if paragraph is not None:
                paragraph.para_pr = attrcollectionextension.clone(format_source_paragraph.para_pr)
                paragraph.paragraph_break_run_pr = attrcollectionextension.clone(
                    format_source_paragraph.paragraph_break_run_pr)

    sdt.is_showing_placeholder_text = True


def clear_cell(cell: Cell, sdt: StructuredDocumentTag) -> None:
    # Keep paragraph formatting.
    format_source_paragraph = cell.get_child(NodeType.Paragraph, -1, False)

    cell.remove_all_children()
    if sdt.placeholder is not None:
        cell.append_child(sdt.document.import_node(sdt.placeholder.first_section.body.first_paragraph, True))
    else:
        insert_content_for_empty_sdt(cell, sdt.contents_run_pr, True, sdt.end_character_run_pr)

    if format_source_paragraph is not None:
        paragraph = cell.get_child(NodeType.Paragraph, 0, False)
        if paragraph is not None:
            paragraph.para_pr = attrcollectionextension.clone(format_source_paragraph.para_pr)
            paragraph.paragraph_break_run_pr = attrcollectionextension.clone(
                format_source_paragraph.paragraph_break_run_pr)


def insert_block_content(sdt: StructuredDocumentTag, content: Node) -> None:
    if nodeutil.is_block_level_node(content):
        sdt.append_child(content)
    elif nodeutil.is_inline_level_node(content):
        insert_inline_node(content, sdt)
    else:
        raise InvalidOperationException("Cannot insert such node at Block level.")


def insert_content(sdt: StructuredDocumentTag, content: Node, clearChildNodes: bool) -> Node:

    if content.node_type == NodeType.Document:
        return insert_document(sdt, content)

    reference_node = None

    # andrnosk: WORDSNET-7009 We need to apply SDT RunPr to SDT content to preserve formatting.
    if (content.node_type == NodeType.Run) and (sdt.sdt_type != SdtType.Checkbox):
        # DD: Checkboxes do not seem to have RunPr in their SDT props.
        content.run_pr = attrcollectionextension.clone(sdt.contents_run_pr)

    # andrnosk: WORDSNET-7273 We have to remove child nodes the same type as content node only,
    # to preserve parent nodes formatting.
    if clearChildNodes:
        child_nodes = sdt.get_child_nodes(content.node_type, True)

        # WORDSNET-21562 We need to insert updated sdt content to the proper position. If referenceNode is null
        # it will be added to the end of the sdt child nodes collection (default behavior).
        if child_nodes.count != 0:
            reference_node = child_nodes[child_nodes.count - 1].next_sibling

        child_nodes.clear()

    level = sdt.level
    if level == MarkupLevel.Inline:
        new_node = insert_inline_content(sdt, content, reference_node)
    elif level == MarkupLevel.Block:
        new_node = sdt.document.import_node(content, True)
        insert_block_content(sdt, new_node)
    elif level == MarkupLevel.Cell or level == MarkupLevel.Row:
        new_node = sdt.document.import_node(content, True)
        insert_cell_row_content(sdt, new_node)
    else:
        raise InvalidOperationException("Unknown markup level.")

    if sdt.is_showing_placeholder_text and (sdt.placeholder is None):
        sdt.is_showing_placeholder_text = False

    return new_node


def insert_content_for_empty_sdt(parentNode: CompositeNode, runPr: RunPr, addParagraph: bool,
                                 breakRunPr: RunPr) -> None:
    from aspose.words_foss.model.markup.sdt import sdtcontenthelper

    run_parent = parentNode
    if addParagraph:
        run_parent = Paragraph(parentNode.document)
        run_parent.paragraph_break_run_pr = attrcollectionextension.clone(breakRunPr)
        parentNode.append_child(run_parent)

    # If a structured document tag has no placeholder, MS Word inserts five spaces on clearing its contents
    # to be able to select the SDT in the document.
    run = Run(parentNode.document, sdtcontenthelper.DefaultContentIfNoPlaceholder)
    run.run_pr = attrcollectionextension.clone(runPr)
    run_parent.append_child(run)


def insert_default_content(sdt: StructuredDocumentTag, safe: bool) -> None:
    if sdt.placeholder is not None:
        insert_placeholder_content(sdt)
    else:
        # picture does not have a placeholder, but has default dml content.
        sdt_type = sdt.sdt_type
        if sdt_type == SdtType.Picture:
            insert_picture_default_content(sdt)
        elif sdt_type == SdtType.Checkbox:
            update_checkbox_content(sdt)
        elif sdt_type == SdtType.RepeatingSection or sdt_type == SdtType.RepeatingSectionItem:
            # No default content for repeating section and item.
            pass
        elif sdt_type == SdtType.Citation:
            # No default content for citation.
            pass
        elif sdt_type == SdtType.PlainText:
            from aspose.words_foss.model.markup.sdt import sdtcontenthelper

            insert_content(sdt, Run(sdt.document, sdtcontenthelper.DefaultContentIfNoPlaceholder), True)
        else:
            if not safe:
                raise InvalidOperationException("Unknown sdt type. Please report exception.")

    # Sdt content has been changed, it is necessary to set IsShowingPlaceholderText flag.
    if not sdt.is_showing_placeholder_text and (sdt.placeholder is not None):
        sdt.is_showing_placeholder_text = True


def insert_inline_content(sdt: StructuredDocumentTag, content: Node, referenceNode: Node) -> Node:
    new_node = None

    if nodeutil.is_block_level_node(content) and content.is_composite:
        node = content

        # WORDSNET-11759 Fixed situation when Placeholder contains paragraph but doesn't contain run with content.
        if node.first_child is not None:
            new_node = sdt.document.import_node(node.first_child, False)

            # By default all placeholders contain para as wrappers, so we take the first run if sdt is inline.
            sdt.append_child(new_node)
    elif nodeutil.is_inline_level_node(content):
        new_node = sdt.document.import_node(content, False)

        sdt.insert_before(new_node, referenceNode)
    else:
        raise InvalidOperationException("Cannot insert such node at Inline level.")

    return new_node


def insert_picture_default_content(sdt: StructuredDocumentTag) -> None:
    from aspose.words_foss.model.markup.sdt import sdtcontenthelper

    container = Paragraph(sdt.document)
    container.append_child(sdtcontenthelper.get_placeholder_drawing_from_internal_resource(sdt.document))
    insert_content(sdt, container, True)


def insert_placeholder_content(sdt: StructuredDocumentTag) -> None:

    is_row_level = (sdt.level == MarkupLevel.Row)

    # WORDSNET-21607 We need to use the same logic as when inserting a document.
    ref_node = None if is_row_level else create_reference_node(sdt)

    for para in sdt.placeholder.first_section.body.paragraphs:
        clear_child_nodes = is_row_level and para.is_first_child

        if para.is_last_child:
            # Prevent modification of the original paragraph.
            para_clone = para.clone(True)
            para_clone.para_pr.clear()

            new_node = insert_content(sdt, para_clone, clear_child_nodes)

            # Copy the 'refNode' properties and identifiers to the last paragraph.
            # WORDSNET-24116 Apply formatting AFTER content has been imported.
            if is_cell_or_block_level(sdt.level) and (ref_node is not None):
                ref_para = ref_node
                new_para = new_node
                copy_properties(ref_para, new_para)
                copy_identifiers(ref_para, new_para)
        else:
            insert_content(sdt, para, clear_child_nodes)

    if ref_node is not None:
        ref_node.remove()


def is_cleanable(sdt: StructuredDocumentTag) -> bool:
    if sdt.placeholder is not None:
        return True

    if sdt.is_repeating_section:
        return False

    if sdt.is_repeating_section_item:
        return False

    if sdt.level == MarkupLevel.Row:
        return False

    sdt_type = sdt.sdt_type
    if (sdt_type == SdtType.Checkbox or sdt_type == SdtType.Citation or sdt_type == SdtType.Group
            or sdt_type == SdtType.EntityPicker):
        return False

    return True


def replace_content_with_placeholder(sdt: StructuredDocumentTag) -> None:
    # WORDSNET-9881 Quick fix to remove regression introduced by WORDSNET-9337
    if sdt.level != MarkupLevel.Inline:
        return

    # WORDSNET-12052 MS Word does not replace sdt content if 'showingPlcHdr' element set to true.
    if (sdt.placeholder is not None) and not sdt.is_showing_placeholder_text:
        placeholder_body = sdt.placeholder.get_child(NodeType.Body, 0, True)

        sdt.remove_all_children()

        for node in placeholder_body.get_child_nodes(NodeType.Any, False):
            insert_content(sdt, node, True)

        # Sdt content has been changed, it is necessary to set IsShowingPlaceholderText flag.
        sdt.is_showing_placeholder_text = True


def replace_data_bound_content(sdt: StructuredDocumentTag, pattern: re.Pattern[str], replacement: str) -> bool:
    xml_value = sdt.xml_mapping.get_value()

    if stringutil.has_chars(xml_value):
        result = pattern.sub(replacement, xml_value)
        if result != xml_value:
            sdt.xml_mapping.set_value(result)
            return True

    return False


def resolve_line_breaks(input: str) -> str:
    return (input
            .replace(controlchar.CrLf, controlchar.LineBreak)
            .replace(controlchar.Cr, controlchar.LineBreak)
            .replace(controlchar.Lf, controlchar.LineBreak))


def set_display_text(sdt: StructuredDocumentTag, value: str) -> None:
    r = Run(sdt.fetch_document(), resolve_line_breaks(value))
    insert_content(sdt, r, True)


def update_checkbox_content(sdt: StructuredDocumentTag) -> None:
    check_box = sdt.control_properties

    if not stringutil.has_chars(check_box.checked_state_info.font_name):
        check_box.checked_state_info = SdtCheckBoxStateInfo.DefaultCheckedStateInfo

    if not stringutil.has_chars(check_box.unchecked_state_info.font_name):
        check_box.unchecked_state_info = SdtCheckBoxStateInfo.DefaultUncheckedStateInfo

    cur_run = sdt.get_child(NodeType.Run, 0, True)
    sdt_check_box_state_info = (check_box.checked_state_info if check_box.checked
                                else check_box.unchecked_state_info)
    character_text = chr(sdt_check_box_state_info.character_code & 0xFFFF)
    font_name = sdt_check_box_state_info.font_name

    if cur_run is not None:
        cur_run.text = character_text
        cur_run.run_pr.name = font_name
    else:
        r = Run(sdt.document, character_text)
        r_pr = r.run_pr
        r_pr.name = font_name
        insert_content(sdt, r, True)
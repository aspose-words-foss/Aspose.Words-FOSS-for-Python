from __future__ import annotations
from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import get_sdt_date_display_value
from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_2 import clear, insert_content, insert_content_for_empty_sdt, insert_default_content, replace_content_with_placeholder, replace_data_bound_content, set_display_text, update_checkbox_content
from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import append_run_bi_di_aware
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import convert_format_string
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import copy_identifiers
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import copy_properties
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import create_reference_node
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import get_last_paragraph
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import insert_cell_row_content
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import insert_document
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import insert_document_at_row_level
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import insert_inline_node
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import is_cell_or_block_level
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_1 import split_by_rtl_script
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_2 import clear_cell
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_2 import insert_block_content
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_2 import insert_inline_content
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_2 import insert_picture_default_content
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_2 import insert_placeholder_content
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_2 import is_cleanable
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper_partial_part_2 import resolve_line_breaks
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.resourceutil import fetch_resource_stream
else:
    fetch_resource_stream = _lazy_import(globals(), 'fetch_resource_stream', 'aspose.words_foss.resourceutil', 'fetch_resource_stream')

DefaultContentIfNoPlaceholder: str = "     "


def can_override_attrs(paragraph: Paragraph) -> bool:
    if paragraph is None:
        return False

    if paragraph.is_list_item_original or paragraph.is_list_item_final:
        return False

    return True


def can_remove(paragraph: Paragraph) -> bool:
    return can_override_attrs(paragraph) and paragraph.is_empty_or_contains_only_cross_annotation


def get_placeholder_drawing_from_internal_resource(dstDocument: DocumentBase) -> Shape:
    resource_name = "Aspose.Words.Resources.SdtImageDefaultContent.docx"
    with fetch_resource_stream(resource_name) as stream:
        # alexnosk WORDSNET-19906 Specify LoadFormat.Docx explicitly to skip file format detection to minimize document creation time.
        # Since we are sure SdtImageDefaultContent.docx is not encrypted DOCX file, it is safe to specify it explicitly.
        load_options = LoadOptions()
        load_options.load_format = LoadFormat.Docx
        doc = Document(stream, load_options, False)
        dml = doc.get_child(NodeType.Shape, 0, True)

    return dstDocument.import_node(dml, True)


def is_document_empty(doc: Document) -> bool:
    if doc.sections.count > 1:
        return False

    if doc.first_section.body.paragraphs.count > 1:
        return False

    if doc.first_section.body.tables.count > 0:
        return False

    if doc.first_section.body.first_paragraph.count > 0:
        return False

    return True


def is_multiline_document(doc: Document) -> bool:
    return (doc.first_section.body.paragraphs.count > 1) or (doc.first_section.body.tables.count > 0)


def is_only_paragraph_in_section(refNode: Node) -> bool:
    if refNode.node_type != NodeType.Paragraph:
        return False

    if refNode.parent_node.node_type != NodeType.Body:
        return False

    body: Body = refNode.parent_node
    return body.parent_section.get_child_nodes(NodeType.Paragraph, True).count == 1


def replace_children_with_node(ancestor: CompositeNode, newChild: Node) -> Node:

    ancestor.get_child_nodes(NodeType.Any, False).clear()
    return ancestor.append_child(newChild)


def replace_children_with_paragraph(ancestor: CompositeNode) -> Node:
    if ancestor is None:
        return None

    para = ancestor.last_non_annotation_child
    if not isinstance(para, Paragraph):
        para = None

    if para is not None:
        para.get_child_nodes(NodeType.Any, False).clear()
    else:
        para = Paragraph(ancestor.document)

    return replace_children_with_node(ancestor, para)
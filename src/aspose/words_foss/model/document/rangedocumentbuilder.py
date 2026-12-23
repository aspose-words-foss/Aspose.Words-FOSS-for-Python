from __future__ import annotations



from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentctormode import DocumentCtorMode
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.text.range import Range
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    DocumentCtorMode = _lazy_import(globals(), 'DocumentCtorMode', 'aspose.words_foss.model.document.documentctormode', 'DocumentCtorMode')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')


def build(range: Range) -> Document:

    node = range.node
    node_type = node.node_type
    if node_type == NodeType.Document:
        doc = node.clone(True)
    elif node_type == NodeType.GlossaryDocument:
        doc = create_document(node, True)
    elif node_type in (
        NodeType.Any,
        NodeType.Section,
        NodeType.Body,
        NodeType.HeaderFooter,
        NodeType.Table,
        NodeType.Row,
        NodeType.Cell,
        NodeType.Paragraph,
        NodeType.BookmarkStart,
        NodeType.BookmarkEnd,
        NodeType.GroupShape,
        NodeType.Shape,
        NodeType.Comment,
        NodeType.Footnote,
        NodeType.Run,
        NodeType.FieldStart,
        NodeType.FieldSeparator,
        NodeType.FieldEnd,
        NodeType.FormField,
        NodeType.SpecialChar,
        NodeType.SmartTag,
        NodeType.StructuredDocumentTag,
        NodeType.BuildingBlock,
        NodeType.CommentRangeStart,
        NodeType.CommentRangeEnd,
        NodeType.MoveFromRangeStart,
        NodeType.MoveFromRangeEnd,
        NodeType.MoveToRangeStart,
        NodeType.MoveToRangeEnd,
        NodeType.OfficeMath,
        NodeType.SubDocument,
        NodeType.System,
        NodeType.Null,
    ):
        doc = create_document_from_node(node)
    else:
        raise ArgumentOutOfRangeException()

    return doc


def create_document(glossaryDocument: GlossaryDocument, importGlossaryChildren: bool) -> Document:
    doc = Document(DocumentCtorMode.BlankDocumentNode)
    doc.glossary_document = glossaryDocument.clone(importGlossaryChildren)
    return doc


def create_document_from_node(node: Node) -> Document:

    document_type = node.document.node_type
    if document_type == NodeType.Document:
        doc = node.document.clone(False)
        import_source_node(doc, node)
    elif document_type == NodeType.GlossaryDocument:
        doc = create_document(node.document, False)
        import_source_node(doc.glossary_document, node)
    else:
        doc = None
    return doc


def get_nodes_hierarchy_stack(sourceNode: Node, referNodeTypes: HashSetGeneric[NodeType]) -> list[Node]:

    nodes_hierarchy: list[Node] = []
    node = sourceNode
    referNodeTypes.add(NodeType.Body)
    while (
        node is not None
        and node.node_type != NodeType.Document
        and node.node_type != NodeType.GlossaryDocument
    ):
        nodes_hierarchy.append(node)
        if node.node_level == NodeLevel.Block:
            # Skip all intermediate nodes between the found block-level node
            # and nodes with the specified NodeType.
            while True:
                node = node.parent_node
                if not (node is not None and not referNodeTypes.contains(node.node_type)):
                    break
        else:
            node = node.parent_node

    return nodes_hierarchy


def import_form_field_node_to_document(destDoc: DocumentBase, srcFieldNode: FormField, parentDestNode: CompositeNode) -> Node:
    # FormField consists of FieldStart, FieldEnd, FieldSeparator, FormField,
    # BookmarkStart, BookmarkEnd and Run nodes.
    src_start_node = srcFieldNode.field.start
    bookmark_start = srcFieldNode.bookmark_start
    bookmark_end = None
    if bookmark_start is not None:
        bookmark = Bookmark(bookmark_start)
        bookmark_end = bookmark.bookmark_end

    is_bookmark_start_copied = False
    is_bookmark_end_copied = False
    dest_field_node = None
    src_node = src_start_node

    while src_node is not None and src_node.node_type != NodeType.FieldEnd:
        dest_node = destDoc.import_node(src_node, False)
        parentDestNode.append_child(dest_node)

        if src_node is srcFieldNode:
            dest_field_node = dest_node

        is_bookmark_start_copied = is_bookmark_start_copied or (src_node is bookmark_start)
        is_bookmark_end_copied = is_bookmark_end_copied or (src_node is bookmark_end)

        src_node = src_node.next_sibling

    if src_node is not None:
        parentDestNode.append_child(destDoc.import_node(src_node, True))

    if bookmark_start is not None and not is_bookmark_start_copied:
        dest_bookmark_start = destDoc.import_node(bookmark_start, False)
        # Mimic MS Word in placing bookmark nodes located before a field.
        if parentDestNode.parent_node.can_insert(dest_bookmark_start):
            parentDestNode.insert_previous(dest_bookmark_start)
        else:
            parentDestNode.insert_before(dest_bookmark_start, dest_field_node)

    if bookmark_end is not None and not is_bookmark_end_copied:
        parentDestNode.append_child(destDoc.import_node(bookmark_end, False))

    return dest_field_node


def import_node_to_document(destDoc: DocumentBase, srcNode: Node, initialSrcNode: bool, parentDestNode: CompositeNode) -> Node:
    if srcNode.node_type == NodeType.FormField:
        # Form field is a complex node. Import it in particular manner.
        dest_node = import_form_field_node_to_document(destDoc, srcNode, parentDestNode)
    else:
        # Imports child nodes of the initial source node only.
        dest_node = destDoc.import_node(srcNode, initialSrcNode, ImportFormatMode.KeepSourceFormatting)
        parentDestNode.append_child(dest_node)

    return dest_node


def import_source_node(destDoc: DocumentBase, sourceNode: Node) -> None:

    refer_node_types = HashSetGeneric()
    refer_node_types.add(NodeType.HeaderFooter)
    src_nodes_hierarchy = get_nodes_hierarchy_stack(sourceNode, refer_node_types)
    dest_parent_node = destDoc
    while len(src_nodes_hierarchy) != 0:
        src_node = src_nodes_hierarchy.pop()
        dest_node = import_node_to_document(destDoc, src_node, src_node is sourceNode, dest_parent_node)
        dest_parent_node = dest_node if dest_node.is_composite else None
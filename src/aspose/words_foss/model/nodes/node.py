from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
from aspose.words_foss.model.nodes.node_partial_part_1 import Node_partial_part_1
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.text.inodewithannotationid import INodeWithAnnotationId
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
if TYPE_CHECKING:
    from aspose.words_foss.model.sections.body import Body
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
    from aspose.words_foss.model.tables.cell import Cell
    from aspose.words_foss.model.text.comment import Comment
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.model.text.commentrangestart import CommentRangeStart
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd
    from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.footnotes.footnote import Footnote
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.tables.row import Row
    from aspose.words_foss.model.text.run import Run
    from aspose.words_foss.model.sections.section import Section
    from aspose.words_foss.model.drawing.shape import Shape
    from aspose.words_foss.model.markup.smarttag import SmartTag
    from aspose.words_foss.model.text.specialchar import SpecialChar
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangeend import StructuredDocumentTagRangeEnd
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart
    from aspose.words_foss.model.document.subdocument import SubDocument
    from aspose.words_foss.model.tables.table import Table


class Node(Node_partial_part_1):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, doc: "DocumentBase", /) -> None: ...
    def __init__(self, doc: "DocumentBase" = ..., /) -> None:
        self.__parent_node: Node | None = None
        self.__next_node: Node | None = None
        self.__prev_node: Node | None = None
        self.__custom_node_id: int = 0
        if doc is not ...:
            self.set_document(doc)

    def accept(self, visitor: DocumentVisitor) -> bool:
        raise NotImplementedError

    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return self.clone(isCloneChildren, Node.CommentIdGenerator(self))
        # This creates a node of the correct class and bitwise copies all fields.
        lhs = copy.copy(self)

        # Make the node parentless, but belonging to the document by referencing the document's special null node.
        # The if condition is required for a Document object to work as it has null parent.
        if self.__parent_node is not None:
            lhs.__parent_node = self.document.null_node

        # And will have no siblings.
        lhs.__next_node = None
        lhs.__prev_node = None

        if cloningListener is not None:
            cloningListener.notify_node_cloned(self, lhs)

        return lhs

    @property
    def custom_node_id(self) -> int:
        return self.__custom_node_id

    @custom_node_id.setter
    def custom_node_id(self, value: int) -> None:
        self.__custom_node_id = value

    @property
    def document(self) -> "DocumentBase":
        if self.__parent_node is not None:
            return self.__parent_node.document
        return None

    def fetch_document(self) -> "Document":
        from aspose.words_foss.model.document.document import Document

        doc = self.document
        if isinstance(doc, Document):
            return doc
        raise InvalidOperationException("This operation requires the node to be inside the main document.")

    def fetch_document_or_glossary_main(self) -> "Document":
        from aspose.words_foss.model.document.document import Document

        doc = self.document
        if isinstance(doc, Document):
            return doc
        return doc.main_document

    def get_nearest_sibling(self, isNext: bool) -> Node:
        return self.next_sibling if isNext else self.previous_sibling

    def get_node_id(self) -> str:
        sb = StringBuilder()

        node = self
        while node is not None and node.parent_node is not None:
            index = 0
            n = node.parent_node.first_child
            while n is not None and n is not node:
                index += 1
                n = n.next_sibling
            sb.append_format("{0}{1}", "" if node is self else ".", index)
            node = node.parent_node

        return sb.to_string().strip()

    def get_text(self) -> str:
        return ""

    def get_text_length(self) -> int:
        # C# Length counts UTF-16 code units.
        return len(self.get_text().encode("utf-16-le", "surrogatepass")) // 2

    def get_text_to_builder(self, builder: StringBuilder) -> None:
        builder.append(self.get_text())

    def get_topmost_ancestor(self) -> Node:
        # Return Document if node was deleted.
        if self.parent_node is None:
            return self.document

        node = self
        while node.parent_node is not None:
            node = node.parent_node

        return node

    def has_type(self, *nodeType: NodeType) -> bool:
        for type_ in nodeType:
            if self.node_type == type_:
                return True
        return False

    def is_ancestor_node(self, node: Node) -> bool:
        if node is None:
            raise ArgumentNullException("node")

        n = self.parent_node
        while n is not None and n is not self:
            if n is node:
                return True
            n = n.parent_node
        return False

    @property
    def is_composite(self) -> bool:
        return False

    @property
    def is_first_child(self) -> bool:
        return self.parent_node is None or self is self.parent_node.first_child

    @property
    def is_first_non_zero_length_child(self) -> bool:
        from aspose.words_foss.model.nodes import nodeutil

        node = self.previous_sibling
        while node is not None:
            if not nodeutil.is_zln(node):
                return False
            node = node.previous_sibling

        return True

    @property
    def is_last_child(self) -> bool:
        return self.parent_node is None or self is self.parent_node.last_child

    @property
    def is_last_non_zero_length_child(self) -> bool:
        from aspose.words_foss.model.nodes import nodeutil

        node = self.next_sibling
        while node is not None:
            if not nodeutil.is_zln(node):
                return False
            node = node.next_sibling

        return True

    @property
    def next_node(self) -> Node:
        return self.__next_node

    @next_node.setter
    def next_node(self, value: Node) -> None:
        self.__next_node = value

    @property
    def next_non_annotation_sibling(self) -> Node:
        from aspose.words_foss.model.nodes import nodeutil

        node = self
        while True:
            node = node.next_sibling
            if node is None or not nodeutil.is_cross_structure_annotation(node):
                break

        return node

    @property
    def next_or_parent(self) -> Node:
        return self.next_node if self.next_node is not None else self.parent_node

    @property
    def next_sibling(self) -> Node:
        return self.next_node

    def next_sibling_of_type(self, nodeType: NodeType) -> Node:
        node = self.next_sibling
        while node is not None and nodeType != node.node_type:
            node = node.next_sibling
        return node

    def next_sibling_of_types(self, *nodeTypes: NodeType) -> Node:

        node = self.next_sibling
        while node is not None and not node.has_type(*nodeTypes):
            node = node.next_sibling
        return node

    @property
    def node_type(self) -> NodeType:
        raise NotImplementedError

    @property
    def parent_node(self) -> "CompositeNode":
        # Parent can be null for the document node for example.
        if self.__parent_node is None:
            return None

        # If the parent is the special null node, return simple null to the user.
        if self.__parent_node.node_type == NodeType.Null:
            return None

        return self.__parent_node

    @property
    def prev_node(self) -> Node:
        return self.__prev_node

    @prev_node.setter
    def prev_node(self, value: Node) -> None:
        self.__prev_node = value

    @property
    def previous_non_annotation_sibling(self) -> Node:
        from aspose.words_foss.model.nodes import nodeutil

        node = self
        while True:
            node = node.previous_sibling
            if node is None or not nodeutil.is_cross_structure_annotation(node):
                break

        return node

    def previous_pre_order(self, rootNode: Node) -> Node:
        # For preorder walking, the previous node will be the right-most node
        # in the tree of PreviousSibling of the curNode.
        ret_node = self.previous_sibling
        # So if the previous sibling is not null, go through the tree down to find the right-most node.
        while ret_node is not None:
            last_child = ret_node.last_child if ret_node.is_composite else None
            if last_child is None:
                break
            ret_node = last_child

        # If no previous sibling, the previous node will be the curNode's parentNode.
        if ret_node is None:
            ret_node = self.parent_node

        # If the final retNode is rootNode, consider having walked through the tree.
        if ret_node is rootNode:
            ret_node = None

        return ret_node

    def previous_pre_order_of_type(self, rootNode: Node, nodeType: NodeType) -> Node:
        node = self.previous_pre_order(rootNode)
        while node is not None and node.node_type != nodeType:
            node = node.previous_pre_order(rootNode)
        return node

    @property
    def previous_sibling(self) -> Node:
        return self.prev_node

    def previous_sibling_of_type(self, nodeType: NodeType) -> Node:
        node = self.previous_sibling
        while node is not None and nodeType != node.node_type:
            node = node.previous_sibling
        return node

    def previous_sibling_of_types(self, *nodeTypes: NodeType) -> Node:

        node = self.previous_sibling
        while node is not None and not node.has_type(*nodeTypes):
            node = node.previous_sibling
        return node

    @property
    def range(self) -> "Range":
        from aspose.words_foss.model.text.range import Range

        return Range(self)

    def remove(self) -> None:
        if self.parent_node is None:
            raise InvalidOperationException("Cannot remove because there is no parent.")
        self.parent_node.remove_child(self)

    def set_document(self, doc: "DocumentBase") -> None:
        # RK I guess doc can be null when creating a document node itself.
        self.__parent_node = doc.null_node if doc is not None else None

    def set_parent(self, parentNode: Node) -> None:
        self.__parent_node = parentNode if parentNode is not None else self.document.null_node

    @staticmethod
    def visitor_action_to_bool(action: VisitorAction) -> bool:
        if action == VisitorAction.Continue or action == VisitorAction.SkipThisNode:
            return True
        if action == VisitorAction.Stop:
            return False
        raise InvalidOperationException("Unknown visitor action.")

    class CommentIdGenerator(INodeCloningListener):
        def __init__(self, cloningNode: Node) -> None:
            self.__cloning_node: Node = cloningNode
            self.__comment_id_map: dict[int, int] | None = None

        def notify_node_cloned(self, source: Node, clone: Node) -> None:
            # Do nothing if Clone is called for a comment or comment range node. Can replace Id if all comment
            # nodes are children of the cloning node.
            if source is self.__cloning_node:
                return

            if (clone.node_type != NodeType.Comment and
                    clone.node_type != NodeType.CommentRangeStart and
                    clone.node_type != NodeType.CommentRangeEnd):
                return

            annotation: INodeWithAnnotationId = clone

            if self.__comment_id_map is None:
                self.__comment_id_map = {}

            if annotation.id_internal in self.__comment_id_map:
                new_id = self.__comment_id_map[annotation.id_internal]
            else:
                new_id = clone.document.get_next_annotation_id()
                self.__comment_id_map[annotation.id_internal] = new_id

            annotation.id_internal = new_id

            if annotation.parent_id_internal in self.__comment_id_map:
                annotation.parent_id_internal = self.__comment_id_map[annotation.parent_id_internal]

    def as_body(self) -> Body:
        """This object as Body, None if it is not one."""
        from aspose.words_foss.model.sections.body import Body
        return self if isinstance(self, Body) else None

    def as_bookmark_end(self) -> BookmarkEnd:
        """This object as BookmarkEnd, None if it is not one."""
        from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
        return self if isinstance(self, BookmarkEnd) else None

    def as_bookmark_start(self) -> BookmarkStart:
        """This object as BookmarkStart, None if it is not one."""
        from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
        return self if isinstance(self, BookmarkStart) else None

    def as_building_block(self) -> BuildingBlock:
        """This object as BuildingBlock, None if it is not one."""
        from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
        return self if isinstance(self, BuildingBlock) else None

    def as_cell(self) -> Cell:
        """This object as Cell, None if it is not one."""
        from aspose.words_foss.model.tables.cell import Cell
        return self if isinstance(self, Cell) else None

    def as_comment(self) -> Comment:
        """This object as Comment, None if it is not one."""
        from aspose.words_foss.model.text.comment import Comment
        return self if isinstance(self, Comment) else None

    def as_comment_range_end(self) -> CommentRangeEnd:
        """This object as CommentRangeEnd, None if it is not one."""
        from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
        return self if isinstance(self, CommentRangeEnd) else None

    def as_comment_range_start(self) -> CommentRangeStart:
        """This object as CommentRangeStart, None if it is not one."""
        from aspose.words_foss.model.text.commentrangestart import CommentRangeStart
        return self if isinstance(self, CommentRangeStart) else None

    def as_composite_node(self) -> CompositeNode:
        """This object as CompositeNode, None if it is not one."""
        from aspose.words_foss.model.nodes.compositenode import CompositeNode
        return self if isinstance(self, CompositeNode) else None

    def as_document(self) -> Document:
        """This object as Document, None if it is not one."""
        from aspose.words_foss.model.document.document import Document
        return self if isinstance(self, Document) else None

    def as_editable_range_end(self) -> EditableRangeEnd:
        """This object as EditableRangeEnd, None if it is not one."""
        from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd
        return self if isinstance(self, EditableRangeEnd) else None

    def as_editable_range_start(self) -> EditableRangeStart:
        """This object as EditableRangeStart, None if it is not one."""
        from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart
        return self if isinstance(self, EditableRangeStart) else None

    def as_field_end(self) -> FieldEnd:
        """This object as FieldEnd, None if it is not one."""
        from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
        return self if isinstance(self, FieldEnd) else None

    def as_field_separator(self) -> FieldSeparator:
        """This object as FieldSeparator, None if it is not one."""
        from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
        return self if isinstance(self, FieldSeparator) else None

    def as_field_start(self) -> FieldStart:
        """This object as FieldStart, None if it is not one."""
        from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
        return self if isinstance(self, FieldStart) else None

    def as_footnote(self) -> Footnote:
        """This object as Footnote, None if it is not one."""
        from aspose.words_foss.model.footnotes.footnote import Footnote
        return self if isinstance(self, Footnote) else None

    def as_form_field(self) -> FormField:
        """This object as FormField, None if it is not one."""
        from aspose.words_foss.model.fields.formfields.formfield import FormField
        return self if isinstance(self, FormField) else None

    def as_glossary_document(self) -> GlossaryDocument:
        """This object as GlossaryDocument, None if it is not one."""
        from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
        return self if isinstance(self, GlossaryDocument) else None

    def as_group_shape(self) -> GroupShape:
        """This object as GroupShape, None if it is not one."""
        from aspose.words_foss.model.drawing.groupshape import GroupShape
        return self if isinstance(self, GroupShape) else None

    def as_header_footer(self) -> HeaderFooter:
        """This object as HeaderFooter, None if it is not one."""
        from aspose.words_foss.model.sections.headerfooter import HeaderFooter
        return self if isinstance(self, HeaderFooter) else None

    def as_office_math(self) -> OfficeMath:
        """This object as OfficeMath, None if it is not one."""
        from aspose.words_foss.model.math.officemath import OfficeMath
        return self if isinstance(self, OfficeMath) else None

    def as_paragraph(self) -> Paragraph:
        """This object as Paragraph, None if it is not one."""
        from aspose.words_foss.model.text.paragraph import Paragraph
        return self if isinstance(self, Paragraph) else None

    def as_row(self) -> Row:
        """This object as Row, None if it is not one."""
        from aspose.words_foss.model.tables.row import Row
        return self if isinstance(self, Row) else None

    def as_run(self) -> Run:
        """This object as Run, None if it is not one."""
        from aspose.words_foss.model.text.run import Run
        return self if isinstance(self, Run) else None

    def as_section(self) -> Section:
        """This object as Section, None if it is not one."""
        from aspose.words_foss.model.sections.section import Section
        return self if isinstance(self, Section) else None

    def as_shape(self) -> Shape:
        """This object as Shape, None if it is not one."""
        from aspose.words_foss.model.drawing.shape import Shape
        return self if isinstance(self, Shape) else None

    def as_smart_tag(self) -> SmartTag:
        """This object as SmartTag, None if it is not one."""
        from aspose.words_foss.model.markup.smarttag import SmartTag
        return self if isinstance(self, SmartTag) else None

    def as_special_char(self) -> SpecialChar:
        """This object as SpecialChar, None if it is not one."""
        from aspose.words_foss.model.text.specialchar import SpecialChar
        return self if isinstance(self, SpecialChar) else None

    def as_structured_document_tag(self) -> StructuredDocumentTag:
        """This object as StructuredDocumentTag, None if it is not one."""
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        return self if isinstance(self, StructuredDocumentTag) else None

    def as_structured_document_tag_range_end(self) -> StructuredDocumentTagRangeEnd:
        """This object as StructuredDocumentTagRangeEnd, None if it is not one."""
        from aspose.words_foss.model.markup.sdt.structureddocumenttagrangeend import StructuredDocumentTagRangeEnd
        return self if isinstance(self, StructuredDocumentTagRangeEnd) else None

    def as_structured_document_tag_range_start(self) -> StructuredDocumentTagRangeStart:
        """This object as StructuredDocumentTagRangeStart, None if it is not one."""
        from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart
        return self if isinstance(self, StructuredDocumentTagRangeStart) else None

    def as_sub_document(self) -> SubDocument:
        """This object as SubDocument, None if it is not one."""
        from aspose.words_foss.model.document.subdocument import SubDocument
        return self if isinstance(self, SubDocument) else None

    def as_table(self) -> Table:
        """This object as Table, None if it is not one."""
        from aspose.words_foss.model.tables.table import Table
        return self if isinstance(self, Table) else None


from inspect import getattr_static as _static

Node.__init__ = _api.keywords(_static(Node, '__init__'), False, [[], ['doc']])
Node.clone = _api.keywords(_static(Node, 'clone'), False, [['isCloneChildren'], ['isCloneChildren', 'cloningListener']])
Node.previous_pre_order = _api.keywords(_static(Node, 'previous_pre_order'), False, [['rootNode']])

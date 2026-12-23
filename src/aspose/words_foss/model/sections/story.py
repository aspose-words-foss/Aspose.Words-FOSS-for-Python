from __future__ import annotations
from typing import overload
from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.sections.istory import IStory
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraphcollection import ParagraphCollection
    from aspose.words_foss.model.drawing.shapecollection import ShapeCollection
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.tables.tablecollection import TableCollection
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    ParagraphCollection = _lazy_import(globals(), 'ParagraphCollection', 'aspose.words_foss.model.text.paragraphcollection', 'ParagraphCollection')
    ShapeCollection = _lazy_import(globals(), 'ShapeCollection', 'aspose.words_foss.model.drawing.shapecollection', 'ShapeCollection')
    TableCollection = _lazy_import(globals(), 'TableCollection', 'aspose.words_foss.model.tables.tablecollection', 'TableCollection')


class Story(CompositeNode, IStory):
    def __init__(self, doc: DocumentBase, storyType: StoryType) -> None:
        super().__init__(doc)
        self.__paragraphs: ParagraphCollection = None
        self.__tables: TableCollection = None
        self.__shapes: ShapeCollection = None
        self.__structured_document_tags: 'StructuredDocumentTagCollection' = None
        self.__story_type = storyType

    def append_paragraph(self, text: str) -> 'Paragraph':
        from aspose.words_foss.model.text.paragraph import Paragraph
        para = Paragraph(self.document)
        self.append_child(para)

        if stringutil.has_chars(text):
            para.append_child(Run(self.document, text))

        return para

    def can_insert(self, newChild: Node) -> bool:
        return nodeutil.is_block_level_node(newChild)

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        lhs = CompositeNode.clone(self, isCloneChildren, cloningListener)
        lhs.__paragraphs = None
        lhs.__tables = None
        lhs.__shapes = None
        return lhs

    def delete_shapes(self) -> None:
        group_shapes = self.get_child_nodes(NodeType.GroupShape, True)
        group_shapes.clear()

        shapes = self.get_child_nodes(NodeType.Shape, True)
        shapes.clear()

    @property
    def first_paragraph(self) -> 'Paragraph':
        return self.get_child(NodeType.Paragraph, 0, False)

    @property
    def is_section_break(self) -> bool:
        return self.has_one_child_only and (self.last_child.get_text() == controlchar.SectionBreak)

    @property
    def last_paragraph(self) -> 'Paragraph':
        return self.get_child(NodeType.Paragraph, -1, False)

    @property
    def paragraphs(self) -> ParagraphCollection:
        if self.__paragraphs is None:
            self.__paragraphs = ParagraphCollection(self)
        return self.__paragraphs

    @property
    def shapes(self) -> ShapeCollection:
        if self.__shapes is None:
            self.__shapes = ShapeCollection(self)
        return self.__shapes

    @property
    def story_type(self) -> StoryType:
        return self.__story_type

    @property
    def structured_document_tags(self) -> 'StructuredDocumentTagCollection':
        from aspose.words_foss.model.markup.sdt.structureddocumenttagcollection import StructuredDocumentTagCollection
        if self.__structured_document_tags is None:
            self.__structured_document_tags = StructuredDocumentTagCollection(self)
        return self.__structured_document_tags

    @property
    def tables(self) -> TableCollection:
        if self.__tables is None:
            self.__tables = TableCollection(self)
        return self.__tables


from inspect import getattr_static as _static

Story.__init__ = _api.keywords(_static(Story, '__init__'), False, [['doc', 'storyType']])
Story.clone = _api.keywords(_static(Story, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])

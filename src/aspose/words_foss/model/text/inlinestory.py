from __future__ import annotations

from typing import overload

from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.text.iinline import IInline
from aspose.words_foss.model.sections.istory import IStory
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.document import wordutil
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraphcollection import ParagraphCollection
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.tables.tablecollection import TableCollection
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    ParagraphCollection = _lazy_import(globals(), 'ParagraphCollection', 'aspose.words_foss.model.text.paragraphcollection', 'ParagraphCollection')
    TableCollection = _lazy_import(globals(), 'TableCollection', 'aspose.words_foss.model.tables.tablecollection', 'TableCollection')


class InlineStory(CompositeNode, IInline, IStory):
    def __init__(self, doc: DocumentBase, runPr: RunPr) -> None:
        self.__font: Font = None
        self.__paragraphs: ParagraphCollection = None
        self.__tables: TableCollection = None
        super().__init__(doc)
        if runPr is None:
            raise ArgumentNullException("runPr")
        self.run_pr = runPr

    def can_insert(self, newChild: Node) -> bool:
        return nodeutil.is_block_level_node(newChild)

    def clear_run_attrs(self) -> None:
        self.run_pr.clear()

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        lhs = super().clone(isCloneChildren, cloningListener)
        lhs.run_pr = attrcollectionextension.clone(self.run_pr)
        lhs.__font = None
        lhs.__paragraphs = None
        lhs.__tables = None
        return lhs

    @property
    def document_i_inline(self) -> DocumentBase:
        return self.document

    def ensure_minimum(self) -> None:
        wordutil.ensure_non_empty_story(self)

    def fetch_inherited_run_attr(self, fontAttr: int) -> object:
        return inlinehelper.fetch_inherited_attr(self, fontAttr)

    @property
    def first_paragraph(self) -> Paragraph:
        return self.get_child(NodeType.Paragraph, 0, False)

    @property
    def font(self) -> Font:
        if self.__font is None:
            self.__font = Font(self, self.document)
        return self.__font

    @overload
    def get_direct_run_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self.run_pr.get_direct_attr(key)
        return self.run_pr.get_direct_attr(key, revisionsView)

    def get_expanded_run_pr(self, flags: RunPrExpandFlags) -> RunPr:
        return inlinehelper.get_expanded_run_pr(self, flags)

    def get_expanded_run_pr_i_inline(self, flags: RunPrExpandFlags) -> RunPr:
        return inlinehelper.get_expanded_run_pr(self, flags)

    @property
    def is_delete_revision(self) -> bool:
        return inlinehelper.is_delete_revision(self)

    @property
    def is_insert_revision(self) -> bool:
        return inlinehelper.is_insert_revision(self)

    @property
    def is_move_from_revision(self) -> bool:
        return inlinehelper.is_move_from_revision(self)

    @property
    def is_move_to_revision(self) -> bool:
        return inlinehelper.is_move_to_revision(self)

    @property
    def last_paragraph(self) -> Paragraph:
        return self.get_child(NodeType.Paragraph, -1, False)

    @property
    def paragraphs(self) -> ParagraphCollection:
        if self.__paragraphs is None:
            self.__paragraphs = ParagraphCollection(self)
        return self.__paragraphs

    @property
    def parent_paragraph(self) -> Paragraph:
        return self.get_ancestor(NodeType.Paragraph)

    @property
    def parent_paragraph_i_inline(self) -> Paragraph:
        return self.parent_paragraph

    def remove_run_attr(self, key: int) -> None:
        self.run_pr.remove(key)

    @property
    def run_pr(self) -> RunPr:
        return self.__run_pr

    @run_pr.setter
    def run_pr(self, value: RunPr) -> None:
        self.__run_pr = value

    @property
    def run_pr_i_inline(self) -> RunPr:
        return self.run_pr

    @run_pr_i_inline.setter
    def run_pr_i_inline(self, value: RunPr) -> None:
        self.run_pr = value

    def set_run_attr(self, fontAttr: int, value: object) -> None:
        self.run_pr.set_attr(fontAttr, value)

    def set_run_pr_internal(self, runPr: RunPr) -> None:
        self.run_pr = runPr

    @property
    def story_type(self) -> StoryType:
        raise NotImplementedError

    @property
    def tables(self) -> TableCollection:
        if self.__tables is None:
            self.__tables = TableCollection(self)
        return self.__tables


from inspect import getattr_static as _static

InlineStory.__init__ = _api.keywords(_static(InlineStory, '__init__'), False, [['doc', 'runPr']])
InlineStory.clone = _api.keywords(_static(InlineStory, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])

from __future__ import annotations
from aspose.words_foss.model.math.officemath_partial_part_1 import OfficeMath_partial_part_1
from typing import overload


from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.text.iinline import IInline
from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class OfficeMath(OfficeMath_partial_part_1, CompositeNode, IInline, ITrackableNode):
    @overload
    def __init__(self, doc: DocumentBase, mathObject: 'MathObject', runPr: RunPr, /) -> None: ...

    @overload
    def __init__(self, doc: DocumentBase, mathObject: 'MathObject', /) -> None: ...

    def __init__(self, doc: DocumentBase, mathObject: 'MathObject', runPr: RunPr = ..., /) -> None:
        self.__math_object: 'MathObject' = None
        self.__run_pr: RunPr = None
        self.__equation_xml_encoding: Encoding = None
        self.__is_converted_from_ruby: bool = False
        self.__is_converted_from_eq: bool = False
        self.__displacement: int = 0
        if runPr is ...:
            runPr = RunPr()
        CompositeNode.__init__(self, doc)
        self.__math_object = mathObject
        if runPr is None:
            raise ArgumentNullException("runPr")
        self.__run_pr = runPr

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_office_math_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_office_math_start(self)

    def clear_run_attrs(self) -> None:
        self.__run_pr.clear()

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...

    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        lhs = CompositeNode.clone(self, isCloneChildren, cloningListener)
        lhs.__run_pr = attrcollectionextension.clone(self.__run_pr)
        lhs.__math_object = attrcollectionextension.clone(self.__math_object)
        return lhs

    @property
    def delete_revision(self) -> EditRevision:
        return self.run_pr.delete_revision

    @delete_revision.setter
    def delete_revision(self, value: EditRevision) -> None:
        self.run_pr.delete_revision = value

    @property
    def displacement(self) -> int:
        return self.__displacement

    @displacement.setter
    def displacement(self, value: int) -> None:
        self.__displacement = value

    @property
    def document_i_inline(self) -> DocumentBase:
        return Node.document.fget(self)

    @property
    def equation_xml_encoding(self) -> Encoding:
        return self.__equation_xml_encoding

    @equation_xml_encoding.setter
    def equation_xml_encoding(self, value: Encoding) -> None:
        self.__equation_xml_encoding = value

    def fetch_inherited_run_attr(self, fontAttr: int) -> object:
        return inlinehelper.fetch_inherited_attr(self, fontAttr)

    @overload
    def get_direct_run_attr(self, key: int, /) -> object: ...

    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...

    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self.__run_pr.get_direct_attr(key)
        return self.__run_pr.get_direct_attr(key, revisionsView)

    def get_expanded_run_pr_i_inline(self, flags: RunPrExpandFlags) -> RunPr:
        return inlinehelper.get_expanded_run_pr(self, flags)

    def get_top_level_office_math(self) -> 'OfficeMath':
        parent_math = self.parent_node
        if not isinstance(parent_math, OfficeMath):
            return self
        return parent_math.get_top_level_office_math()

    @property
    def insert_revision(self) -> EditRevision:
        return self.run_pr.insert_revision

    @insert_revision.setter
    def insert_revision(self, value: EditRevision) -> None:
        self.run_pr.insert_revision = value

    @property
    def is_converted_from_eq(self) -> bool:
        return self.__is_converted_from_eq

    @is_converted_from_eq.setter
    def is_converted_from_eq(self, value: bool) -> None:
        self.__is_converted_from_eq = value

    @property
    def is_converted_from_ruby(self) -> bool:
        return self.__is_converted_from_ruby

    @is_converted_from_ruby.setter
    def is_converted_from_ruby(self, value: bool) -> None:
        self.__is_converted_from_ruby = value

    @property
    def is_top_level(self) -> bool:
        return (self.parent_node is not None) and (self.parent_node.node_type != NodeType.OfficeMath)

    @property
    def math_object(self) -> 'MathObject':
        return self.__math_object

    @math_object.setter
    def math_object(self, value: 'MathObject') -> None:
        self.__math_object = value

    @property
    def move_from_revision(self) -> MoveRevision:
        return self.run_pr.move_from_revision

    @move_from_revision.setter
    def move_from_revision(self, value: MoveRevision) -> None:
        self.run_pr.move_from_revision = value

    @property
    def move_to_revision(self) -> MoveRevision:
        return self.run_pr.move_to_revision

    @move_to_revision.setter
    def move_to_revision(self, value: MoveRevision) -> None:
        self.run_pr.move_to_revision = value

    @property
    def node_type(self) -> NodeType:
        return NodeType.OfficeMath

    @property
    def parent_paragraph(self) -> Paragraph:
        return self.get_ancestor(NodeType.Paragraph)

    @property
    def parent_paragraph_i_inline(self) -> Paragraph:
        return self.parent_paragraph

    def remove_move_revisions(self) -> None:
        self.run_pr.remove(revisionattr.MoveFromRevision)
        self.run_pr.remove(revisionattr.MoveToRevision)

    def remove_run_attr(self, key: int) -> None:
        self.__run_pr.remove(key)

    @property
    def run_pr(self) -> RunPr:
        return self.__run_pr

    @property
    def run_pr_i_inline(self) -> RunPr:
        return self.__run_pr

    @run_pr_i_inline.setter
    def run_pr_i_inline(self, value: RunPr) -> None:
        self.__run_pr = value

    def set_run_attr(self, fontAttr: int, value: object) -> None:
        self.__run_pr.set_attr(fontAttr, value)

    def __str__(self) -> str:
        return self.to_string()


from inspect import getattr_static as _static

OfficeMath.__init__ = _api.keywords(_static(OfficeMath, '__init__'), False, [['doc', 'mathObject', 'runPr'], ['doc', 'mathObject']])
OfficeMath.clone = _api.keywords(_static(OfficeMath, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])

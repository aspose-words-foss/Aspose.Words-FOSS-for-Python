from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.text.inline import Inline
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.node import Node
else:
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.runpr import RunPr


class SpecialChar(Inline):

    def __init__(self, doc: DocumentBase, ch: str, runPr: 'RunPr') -> None:
        super().__init__(doc, runPr)
        self.__char: str = ch
        self.__text: str = ch

    def accept(self, visitor: DocumentVisitor) -> bool:
        return Node.visitor_action_to_bool(visitor.visit_special_char(self))

    @property
    def char(self) -> str:
        return self.__char

    def get_text(self) -> str:
        return self.__text

    @property
    def node_type(self) -> NodeType:
        return NodeType.SpecialChar


from inspect import getattr_static as _static

SpecialChar.__init__ = _api.keywords(_static(SpecialChar, '__init__'), False, [['doc', 'ch', 'runPr']])

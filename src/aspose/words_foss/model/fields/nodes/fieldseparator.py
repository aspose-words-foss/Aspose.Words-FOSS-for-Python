from __future__ import annotations
from typing import overload

from aspose.words_foss.model.text.controlchar import FieldSeparatorChar
from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject
    from aspose.words_foss.model.text.runpr import RunPr
else:
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')


class FieldSeparator(FieldChar):
    @overload
    def __init__(self, doc: DocumentBase, runPr: RunPr, type: FieldType, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, runPr: RunPr, type: FieldType, oleObject: OleObject, /) -> None: ...
    def __init__(self, doc: DocumentBase, runPr: RunPr, type: FieldType, oleObject: OleObject = ..., /) -> None:
        super().__init__(doc, FieldSeparatorChar, runPr, type)
        if oleObject is ...:
            self.__ole_object = None
        else:
            self.__ole_object = oleObject

    def accept(self, visitor: DocumentVisitor) -> bool:
        return Node.visitor_action_to_bool(visitor.visit_field_separator(self))

    @property
    def node_type(self) -> NodeType:
        return NodeType.FieldSeparator

    @property
    def ole_object(self) -> OleObject:
        return self.__ole_object


from inspect import getattr_static as _static

FieldSeparator.__init__ = _api.keywords(_static(FieldSeparator, '__init__'), False, [['doc', 'runPr', 'type'], ['doc', 'runPr', 'type', 'oleObject']])

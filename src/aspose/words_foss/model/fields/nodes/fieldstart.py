from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.model.text.runpr import RunPr


class FieldStart(FieldChar):
    def __init__(self, doc: DocumentBase, runPr: RunPr, type: FieldType) -> None:
        super().__init__(doc, controlchar.FieldStartChar, runPr, type)
        self.__field_data = None

    def accept(self, visitor: DocumentVisitor) -> bool:
        from aspose.words_foss.model.nodes import node as node_mod

        return node_mod.Node.visitor_action_to_bool(visitor.visit_field_start(self))

    @property
    def field_data(self) -> list[int]:
        return self.__field_data

    @field_data.setter
    def field_data(self, value: list[int]) -> None:
        if isinstance(value, (bytes, bytearray, memoryview)):
            value = list(value)
        self.__field_data = value

    def find_form_field(self) -> FormField:
        from aspose.words_foss.model.nodes.navigation import documentposition

        level = 0
        position = documentposition.DocumentPosition.create_position_after(self)

        while True:
            if not position.move(None, True, True, True, False, False):
                return None

            node = position.node
            node_type = node.node_type

            if node_type == NodeType.FieldStart:
                level += 1
            elif node_type == NodeType.FieldSeparator:
                if level == 0:
                    return None
            elif node_type == NodeType.FieldEnd:
                if level == 0:
                    return None
                level -= 1
            elif node_type == NodeType.FormField:
                if level == 0:
                    return node

    @property
    def form_field(self) -> FormField:
        from aspose.words_foss.model.fields import fieldutil

        return self.find_form_field()

    @property
    def node_type(self) -> NodeType:
        return NodeType.FieldStart

    field_data = _api.as_bytes(field_data)


from inspect import getattr_static as _static

FieldStart.__init__ = _api.keywords(_static(FieldStart, '__init__'), False, [['doc', 'runPr', 'type']])

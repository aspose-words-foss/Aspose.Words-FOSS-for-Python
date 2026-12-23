from __future__ import annotations
from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.nodes import node
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.revisions.fieldnumberrevision import FieldNumberRevision
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.text.runpr import RunPr
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    node = _lazy_import(globals(), 'node', 'aspose.words_foss.model.nodes', 'node')


class FieldEnd(FieldChar):
    def __init__(self, doc: DocumentBase, runPr: RunPr, type: FieldType, hasSeparator: bool) -> None:
        super().__init__(doc, controlchar.FieldEndChar, runPr, type)
        self.__has_separator = hasSeparator

    def accept(self, visitor: DocumentVisitor) -> bool:
        return node.Node.visitor_action_to_bool(visitor.visit_field_end(self))

    @property
    def has_separator(self) -> bool:
        return self.__has_separator

    @has_separator.setter
    def has_separator(self, value: bool) -> None:
        self.__has_separator = value

    @property
    def node_type(self) -> NodeType:
        return NodeType.FieldEnd

    @property
    def number_revision(self) -> FieldNumberRevision:
        return self.run_pr.number_revision

    @number_revision.setter
    def number_revision(self, value: FieldNumberRevision) -> None:
        self.run_pr.number_revision = value

    def set_has_separator(self, value: bool) -> None:
        self.has_separator = value


from inspect import getattr_static as _static

FieldEnd.__init__ = _api.keywords(_static(FieldEnd, '__init__'), False, [['doc', 'runPr', 'type', 'hasSeparator']])

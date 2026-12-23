from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor


class SubDocument(Node):
    def __init__(self, doc: 'DocumentBase', fileName: str) -> None:
        super().__init__(doc)
        self.__file_name: str = ''
        self.file_name = fileName

    def accept(self, visitor: 'DocumentVisitor') -> bool:
        return Node.visitor_action_to_bool(visitor.visit_sub_document(self))

    @property
    def file_name(self) -> str:
        return self.__file_name

    @file_name.setter
    def file_name(self, value: str) -> None:
        argumentutil.check_has_chars(value, "fileName")
        self.__file_name = value

    @property
    def node_type(self) -> NodeType:
        return NodeType.SubDocument

    @overload
    def to_string(self) -> str: ...
    @overload
    def to_string(self, saveFormat: 'SaveFormat', /) -> str: ...
    @overload
    def to_string(self, saveOptions: 'SaveOptions', /) -> str: ...
    def to_string(self, saveFormat: 'SaveFormat | SaveOptions' = ..., /) -> str:
        if saveFormat is Ellipsis:
            return "{0} '{1}'".format(Node.to_string(self), self.__file_name)
        return Node.to_string(self, saveFormat)

    def __str__(self) -> str:
        return self.to_string()


from inspect import getattr_static as _static

SubDocument.__init__ = _api.keywords(_static(SubDocument, '__init__'), False, [['doc', 'fileName']])
SubDocument.to_string = _api.keywords(_static(SubDocument, 'to_string'), False, [[], ['saveFormat'], ['saveOptions']])

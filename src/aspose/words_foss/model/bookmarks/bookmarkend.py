from __future__ import annotations
from typing import overload

from aspose.words_foss.model.bookmarks.ibookmarknode import IBookmarkNode
from aspose.words_foss.model.nodes.idisplaceablebycustomxml import IDisplaceableByCustomXml
from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')


class BookmarkEnd(Node, IBookmarkNode, IDisplaceableByCustomXml):
    @overload
    def __init__(self, doc: 'DocumentBase', name: str, /) -> None: ...
    @overload
    def __init__(self, doc: 'DocumentBase', /) -> None: ...
    def __init__(self, doc: 'DocumentBase', name: str = ..., /) -> None:
        super().__init__(doc)
        self.__name: str = ''
        self.__displaced_by: DisplacedByType = DisplacedByType.Unspecified
        if name is not ...:
            argumentutil.check_not_null(name, 'name')
            self.__name = name

    def accept(self, visitor: DocumentVisitor) -> bool:
        return Node.visitor_action_to_bool(visitor.visit_bookmark_end(self))

    @property
    def displaced_by(self) -> DisplacedByType:
        return self.__displaced_by

    @displaced_by.setter
    def displaced_by(self, value: DisplacedByType) -> None:
        self.__displaced_by = value

    @property
    def displaced_by_custom_xml(self) -> DisplacedByType:
        return self.__displaced_by

    @displaced_by_custom_xml.setter
    def displaced_by_custom_xml(self, value: DisplacedByType) -> None:
        self.__displaced_by = value

    def get_name_internal(self) -> str:
        return self.__name

    @property
    def name(self) -> str:
        return self.get_name_internal()

    @name.setter
    def name(self, value: str) -> None:
        self.set_name_internal(value)

    @property
    def node_type(self) -> NodeType:
        return NodeType.BookmarkEnd

    def set_name_internal(self, name: str) -> None:
        argumentutil.check_not_null(name, 'name')
        self.__name = name

    @overload
    def to_string(self) -> str: ...
    @overload
    def to_string(self, saveFormat: 'SaveFormat', /) -> str: ...
    @overload
    def to_string(self, saveOptions: 'SaveOptions', /) -> str: ...
    def to_string(self, saveFormat: 'SaveFormat | SaveOptions' = ..., /) -> str:
        if saveFormat is ...:
            return '{} <{}>'.format(Node.to_string(self), self.__name)
        return Node.to_string(self, saveFormat)

    def __str__(self) -> str:
        return self.to_string()


from inspect import getattr_static as _static

BookmarkEnd.__init__ = _api.keywords(_static(BookmarkEnd, '__init__'), False, [['doc', 'name'], ['doc']])
BookmarkEnd.to_string = _api.keywords(_static(BookmarkEnd, 'to_string'), False, [[], ['saveFormat'], ['saveOptions']])

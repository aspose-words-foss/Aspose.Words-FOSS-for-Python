from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.bookmarks.ibookmarknode import IBookmarkNode
from aspose.words_foss.model.nodes.idisplaceablebycustomxml import IDisplaceableByCustomXml
from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor


class BookmarkStart(Node, IBookmarkNode, IDisplaceableByCustomXml):
    @overload
    def __init__(self, doc: DocumentBase, name: str, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, name: str, flags: int, /) -> None: ...
    def __init__(self, doc: DocumentBase, name: str = ..., flags: int = ..., /) -> None:
        Node.__init__(self, doc)
        self.__name = ""
        self.__flags = 0
        self.__displaced_by = DisplacedByType.Unspecified
        if name is ...:
            return
        argumentutil.check_not_null(name, "name")
        self.__name = name
        if flags is not ...:
            self.__flags = flags

    def accept(self, visitor: DocumentVisitor) -> bool:
        return Node.visitor_action_to_bool(visitor.visit_bookmark_start(self))

    @property
    def bookmark(self) -> Bookmark:
        from aspose.words_foss.model.bookmarks.bookmark import Bookmark
        return Bookmark(self)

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

    @property
    def first_column(self) -> int:
        return (self.__flags & 0x007F) if self.is_column else -1

    @first_column.setter
    def first_column(self, value: int) -> None:
        new_value = self.__flags
        new_value &= ~0x007F
        new_value |= (value & 0x007F)
        # Sets the flag indicating this is a table column bookmark.
        new_value |= 0x8000
        self.__flags = new_value

    @property
    def flags(self) -> int:
        return self.__flags

    def get_name_internal(self) -> str:
        return self.__name

    def get_text(self) -> str:
        return ""

    @property
    def is_column(self) -> bool:
        return (self.__flags & 0x8000) == 0x8000

    @property
    def last_column(self) -> int:
        # The flags contains the zero-based index of the first column beyond the end of the table column range
        # associated with the bookmark.
        return (((self.__flags & 0x7F00) >> 8) - 1) if self.is_column else -1

    @last_column.setter
    def last_column(self, value: int) -> None:
        new_value = self.__flags
        new_value &= ~0x7F00
        # Put value + 1, i.e. index of a column beyond the last column of the column range associated with
        # the bookmark.
        new_value |= (((value + 1) & 0x007F) << 8)
        # Sets the flag indicating this is a table column bookmark.
        new_value |= 0x8000
        self.__flags = new_value

    @property
    def name(self) -> str:
        return self.get_name_internal()

    @name.setter
    def name(self, value: str) -> None:
        self.set_name_internal(value)

    @property
    def node_type(self) -> NodeType:
        return NodeType.BookmarkStart

    def set_name_internal(self, name: str) -> None:
        argumentutil.check_not_null(name, "name")
        self.__name = name

    @overload
    def to_string(self) -> str: ...
    @overload
    def to_string(self, saveFormat: SaveFormat, /) -> str: ...
    @overload
    def to_string(self, saveOptions: SaveOptions, /) -> str: ...
    def to_string(self, saveFormat: SaveFormat | SaveOptions = ..., /) -> str:
        if saveFormat is not ...:
            return Node.to_string(self, saveFormat)
        flags_text = "" if self.__flags == 0 else ":" + str(self.__flags)
        return Node.to_string(self) + " <" + self.__name + flags_text + ">"

    def __str__(self) -> str:
        return self.to_string()


from inspect import getattr_static as _static

BookmarkStart.__init__ = _api.keywords(_static(BookmarkStart, '__init__'), False, [['doc', 'name'], ['doc'], ['doc', 'name', 'flags']])
BookmarkStart.to_string = _api.keywords(_static(BookmarkStart, 'to_string'), False, [[], ['saveFormat'], ['saveOptions']])

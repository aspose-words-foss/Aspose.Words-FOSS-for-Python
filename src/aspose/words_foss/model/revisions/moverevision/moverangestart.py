from __future__ import annotations
import datetime

from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.nodes.idisplaceablebycustomxml import IDisplaceableByCustomXml
from aspose.words_foss.model.text.inodewithannotationid import INodeWithAnnotationId
from aspose.words_foss.model.nodes.node import Node
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.document.documentbase import DocumentBase


class MoveRangeStart(Node, INodeWithAnnotationId, IDisplaceableByCustomXml):
    def __init__(self, doc: DocumentBase, id: int, author: str, name: str, dateTime: datetime.datetime, displacedBy: DisplacedByType) -> None:
        super().__init__(doc)
        self.__id = id
        self.__author = author
        self.__name = name
        self.__date = dateTime
        self.__displaced_by = displacedBy
        self.__flags = 0

    @property
    def author(self) -> str:
        return self.__author

    @author.setter
    def author(self, value: str) -> None:
        self.__author = value

    @property
    def date(self) -> datetime.datetime:
        return self.__date

    @date.setter
    def date(self, value: datetime.datetime) -> None:
        self.__date = value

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
        return self.__flags & 0x007F

    @first_column.setter
    def first_column(self, value: int) -> None:
        new_value = self.__flags
        new_value &= ~0x007F
        new_value |= value & 0x007F
        # Sets the flag indicating this is a table column move range.
        new_value |= 0x8000
        self.__flags = new_value

    @property
    def flags(self) -> int:
        return self.__flags

    @flags.setter
    def flags(self, value: int) -> None:
        self.__flags = value

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    @property
    def id_internal(self) -> int:
        return self.__id

    @id_internal.setter
    def id_internal(self, value: int) -> None:
        self.__id = value

    @property
    def is_column(self) -> bool:
        return (self.__flags & 0x8000) == 0x8000

    @property
    def last_column(self) -> int:
        # The flags contains the zero-based index of the first column beyond the end of the table column range
        # associated with the move range.
        return ((self.__flags & 0x7F00) >> 8) - 1

    @last_column.setter
    def last_column(self, value: int) -> None:
        new_value = self.__flags
        new_value &= ~0x7F00
        # Put value + 1, i.e. index of a column beyond the last column of the column range associated with
        # the move range.
        new_value |= ((value + 1) & 0x007F) << 8
        # Sets the flag indicating this is a table column move range.
        new_value |= 0x8000
        self.__flags = new_value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def parent_id_internal(self) -> int:
        return Comment.NoParent

    @parent_id_internal.setter
    def parent_id_internal(self, value: int) -> None:
        pass
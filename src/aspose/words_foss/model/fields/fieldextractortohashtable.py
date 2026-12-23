from __future__ import annotations
from typing import overload

from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.nodes.node import Node
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class FieldExtractorToHashtable(FieldExtractor):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, type: NodeType, /) -> None: ...
    def __init__(self, type: NodeType = ..., /) -> None:
        if type is ...:
            type = NodeType.FieldStart
        super().__init__()
        self.__fields: dict[Node, Field] = {}
        self.__type: NodeType = type

    @property
    def fields(self) -> dict[Node, Field]:
        return self.__fields

    def on_field_extracted(self) -> None:
        if self.__type == NodeType.FieldStart:
            self.__fields[self.current_field.start] = self.current_field
        elif self.__type == NodeType.FieldSeparator:
            # Some fields might not have separator. Do not add such field to table.
            if self.current_field.separator is not None:
                self.__fields[self.current_field.separator] = self.current_field
        elif self.__type == NodeType.FieldEnd:
            self.__fields[self.current_field.end] = self.current_field
        else:
            raise ArgumentOutOfRangeException()
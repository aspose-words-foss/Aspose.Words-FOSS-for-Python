from __future__ import annotations
from aspose.words_foss.model.fields.fieldbuilder.blocks.ifieldbuildingblock import IFieldBuildingBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.fieldseparatorpresence import FieldSeparatorPresence
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.fieldutil import get_separator_presence
    from aspose.words_foss.model.text.runpr import RunPr
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FieldEnd = _lazy_import(globals(), 'FieldEnd', 'aspose.words_foss.model.fields.nodes.fieldend', 'FieldEnd')
    FieldSeparator = _lazy_import(globals(), 'FieldSeparator', 'aspose.words_foss.model.fields.nodes.fieldseparator', 'FieldSeparator')
    FieldSeparatorPresence = _lazy_import(globals(), 'FieldSeparatorPresence', 'aspose.words_foss.model.fields.fieldseparatorpresence', 'FieldSeparatorPresence')
    get_separator_presence = _lazy_import(globals(), 'get_separator_presence', 'aspose.words_foss.model.fields.fieldutil', 'get_separator_presence')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class FieldEndFieldBuildingBlock(IFieldBuildingBlock):
    def __init__(self, fieldType: FieldType) -> None:
        self.__field_type: FieldType = fieldType
        self.__field_end = None
        self.__field_separator = None

    def build_block(self, documentBuilder: DocumentBuilder) -> None:
        self.build_separator(documentBuilder)
        self.build_end(documentBuilder)

    def build_end(self, documentBuilder: DocumentBuilder) -> None:
        self.field_end = FieldEnd(
            documentBuilder.document,
            RunPr(),
            self.__field_type,
            self.field_separator is not None,
        )
        documentBuilder.insert_node(self.field_end)

    def build_separator(self, documentBuilder: DocumentBuilder) -> None:
        presence = get_separator_presence(self.__field_type)
        if presence in (FieldSeparatorPresence.Never, FieldSeparatorPresence.Sometimes):
            self.field_separator = None
        elif presence == FieldSeparatorPresence.Always:
            self.field_separator = FieldSeparator(
                documentBuilder.document,
                RunPr(),
                self.__field_type,
            )
            documentBuilder.insert_node(self.field_separator)
        else:
            raise ArgumentOutOfRangeException()

    @property
    def field_end(self) -> FieldEnd:
        return self.__field_end

    @field_end.setter
    def field_end(self, value: FieldEnd) -> None:
        self.__field_end = value

    @property
    def field_separator(self) -> FieldSeparator:
        return self.__field_separator

    @field_separator.setter
    def field_separator(self, value: FieldSeparator) -> None:
        self.__field_separator = value
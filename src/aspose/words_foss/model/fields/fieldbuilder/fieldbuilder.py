from __future__ import annotations

from typing import overload

from aspose.words_foss.model.fields.fieldbuilder.blocks.ifieldbuildingblock import IFieldBuildingBlock
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.fieldbuilder.blocks.delimiterfieldbuildingblock import DelimiterFieldBuildingBlock
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldbuilder.fieldargumentbuilder import FieldArgumentBuilder
    from aspose.words_foss.model.fields.fieldcode.fieldcodeupdater import encode_argument
    from aspose.words_foss.model.fields.fieldbuilder.blocks.fieldendfieldbuildingblock import FieldEndFieldBuildingBlock
    from aspose.words_foss.model.fields.fieldfactory import create_field
    from aspose.words_foss.model.fields.fieldbuilder.blocks.fieldstartfieldbuildingblock import FieldStartFieldBuildingBlock
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.fieldutil import fetch_field_code_safe
    from aspose.words_foss.model.fields.fieldutil import field_type_to_string
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.fields.fieldbuilder.blocks.quotefieldbuildingblock import QuoteFieldBuildingBlock
    from aspose.words_foss.model.fields.fieldbuilder.blocks.textfieldbuildingblock import TextFieldBuildingBlock
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DelimiterFieldBuildingBlock = _lazy_import(globals(), 'DelimiterFieldBuildingBlock', 'aspose.words_foss.model.fields.fieldbuilder.blocks.delimiterfieldbuildingblock', 'DelimiterFieldBuildingBlock')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    FieldArgumentBuilder = _lazy_import(globals(), 'FieldArgumentBuilder', 'aspose.words_foss.model.fields.fieldbuilder.fieldargumentbuilder', 'FieldArgumentBuilder')
    encode_argument = _lazy_import(globals(), 'encode_argument', 'aspose.words_foss.model.fields.fieldcode.fieldcodeupdater', 'encode_argument')
    FieldEndFieldBuildingBlock = _lazy_import(globals(), 'FieldEndFieldBuildingBlock', 'aspose.words_foss.model.fields.fieldbuilder.blocks.fieldendfieldbuildingblock', 'FieldEndFieldBuildingBlock')
    create_field = _lazy_import(globals(), 'create_field', 'aspose.words_foss.model.fields.fieldfactory', 'create_field')
    FieldStartFieldBuildingBlock = _lazy_import(globals(), 'FieldStartFieldBuildingBlock', 'aspose.words_foss.model.fields.fieldbuilder.blocks.fieldstartfieldbuildingblock', 'FieldStartFieldBuildingBlock')
    fetch_field_code_safe = _lazy_import(globals(), 'fetch_field_code_safe', 'aspose.words_foss.model.fields.fieldutil', 'fetch_field_code_safe')
    field_type_to_string = _lazy_import(globals(), 'field_type_to_string', 'aspose.words_foss.model.fields.fieldutil', 'field_type_to_string')
    QuoteFieldBuildingBlock = _lazy_import(globals(), 'QuoteFieldBuildingBlock', 'aspose.words_foss.model.fields.fieldbuilder.blocks.quotefieldbuildingblock', 'QuoteFieldBuildingBlock')
    TextFieldBuildingBlock = _lazy_import(globals(), 'TextFieldBuildingBlock', 'aspose.words_foss.model.fields.fieldbuilder.blocks.textfieldbuildingblock', 'TextFieldBuildingBlock')


class FieldBuilder(IFieldBuildingBlock):
    def __init__(self, fieldType: FieldType) -> None:
        field_code = fetch_field_code_safe(fieldType)
        if field_code is None:
            raise ArgumentException(f"Field type '{field_type_to_string(fieldType)}' is not supported.")

        self.__start: FieldStartFieldBuildingBlock = FieldStartFieldBuildingBlock(fieldType)
        self.__end: FieldEndFieldBuildingBlock = FieldEndFieldBuildingBlock(fieldType)

        self.__building_blocks: list[IFieldBuildingBlock] = []
        self.__building_blocks.append(self.__start)
        self.__building_blocks.append(DelimiterFieldBuildingBlock.Instance)
        self.__building_blocks.append(TextFieldBuildingBlock(field_code))
        self.__building_blocks.append(DelimiterFieldBuildingBlock.Instance)
        self.__building_blocks.append(self.__end)

    @overload
    def add_argument(self, argument: str, /) -> FieldBuilder: ...
    @overload
    def add_argument(self, argument: int, /) -> FieldBuilder: ...
    @overload
    def add_argument(self, argument: float, /) -> FieldBuilder: ...
    @overload
    def add_argument(self, argument: FieldBuilder, /) -> FieldBuilder: ...
    @overload
    def add_argument(self, argument: FieldArgumentBuilder, /) -> FieldBuilder: ...
    def add_argument(self, argument: str | int | float | FieldBuilder | FieldArgumentBuilder, /) -> FieldBuilder:
        if isinstance(argument, str):
            encoded_argument = encode_argument(argument)
            self.append_building_block_with_delimiter(TextFieldBuildingBlock(encoded_argument))
        elif isinstance(argument, int):
            return self.add_argument(formatterpal.int_to_str_current_culture(argument))
        elif isinstance(argument, float):
            return self.add_argument(formatterpal.double_to_str_current_culture(argument))
        elif isinstance(argument, FieldBuilder):
            self.append_building_block_with_delimiter(argument)
        elif isinstance(argument, FieldArgumentBuilder):
            self.append_building_block_with_quotes_and_delimiter(argument)
        return self

    @overload
    def add_switch(self, switchName: str, /) -> FieldBuilder: ...
    @overload
    def add_switch(self, switchName: str, switchArgument: str, /) -> FieldBuilder: ...
    @overload
    def add_switch(self, switchName: str, switchArgument: int, /) -> FieldBuilder: ...
    @overload
    def add_switch(self, switchName: str, switchArgument: float, /) -> FieldBuilder: ...
    def add_switch(self, switchName: str, switchArgument: str | int | float = ..., /) -> FieldBuilder:
        if switchArgument is ...:
            switchArgument = None
        elif isinstance(switchArgument, int):
            switchArgument = formatterpal.int_to_str_current_culture(switchArgument)
        elif isinstance(switchArgument, float):
            switchArgument = formatterpal.double_to_str_current_culture(switchArgument)

        backslash = "\\"
        switch_str = switchName if stringutil.starts_with_ordinal_ignore_case(switchName, backslash) else backslash + switchName
        self.append_building_block_with_delimiter(TextFieldBuildingBlock(switch_str))

        if switchArgument is not None and stringutil.has_chars(switchArgument):
            self.add_argument(switchArgument)

        return self

    def append_building_block(self, buildingBlock: IFieldBuildingBlock) -> None:
        self.__building_blocks.insert(len(self.__building_blocks) - 1, buildingBlock)

    def append_building_block_with_delimiter(self, buildingBlock: IFieldBuildingBlock) -> None:
        self.append_building_block(buildingBlock)
        self.append_building_block(DelimiterFieldBuildingBlock.Instance)

    def append_building_block_with_quotes_and_delimiter(self, buildingBlock: IFieldBuildingBlock) -> None:
        self.append_building_block(QuoteFieldBuildingBlock.Instance)
        self.append_building_block(buildingBlock)
        self.append_building_block(QuoteFieldBuildingBlock.Instance)
        self.append_building_block(DelimiterFieldBuildingBlock.Instance)

    @overload
    def build_and_insert(self, refNode: Inline, /) -> Field: ...
    @overload
    def build_and_insert(self, refNode: Paragraph, /) -> Field: ...
    def build_and_insert(self, refNode: Inline | Paragraph, /) -> Field:
        return self.build_and_insert_internal(refNode)

    def build_and_insert_internal(self, refNode: Node) -> Field:
        document_builder = DocumentBuilder(refNode.fetch_document())
        document_builder.move_to(refNode)

        self.build_block(document_builder)

        return create_field(self.__start.field_start, self.__end.field_separator, self.__end.field_end)

    def build_block(self, documentBuilder: DocumentBuilder) -> None:
        for buildingBlock in self.__building_blocks:
            buildingBlock.build_block(documentBuilder)


from inspect import getattr_static as _static

FieldBuilder.__init__ = _api.keywords(_static(FieldBuilder, '__init__'), False, [['fieldType']])
FieldBuilder.add_argument = _api.keywords(_static(FieldBuilder, 'add_argument'), False, [['argument'], ['argument'], ['argument'], ['argument'], ['argument']])
FieldBuilder.add_switch = _api.keywords(_static(FieldBuilder, 'add_switch'), False, [['switchName'], ['switchName', 'switchArgument'], ['switchName', 'switchArgument'], ['switchName', 'switchArgument']])
FieldBuilder.build_and_insert = _api.keywords(_static(FieldBuilder, 'build_and_insert'), False, [['refNode'], ['refNode']])

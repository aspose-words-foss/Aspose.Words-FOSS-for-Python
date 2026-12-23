from __future__ import annotations
from typing import overload

from aspose.words_foss.model.fields.fieldcode.ifieldargument import IFieldArgument
from aspose.words_foss.model.fields.fieldresult.ifieldresult import IFieldResult
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.fieldcode.fieldcodeparser import FieldCodeParser
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.fieldcode.fieldtokendecoder import FieldTokenDecoder
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
else:
    FieldCodeParser = _lazy_import(globals(), 'FieldCodeParser', 'aspose.words_foss.model.fields.fieldcode.fieldcodeparser', 'FieldCodeParser')
    FieldTokenDecoder = _lazy_import(globals(), 'FieldTokenDecoder', 'aspose.words_foss.model.fields.fieldcode.fieldtokendecoder', 'FieldTokenDecoder')


class FieldArgument(IFieldArgument, IFieldResult):
    def __init__(self, field: 'Field', text: str, richText: RichString, range: NodeRange, completeFieldRange: NodeRange, isInDoubleQuotes: bool) -> None:

        self.__field = field
        self.__text = text
        self.__rich_text = richText
        self.__range = range
        self.__complete_field_range = completeFieldRange
        self.__is_in_double_quotes = isInDoubleQuotes

    def adjust_nested_field_argument_range_without_separator(self) -> None:
        if not self.range.is_same_node:
            return

        if self.range.end.node.node_type != NodeType.FieldEnd:
            return

        field_end: FieldEnd = self.range.end.node
        if not field_end.has_separator:
            return

        self.range = field_end.get_field().get_field_result_range()

    def clone(self, range: NodeRange) -> 'FieldArgument':
        return FieldArgument(
            self.__field,
            self.__text,
            self.__rich_text,
            range,
            self.complete_field_range,
            self.is_in_double_quotes)

    @property
    def complete_field_range(self) -> NodeRange:
        return self.__complete_field_range

    def contains_child_fields(self) -> bool:
        for node in self.range:
            if node.node_type == NodeType.FieldStart:
                return True

        return False

    def ensure_text(self) -> None:
        if self.__text is None:
            self.__text = FieldCodeParser.get_argument_text_by_range(self)

    @property
    def field(self) -> 'Field':
        return self.__field

    def get_field_result_range(self) -> NodeRange:
        return self.range

    def get_field_result_value(self) -> Constant:
        from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant

        return StringConstant(self.get_normalized_text())

    @overload
    def get_normalized_rich_text(self) -> RichString: ...
    @overload
    def get_normalized_rich_text(self, trimDoubleQuotes: bool, /) -> RichString: ...
    def get_normalized_rich_text(self, trimDoubleQuotes: bool = ..., /) -> RichString:
        if trimDoubleQuotes is ...:
            trimDoubleQuotes = True
        return FieldTokenDecoder.decode_token(self.rich_text, self.range, trimDoubleQuotes and self.is_in_double_quotes)

    @overload
    def get_normalized_text(self) -> str: ...
    @overload
    def get_normalized_text(self, trimDoubleQuotes: bool, /) -> str: ...
    def get_normalized_text(self, trimDoubleQuotes: bool = ..., /) -> str:
        if trimDoubleQuotes is ...:
            trimDoubleQuotes = True
        return FieldTokenDecoder.decode_token(self.text, self.range, trimDoubleQuotes and self.is_in_double_quotes)

    def invalidate_text(self) -> None:
        self.__text = None
        self.__rich_text = None

        # WORDSNET-18544 Adjust argument range to nested field result, if nested field did not have
        # separator when field code was parsed.
        self.adjust_nested_field_argument_range_without_separator()

    @property
    def is_in_double_quotes(self) -> bool:
        return self.__is_in_double_quotes

    @property
    def is_single_field_result(self) -> bool:
        from aspose.words_foss.model.fields import fieldutil

        return fieldutil.ends_with_field_end(self.range)

    @property
    def range(self) -> NodeRange:
        return self.__range

    @range.setter
    def range(self, value: NodeRange) -> None:
        self.__range = value

    @property
    def rich_text(self) -> RichString:
        if self.__rich_text is None:
            self.__rich_text = FieldCodeParser.get_argument_rich_text_by_range(self)

        return self.__rich_text

    @property
    def text(self) -> str:
        self.ensure_text()
        return self.__text
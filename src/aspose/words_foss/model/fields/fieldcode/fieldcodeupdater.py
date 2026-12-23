from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.fields.fieldcode.fieldcode import FieldCode
    from aspose.words_foss.model.fields.fieldcode.fieldcodeparser import FieldCodeParser
    from aspose.words_foss.model.fields.fieldcode.fieldswitch import FieldSwitch
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    FieldCodeParser = _lazy_import(globals(), 'FieldCodeParser', 'aspose.words_foss.model.fields.fieldcode.fieldcodeparser', 'FieldCodeParser')
    FieldSwitch = _lazy_import(globals(), 'FieldSwitch', 'aspose.words_foss.model.fields.fieldcode.fieldswitch', 'FieldSwitch')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')


def append_arguments(fieldCode: FieldCode, argumentsTexts: list[str], lastArgumentIsVerbatim: bool) -> None:
    builder = DocumentBuilder(fieldCode.field.fetch_document())
    separate_from_previous = False
    separate_from_next = False

    moved = False
    if len(fieldCode.switches) != 0:
        moved = move_after_last_argument(fieldCode, builder)
        separate_from_next = moved

    if not moved:
        move_before_field_code_end(fieldCode, builder)
        separate_from_previous = True

    for i, argument_text in enumerate(argumentsTexts):
        is_verbatim_argument = lastArgumentIsVerbatim and (i == len(argumentsTexts) - 1)

        write_argument_text(builder, separate_from_previous, argument_text, is_verbatim_argument)

        if separate_from_next and not is_verbatim_argument:
            builder.write(" ")


def append_switch(fieldCode: FieldCode, switchName: str, switchArgument: str) -> None:
    # Picture switch should always be first.
    if FieldSwitch.is_picture_switch(switchName):
        append_switch_before_first_switch(fieldCode, switchName, switchArgument)
    else:
        append_switch_to_end(fieldCode, switchName, switchArgument)


def append_switch_before_first_switch(fieldCode: FieldCode, switchName: str, switchArgument: str) -> None:
    if len(fieldCode.switches) == 0:
        append_switch_to_end(fieldCode, switchName, switchArgument)
        return

    builder = DocumentBuilder(fieldCode.field.fetch_document())
    move_before_first_switch(fieldCode, builder)

    builder.write(switchName)
    if switchArgument is not None:
        write_argument_text(builder, True, switchArgument, False)

    builder.write(" ")


def append_switch_to_end(fieldCode: FieldCode, switchName: str, switchArgument: str) -> None:
    builder = DocumentBuilder(fieldCode.field.fetch_document())
    move_before_field_code_end(fieldCode, builder)

    builder.write(" " + ("" if switchName is None else switchName))

    if switchArgument is not None:
        write_argument_text(builder, True, switchArgument, False)


def append_trailing_space(fieldCode: FieldCode) -> None:
    builder = DocumentBuilder(fieldCode.field.fetch_document())
    move_before_field_code_end(fieldCode, builder)

    builder.write(" ")


@overload
def encode_argument(argumentText: str, /) -> str: ...
@overload
def encode_argument(argumentText: str, forceDoubleQuotes: bool, /) -> str: ...
@overload
def encode_argument(argumentText: str, isVerbatim: bool, forceDoubleQuotes: bool, /) -> str: ...
def encode_argument(argumentText: str, forceDoubleQuotes: bool = ..., forceDoubleQuotes_3: bool = ..., /) -> str:
    if forceDoubleQuotes_3 is ...:
        is_verbatim = False
        force_double_quotes = False if forceDoubleQuotes is ... else forceDoubleQuotes
    else:
        is_verbatim = forceDoubleQuotes
        force_double_quotes = forceDoubleQuotes_3

    builder = StringBuilder(len(argumentText))
    contains_whitespaces = False
    for symbol in argumentText:
        if FieldCodeParser.is_double_quote(symbol) or symbol == "\\":
            builder.append("\\")

        builder.append(symbol)

        contains_whitespaces = contains_whitespaces or (
            symbol.isspace() and not ("\x1c" <= symbol <= "\x1f")
        )

    # If the argument is an empty string or contains any whitespaces, enclose it in double quotes.
    if not is_verbatim and (force_double_quotes or builder.length == 0 or contains_whitespaces):
        builder.insert(0, '"').append('"')

    return builder.to_string()


def get_field_argument_actual_range(argument: FieldArgument) -> NodeRange:
    complete_field_range = argument.complete_field_range
    if not complete_field_range.is_void:
        return complete_field_range
    return argument.range


def move_after_last_argument(fieldCode: FieldCode, builder: DocumentBuilder) -> bool:
    arguments_count = len(fieldCode.arguments)
    last_argument = fieldCode.get_argument(arguments_count - 1) if arguments_count > 0 else None
    if last_argument is None:
        move_before_first_switch(fieldCode, builder)
        return True

    switch_after_last_argument = None
    last_argument_reached = False
    for element in fieldCode.elements:
        if last_argument_reached:
            switch_after_last_argument = element
            break

        if element is last_argument:
            last_argument_reached = True

    if switch_after_last_argument is None:
        return False

    ref_node = switch_after_last_argument.range.start.node
    builder.move_to(ref_node)
    return True


def move_before_field_code_end(fieldCode: FieldCode, builder: DocumentBuilder) -> None:
    ref_node = fieldCode.field.field_code_end
    builder.move_to(ref_node)


def move_before_first_switch(fieldCode: FieldCode, builder: DocumentBuilder) -> None:
    field_switch = fieldCode.get_switch(0)
    ref_node = field_switch.range.start.node
    builder.move_to(ref_node)


def remove_argument(argument: FieldArgument) -> None:
    get_field_argument_actual_range(argument).remove()


def remove_switch(fieldSwitch: FieldSwitch) -> None:
    argument = fieldSwitch.argument
    if argument is None:
        node_range = fieldSwitch.range
    else:
        node_range = NodeRange(fieldSwitch.range.start, argument.range.end)

    node_range.remove()


def update_argument(fieldCode: FieldCode, argument: FieldArgument, argumentText: str, isVerbatimArgument: bool) -> None:
    builder = DocumentBuilder(fieldCode.field.fetch_document())
    argument_actual_range = get_field_argument_actual_range(argument)
    builder.move_to(argument_actual_range.start.node)

    write_argument_text(builder, False, argumentText, isVerbatimArgument)

    argument_actual_range.remove()


def write_argument_text(builder: DocumentBuilder, separate: bool, argumentText: str, isVerbatimArgument: bool) -> None:
    if separate:
        builder.write(" ")

    builder.write('""' if argumentText is None else encode_argument(argumentText, isVerbatimArgument, False))
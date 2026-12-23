from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.text.controlchar import ParagraphBreakChar, SectionBreakChar
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.fonts import fontutil
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.fieldcode.fieldcodetoken import FieldCodeToken
    from aspose.words_foss.model.fields.fieldcode.fieldcodetokenbuilder import FieldCodeTokenBuilder
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.nodes.nodeutil import get_nesting_level
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FieldCodeToken = _lazy_import(globals(), 'FieldCodeToken', 'aspose.words_foss.model.fields.fieldcode.fieldcodetoken', 'FieldCodeToken')
    FieldCodeTokenBuilder = _lazy_import(globals(), 'FieldCodeTokenBuilder', 'aspose.words_foss.model.fields.fieldcode.fieldcodetokenbuilder', 'FieldCodeTokenBuilder')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    get_nesting_level = _lazy_import(globals(), 'get_nesting_level', 'aspose.words_foss.model.nodes.nodeutil', 'get_nesting_level')
    RichString = _lazy_import(globals(), 'RichString', 'aspose.words_foss.model.fields.fieldcode.strings.richstring', 'RichString')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.text.runpr import RunPr


class FieldCodeParser_partial_part_1:
    def append_token(self) -> None:
        builder = (self._FieldCodeParser__switch_builder
                   if self._FieldCodeParser__switch_builder.has_content
                   else self._FieldCodeParser__argument_builder)
        builder.append_token(self._FieldCodeParser__tokenizer)
        self._FieldCodeParser__is_in_token = True

    def close_double_quotes(self) -> None:
        self._FieldCodeParser__is_in_double_quotes = False
        if self._FieldCodeParser__update_context is not None:
            self._FieldCodeParser__update_context.is_in_double_quotes = False
        self._FieldCodeParser__opening_double_quote_position = None

    @property
    def current_rich_token(self) -> RichString:
        return self.current_builder.rich_text

    @property
    def current_token(self) -> str:
        return self.current_builder.text

    def dispose(self) -> None:
        tokenizer = self._FieldCodeParser__tokenizer
        disposable = tokenizer if hasattr(tokenizer, "dispose") else None
        if disposable is not None:
            disposable.dispose()

    def end_probing_switch(self) -> None:
        self._FieldCodeParser__argument_builder.merge_with(self._FieldCodeParser__switch_builder)

    def finalize_token(self) -> None:
        builder = (self._FieldCodeParser__switch_builder
                   if self._FieldCodeParser__switch_builder.has_content
                   else self._FieldCodeParser__argument_builder)
        builder.finalize_token(self._FieldCodeParser__tokenizer)

    @staticmethod
    def get_argument_rich_text_by_range(argument: "FieldArgument") -> RichString:
        from aspose.words_foss.model.fields.fieldcode.fieldcodeparser import FieldCodeParser

        with FieldCodeParser(argument) as parser:
            if not parser.move_to_next_token(FieldCodeParser.is_verbatim_argument(argument),
                                             FieldCodeParser.is_ignore_symbolic_quotes_argument(argument)):
                return RichString.Empty

            argument_rich_text = parser.current_rich_token

            if parser.move_to_next_token(False, False):
                raise InvalidOperationException()

            return argument_rich_text

    @staticmethod
    def get_argument_text_by_range(argument: "FieldArgument") -> str:
        from aspose.words_foss.model.fields.fieldcode.fieldcodeparser import FieldCodeParser

        with FieldCodeParser(argument) as parser:
            # If the parser can not move, then the argument range is empty. Return an empty string in this case.
            if not parser.move_to_next_token(FieldCodeParser.is_verbatim_argument(argument),
                                             FieldCodeParser.is_ignore_symbolic_quotes_argument(argument)):
                return ""

            argument_text = parser.current_token

            # An argument range should be parsed as a single token. If this condition is not met, then the range
            # probably became invalid because of some node changes. Throw to indicate this.
            if parser.move_to_next_token(False, False):
                raise InvalidOperationException()

            return argument_text

    def get_complete_field_node_range(self) -> NodeRange:
        return self.current_builder.get_complete_field_node_range()

    def get_current_node_range(self) -> NodeRange:
        return self.current_builder.get_node_range()

    @staticmethod
    def get_field_type(fieldStart: "FieldStart", fieldCodeEnd: FieldChar) -> str:
        from aspose.words_foss.model.fields.fieldcode.fieldcodeparser import FieldCodeParser

        with FieldCodeParser(fieldStart, fieldCodeEnd) as parser:
            return parser.current_token if parser.move_to_next_token(False, False) else ""

    def ignore_double_quotes(self) -> bool:
        if self._FieldCodeParser__opening_double_quote_position is None:
            return False

        # This is a rude way of handling double quotes located e.g. in a table that is enclosed into
        # double quotes to designate an argument.
        if (get_nesting_level(self._FieldCodeParser__opening_double_quote_position.node)
                == get_nesting_level(self._FieldCodeParser__tokenizer.get_current_position().node)):
            return False

        return True

    @staticmethod
    def is_double_quote(c: str) -> bool:
        return stringutil.is_double_quote(c)

    def is_double_quote_symbolic_font_aware(self, c: str, ignoreSymbolicQuotes: bool) -> bool:
        if not self.is_double_quote(c):
            return False

        if not ignoreSymbolicQuotes:
            return True

        return not self.is_symbolic_font()

    @property
    def is_end_of_run(self) -> bool:
        tokenizer = self._FieldCodeParser__tokenizer
        return tokenizer.current_token == FieldCodeToken.TextChar and tokenizer.is_end_of_token

    def is_symbolic_font(self) -> bool:
        font_name = self._FieldCodeParser__tokenizer.current_font_name
        return bool(font_name) and fontutil.is_symbolic(font_name)

    @property
    def is_text_char_preserved(self) -> bool:
        return self._FieldCodeParser__is_in_double_quotes or self._FieldCodeParser__is_in_child_field_result

    @staticmethod
    def is_token_in_double_quotes(token: str) -> bool:
        # An argument is considered to be enclosed in the double quotes by the MS Word
        # even if there is the opening double quote only.
        return stringutil.has_chars(token) and stringutil.is_double_quote(token[0])

    @property
    def is_valid_switch(self) -> bool:
        provider = self._FieldCodeParser__token_info_provider
        return (provider is not None
                and provider.get_switch_type(self._FieldCodeParser__switch_builder.text.lower())
                != FieldSwitchType.Unknown)

    def move_next_and_finalize_token(self) -> None:
        # Get the position after the current position.
        self._FieldCodeParser__tokenizer.move_to_next_token()
        self.finalize_token()

    def move_to_first_token(self, ignoreSwitches: bool) -> bool:
        return self.move_to_next_token(False, ignoreSwitches, False)

    @overload
    def move_to_next_token(self, parseUntilEnd: bool, ignoreSymbolicQuotes: bool, /) -> bool: ...
    @overload
    def move_to_next_token(self, parseUntilEnd: bool, ignoreSwitches: bool, ignoreSymbolicQuotes: bool, /) -> bool: ...
    def move_to_next_token(self, parseUntilEnd: bool, ignoreSymbolicQuotes: bool, ignoreSymbolicQuotes_3: bool = ..., /) -> bool:
        if ignoreSymbolicQuotes_3 is ...:
            ignore_switches = False
            ignore_symbolic_quotes = ignoreSymbolicQuotes
        else:
            ignore_switches = ignoreSymbolicQuotes
            ignore_symbolic_quotes = ignoreSymbolicQuotes_3

        tokenizer = self._FieldCodeParser__tokenizer

        self._FieldCodeParser__is_current_token_in_double_quotes = False
        self._FieldCodeParser__ignore_switches = ignore_switches

        if self._FieldCodeParser__is_eof:
            return False

        # We may have a pending switch to return (i.e. a switch which is not preceded by a delimiter).
        # Note, that it can not have any corresponding first field start and last field end as it can be
        # nothing but a piece of plain (i.e. not preserved) text.
        if not self.is_switch and self._FieldCodeParser__switch_builder.has_content:
            self._FieldCodeParser__is_switch = True
            return True

        self._FieldCodeParser__argument_builder.clear()
        self._FieldCodeParser__switch_builder.clear()
        self._FieldCodeParser__is_in_token = False
        self._FieldCodeParser__is_switch = False

        is_escaped = False

        if self._FieldCodeParser__is_in_double_quotes:
            # The only situation when we may have stopped at the beginning of the next token is when
            # an opening double quote was encountered, so add it and register a start point.
            self.append_token()

        if parseUntilEnd:
            if self.parse_until_end():
                return True
            self._FieldCodeParser__is_eof = True
            return self._FieldCodeParser__argument_builder.has_content

        while not tokenizer.is_eof:
            if not self.is_end_of_run:
                if self.process_current_token():
                    # Found the end of the current token, exit.
                    self.end_probing_switch()
                    # WORDSNET-26152 set the end position after the last token.
                    self.finalize_token()
                    # This can probably move beyond the range.
                    tokenizer.move_to_next_token()

                    return True

                if tokenizer.current_token == FieldCodeToken.TextChar:
                    if self.process_text_char(is_escaped, ignore_symbolic_quotes):
                        return True

                    is_escaped = ((not self._FieldCodeParser__is_in_child_field_result)
                                  and (not is_escaped)
                                  and (tokenizer.current_char == '\\'))
                else:
                    self.process_non_text_char()

            tokenizer.move_to_next_token()

        # WORDSNET-26152 set the end position after the last token.
        self.finalize_token()

        self._FieldCodeParser__is_eof = True
        self.end_probing_switch()

        return self._FieldCodeParser__argument_builder.has_content

    def open_double_quotes(self) -> None:
        self._FieldCodeParser__is_current_token_in_double_quotes = True
        self._FieldCodeParser__is_in_double_quotes = True
        if self._FieldCodeParser__update_context is not None:
            self._FieldCodeParser__update_context.is_in_double_quotes = True

        self._FieldCodeParser__opening_double_quote_position = self._FieldCodeParser__tokenizer.get_current_position()

    def parse_until_end(self) -> bool:
        tokenizer = self._FieldCodeParser__tokenizer
        switch_is_possible = True
        is_leading_whitespace_skipped = False
        whitespace_builder = FieldCodeTokenBuilder()

        while not tokenizer.is_eof:
            if not self.is_end_of_run:
                if tokenizer.current_token == FieldCodeToken.TextChar and tokenizer.current_char.isspace():
                    if is_leading_whitespace_skipped:
                        whitespace_builder.append_token(tokenizer)
                else:
                    is_leading_whitespace_skipped = True

                    # WORDSNET-11718 Try to parse switch first.
                    if (switch_is_possible
                            and tokenizer.current_token == FieldCodeToken.TextChar
                            and tokenizer.current_char == '\\'):
                        self.start_probing_switch()
                    else:
                        if whitespace_builder.has_content:
                            builder = (self._FieldCodeParser__switch_builder
                                       if self._FieldCodeParser__switch_builder.has_content
                                       else self._FieldCodeParser__argument_builder)
                            builder.merge_with(whitespace_builder)

                        if self.process_regular_text_char():
                            return True

                    switch_is_possible = False

            tokenizer.move_to_next_token()

        self.finalize_token()
        return False

    def process_backslash(self, isEscaped: bool) -> None:
        self.end_probing_switch()

        if not isEscaped:
            # This is where a switch may begin.
            # WORDSNET-14447 Ignore switches before field type token.
            if not self.is_text_char_preserved and not self._FieldCodeParser__ignore_switches:
                # WORDSNET-13773 Set the end position of the current token.
                if self._FieldCodeParser__argument_builder.has_content:
                    self.finalize_token()

                self.start_probing_switch()
            else:
                self.append_token()
        else:
            # An escaped backslash.
            self.append_token()

    def process_break(self, breakChar: str, runPr: RunPr) -> bool:
        if self.is_text_char_preserved:
            self._FieldCodeParser__argument_builder.append_char(breakChar, runPr)
            return False
        else:
            return self._FieldCodeParser__is_in_token

    def process_current_token(self) -> bool:
        tokenizer = self._FieldCodeParser__tokenizer
        token = tokenizer.current_token

        if token == FieldCodeToken.TextChar:
            return False
        if token == FieldCodeToken.Paragraph:
            return ((not tokenizer.is_end_of_token)
                    and self.process_break(ParagraphBreakChar,
                                           self.resolve_paragraph_break_formatting(tokenizer.current_node)))
        if token == FieldCodeToken.Section:
            return (not tokenizer.is_end_of_token) and self.process_break(SectionBreakChar, None)
        if token == FieldCodeToken.NonTextNode:
            self.append_token()
            return False
        if token == FieldCodeToken.ChildFieldStart:
            return self._FieldCodeParser__is_in_token and not self._FieldCodeParser__is_in_double_quotes
        if token == FieldCodeToken.ChildFieldSeparator:
            self._FieldCodeParser__is_in_child_field_result = True
            return False
        if token == FieldCodeToken.ChildFieldEnd:
            self._FieldCodeParser__is_in_child_field_result = False
            return not self._FieldCodeParser__is_in_double_quotes

        raise ArgumentOutOfRangeException()

    def process_double_quotes(self, isEscaped: bool) -> bool:
        if self.ignore_double_quotes():
            return False

        self.end_probing_switch()

        if self._FieldCodeParser__is_in_token:
            if isEscaped or self._FieldCodeParser__is_in_child_field_result:
                # Escaped double quote.
                self.append_token()
            else:
                if self._FieldCodeParser__is_in_double_quotes:
                    # Closing double quote.
                    self.append_token()
                    self.close_double_quotes()

                    # WORDSNET-26152 set the end position after the last token.
                    self.move_next_and_finalize_token()
                else:
                    # Starting double quote will be processed as a part of the next token.
                    self.finalize_token()

                return True
        else:
            # Opening double quote.
            self.append_token()
            self.open_double_quotes()

        return False

    def process_non_text_char(self) -> None:
        # We need to continue parsing, but the current token is not a text character.
        # We just skip it as the further logic requires a character to work.
        # Also, any token except a character breaks a switch.
        self.end_probing_switch()

        token = self._FieldCodeParser__tokenizer.current_token
        if token == FieldCodeToken.ChildFieldStart:
            self.visit_field_start()
        elif token == FieldCodeToken.ChildFieldSeparator or token == FieldCodeToken.ChildFieldEnd:
            self.append_token()

    def process_regular_text_char(self) -> bool:
        self.append_token()

        if not self._FieldCodeParser__switch_builder.has_content:
            return False

        # We are trying to recognize a switch.
        # According to the OOXML spec, a switch may be 1 or 2 chars long (plus a backslash).
        max_switch_length = 3
        if self._FieldCodeParser__switch_builder.length <= max_switch_length:
            if self.is_valid_switch:
                # If we have not collected any argument chars before the switch, make the current token
                # a switch right away. Otherwise, return the argument first.
                self._FieldCodeParser__is_switch = not self._FieldCodeParser__argument_builder.has_content
                # WORDSNET-26152 set the end position after the last token.
                self.move_next_and_finalize_token()

                return True
        else:
            # The possible switch is not recognized, stop probing it.
            self.end_probing_switch()

        return False

    def process_text_char(self, isEscaped: bool, ignoreSymbolicQuotes: bool) -> bool:
        # WORDSNET-4241 the first character of the field code sets the field language.
        # WORDSNET-4848 Support Japanese formatting picture elements.
        self.set_languages()

        c = self._FieldCodeParser__tokenizer.current_char

        if c.isspace():
            return self.process_white_space()

        if self.is_double_quote_symbolic_font_aware(c, ignoreSymbolicQuotes):
            return self.process_double_quotes(isEscaped)

        if c == '\\':
            self.process_backslash(isEscaped)
            return False

        return self.process_regular_text_char()

    def process_white_space(self) -> bool:
        if self.is_text_char_preserved:
            # The token is in double quotes or we are reading a child field's result,
            # so spaces are respected.
            self.append_token()
            return False
        elif not self._FieldCodeParser__is_in_token:
            # Leading space, skip.
            return False
        else:
            # A whitespace after a token, exit.
            self.end_probing_switch()
            # WORDSNET-26152 set the end position after the last token.
            self.finalize_token()

            return True

    @staticmethod
    def resolve_paragraph_break_formatting(currentParagraph: Node) -> RunPr:
        if currentParagraph is None:
            return None

        previous_paragraph = currentParagraph.previous_sibling
        if isinstance(previous_paragraph, Paragraph):
            return previous_paragraph.paragraph_break_run_pr
        return None

    def start_probing_switch(self) -> None:
        self._FieldCodeParser__switch_builder.clear()
        self._FieldCodeParser__switch_builder.append_token(self._FieldCodeParser__tokenizer)
        self._FieldCodeParser__is_in_token = True

    def visit_field_start(self) -> None:
        builder = (self._FieldCodeParser__switch_builder
                   if self._FieldCodeParser__switch_builder.has_content
                   else self._FieldCodeParser__argument_builder)
        builder.visit_field_start(self._FieldCodeParser__tokenizer)
from __future__ import annotations

from enum import IntEnum

from aspose.words_foss.rw.html.parser.htmltokenizer_partial_part_1 import HtmlTokenizer_partial_part_1
from aspose.words_foss.rw.html.parser.htmltokenizer_partial_part_2 import HtmlTokenizer_partial_part_2
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser import htmlcharacterreference
    from aspose.foundation.base import stringutil
    from aspose.foundation.bidi import unicodeutil
    from aspose.words_foss.rw.html.parser.conditionalexpression import ConditionalExpression
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.html.parser.features import Features
    from aspose.words_foss.rw.html.parser.htmlattribute import HtmlAttribute
    from aspose.words_foss.rw.html.parser.htmlattributecollection import HtmlAttributeCollection
    from aspose.words_foss.rw.html.parser.tokens.htmlcommenttoken import HtmlCommentToken
    from aspose.words_foss.rw.html.parser.htmlstream import HtmlStream
    from aspose.words_foss.rw.html.parser.tokens.htmltagtoken import HtmlTagToken
    from aspose.words_foss.rw.html.parser.htmltoken import HtmlToken
else:
    htmlcharacterreference = _lazy_import(globals(), 'htmlcharacterreference', 'aspose.words_foss.rw.html.parser', 'htmlcharacterreference')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    unicodeutil = _lazy_import(globals(), 'unicodeutil', 'aspose.foundation.bidi', 'unicodeutil')
    ConditionalExpression = _lazy_import(globals(), 'ConditionalExpression', 'aspose.words_foss.rw.html.parser.conditionalexpression', 'ConditionalExpression')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    HtmlAttribute = _lazy_import(globals(), 'HtmlAttribute', 'aspose.words_foss.rw.html.parser.htmlattribute', 'HtmlAttribute')
    HtmlAttributeCollection = _lazy_import(globals(), 'HtmlAttributeCollection', 'aspose.words_foss.rw.html.parser.htmlattributecollection', 'HtmlAttributeCollection')
    HtmlCommentToken = _lazy_import(globals(), 'HtmlCommentToken', 'aspose.words_foss.rw.html.parser.tokens.htmlcommenttoken', 'HtmlCommentToken')
    HtmlStream = _lazy_import(globals(), 'HtmlStream', 'aspose.words_foss.rw.html.parser.htmlstream', 'HtmlStream')
    HtmlTagToken = _lazy_import(globals(), 'HtmlTagToken', 'aspose.words_foss.rw.html.parser.tokens.htmltagtoken', 'HtmlTagToken')


class HtmlTokenizer(HtmlTokenizer_partial_part_1, HtmlTokenizer_partial_part_2):

    class CommentParseState(IntEnum):
        Start = 0
        StartDash = 1
        Text = 2
        End = 3
        EndDash = 4
        EndBang = 5

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    class ConditionalExpressionConsumeResult(IntEnum):
        NotFound = 0
        Invalid = 1
        NotMatched = 2
        Matched = 3

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    class DoctypeIdParseState(IntEnum):
        Initial = 0
        DoubleQuoted = 1
        SingleQuoted = 2

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    class DoctypeParseState(IntEnum):
        BeforeName = 0
        Name = 1
        AfterName = 2
        AfterPublicIdentifier = 3
        AfterPublicKeyword = 4
        AfterSystemIdentifier = 5
        AfterSystemKeyword = 6
        Bogus = 7

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    class ParseState(IntEnum):
        AfterAttributeValueQuoted = 0
        AfterAttributeName = 1
        AttributeName = 2
        AttributeValueDoubleQuoted = 3
        AttributeValueUnquoted = 4
        AttributeValueSingleQuoted = 5
        BeforeAttributeName = 6
        BeforeAttributeValue = 7
        Comment = 8
        BogusComment = 9
        UnmatchedRevealedConditionalComment = 10
        CdataSection = 11
        Data = 12
        Doctype = 13
        EndTagOpen = 14
        MarkupDeclarationOpen = 15
        TagName = 16
        TagOpen = 17
        Rcdata = 18
        Rawtext = 19
        Plaintext = 20
        ScriptData = 21
        SelfClosingStartTag = 22

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    class ScriptParseState(IntEnum):
        Data = 0
        DoubleEscaped = 1
        DoubleEscapedDash = 2
        DoubleEscapedDashDash = 3
        DoubleEscapedLessThanSign = 4
        DoubleEscapeEnd = 5
        DoubleEscapeStart = 6
        EndTagName = 7
        EndTagOpen = 8
        Escaped = 9
        EscapedDash = 10
        EscapedDashDash = 11
        EscapedLessThanSign = 12
        EscapedEndTagOpen = 13
        EscapedEndTagName = 14
        EscapeStart = 15
        EscapeStartDash = 16
        LessThanSign = 17

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    class TextParseState(IntEnum):
        Text = 0
        LessThanSign = 1
        EndTagOpen = 2
        EndTagName = 3

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    def __init__(self, html: str, supportedFeatures: Features) -> None:
        self.__stream = HtmlStream(html)
        self.__state = HtmlTokenizer.ParseState.Data
        self.__supported_features = supportedFeatures
        self.__text = StringBuilder()
        self.__emitted_token = None
        self.__tag_name = StringBuilder()
        self.__tag_is_start_tag = False
        self.__tag_is_self_closing = False
        self.__attribute_name = StringBuilder()
        self.__attribute_value = StringBuilder()
        self.__attributes = None
        self.__just_emitted_start_tag_name = ""

    def add_current_attribute_to_collection_if_exists(self) -> None:
        if self.__attribute_name.length > 0:
            self.__attributes.add(
                HtmlAttribute(self.__attribute_name.to_string(), self.__attribute_value.to_string()))
            self.__attribute_name.length = 0
            self.__attribute_value.length = 0

    def consume_character_reference(self, isInsideAttribute: bool) -> str:
        # Additional allowed characters, which the HTML 5 Specification mentions, are processed correctly
        # when a symbolic reference is parsed, because no reference name starts with any of the additional allowed
        # characters.
        c = self.__stream.next_char
        if c in ('\t', '\n', '\f', ' ', '<', '&', HtmlStream.EofChar):
            characters = ""
        elif c == '#':
            characters = self.consume_numeric_character_reference()
        else:
            characters = self.consume_symbolic_character_reference(isInsideAttribute)

        return characters if len(characters) > 0 else "&"

    def consume_numeric_character_reference(self) -> str:
        position_before_reference = self.__stream.set_bookmark()
        self.__stream.consume_char()  # '#'

        value = 0
        value_length = 0

        # Consume digits of the character reference.
        if (self.__stream.next_char == 'x') or (self.__stream.next_char == 'X'):
            self.__stream.consume_char()  # 'x' or 'X'
            while stringutil.is_hex_digit(self.__stream.next_char):
                value_length += 1
                self.__stream.consume_char()
                # If the value is already too big, stop parsing its digits to prevent overflow.
                # The value will not be used anyway.
                if value <= 0x10FFFF:
                    value <<= 4
                    value += stringutil.hex_char_to_digit(self.__stream.current_char)
        else:
            while stringutil.is_digit(ord(self.__stream.next_char)):
                value_length += 1
                self.__stream.consume_char()
                # If the value is already too big, stop parsing its digits to prevent overflow.
                # The value will not be used anyway.
                if value <= 0x10FFFF:
                    value *= 10
                    value += ord(self.__stream.current_char) - ord('0')

        # Consume a semicolon, if there is any.
        if self.__stream.next_char == ';':
            self.__stream.consume_char()

        if value_length == 0:
            self.__stream.unconsume_to_bookmark(position_before_reference)
            return ""
        else:
            return htmlcharacterreference.convert(value)

    def consume_symbolic_character_reference(self, isInsideAttribute: bool) -> str:
        name = StringBuilder()
        longest_name_characters = ""

        position_before_reference = self.__stream.set_bookmark()
        entity_name_ends_with_semicolon = False

        position_after_matched_name = self.__stream.set_bookmark()
        while htmlcharacterreference.longer_named_reference_exists(name.to_string()):
            self.__stream.consume_char()
            if self.__stream.current_char == HtmlStream.EofChar:
                break
            name.append(self.__stream.current_char)
            characters = htmlcharacterreference.convert(name.to_string())
            if len(characters) > 0:
                # Current name is known.
                longest_name_characters = characters
                entity_name_ends_with_semicolon = self.__stream.current_char == ';'
                position_after_matched_name = self.__stream.set_bookmark()

        self.__stream.unconsume_to_bookmark(position_after_matched_name)

        # For historical reasons, there is a quirk for named character references in attribute values.
        if isInsideAttribute and (not entity_name_ends_with_semicolon):
            if stringutil.is_letter_or_digit(ord(self.__stream.next_char)) or (self.__stream.next_char == '='):
                self.__stream.unconsume_to_bookmark(position_before_reference)
                longest_name_characters = ""

        return longest_name_characters

    def create_attribute(self) -> None:
        self.add_current_attribute_to_collection_if_exists()

        self.__attribute_name.length = 0
        self.__attribute_value.length = 0

    @staticmethod
    def create_comment(comment: str) -> HtmlCommentToken:
        return HtmlCommentToken(HtmlTokenizer.replace_null(comment))

    def create_tag(self, isStartTag: bool) -> None:
        self.__tag_name.length = 0
        self.__tag_is_start_tag = isStartTag
        self.__tag_is_self_closing = False
        self.__attributes = HtmlAttributeCollection()


    def emit_tag(self) -> None:
        self.add_current_attribute_to_collection_if_exists()
        self.emit_token(HtmlTagToken(
            self.__tag_name.to_string(),
            self.__tag_is_start_tag,
            self.__tag_is_self_closing,
            self.__attributes))

    def emit_token(self, token: HtmlToken) -> None:

        self.__emitted_token = token

    def is_appropriate_end_tag(self, tagName: str) -> bool:
        # Ordinal case-sensitive comparison. Tag names are lowercase anyway.
        return tagName == self.__just_emitted_start_tag_name

    def parse_bogus_comment(self) -> HtmlCommentToken:
        bookmark = self.__stream.set_bookmark()
        while (self.__stream.current_char != '>') and (self.__stream.current_char != HtmlStream.EofChar):
            self.__stream.consume_char()
        comment_text = self.__stream.get_bookmarked_text(bookmark)

        # These characters will be reprocessed at a higher level.
        if (self.__stream.current_char == HtmlStream.EofChar) or (self.__stream.current_char == '<'):
            self.__stream.unconsume_char()

        return HtmlTokenizer.create_comment(comment_text)

    def parse_comment(self) -> HtmlCommentToken:
        S = HtmlTokenizer.CommentParseState
        comment_text = StringBuilder()
        state = S.Start

        while self.__stream.current_char != HtmlStream.EofChar:
            c = self.__stream.current_char
            if state == S.Start:
                if c == '-':
                    state = S.StartDash
                elif c == '>':
                    return HtmlCommentToken(comment_text.to_string())
                else:
                    comment_text.append(HtmlTokenizer.replace_null(c))
                    state = S.Text
            elif state == S.StartDash:
                if c == '-':
                    state = S.End
                elif c == '>':
                    return HtmlCommentToken(comment_text.to_string())
                else:
                    comment_text.append('-').append(HtmlTokenizer.replace_null(c))
                    state = S.Text
            elif state == S.Text:
                if c == '-':
                    state = S.EndDash
                else:
                    comment_text.append(HtmlTokenizer.replace_null(c))
            elif state == S.EndDash:
                if c == '-':
                    state = S.End
                else:
                    comment_text.append('-').append(HtmlTokenizer.replace_null(c))
                    state = S.Text
            elif state == S.End:
                if c == '>':
                    return HtmlCommentToken(comment_text.to_string())
                elif c == '!':
                    state = S.EndBang
                elif c == '-':
                    comment_text.append('-')
                else:
                    comment_text.append("--").append(HtmlTokenizer.replace_null(c))
                    state = S.Text
            elif state == S.EndBang:
                if c == '-':
                    comment_text.append("--!")
                    state = S.EndDash
                elif c == '>':
                    return HtmlCommentToken(comment_text.to_string())
                else:
                    comment_text.append("--!").append(HtmlTokenizer.replace_null(c))
                    state = S.Text
            # Otherwise: nothing to do.

            self.__stream.consume_char()

        # Unconsume the end-of-file character.
        self.__stream.unconsume_char()
        return HtmlCommentToken(comment_text.to_string())

    def parse_unmatched_revealed_comment(self) -> HtmlCommentToken:
        bookmark = self.__stream.set_bookmark()
        # Seek to the nearest '<![endif]>' tag.
        while self.__stream.current_char != HtmlStream.EofChar:
            if self.try_consume_revealed_comment_end_tag():
                break
            self.__stream.consume_char()
        comment_text = self.__stream.get_bookmarked_text(bookmark)

        # The end-of-file character will be reprocessed at higher level.
        if self.__stream.current_char == HtmlStream.EofChar:
            self.__stream.unconsume_char()

        return HtmlTokenizer.create_comment(comment_text)

    @staticmethod
    def replace_null(c: str) -> str:
        return c.replace('\x00', unicodeutil.ReplacementChar)

    def switch_to_plaintext_state(self) -> None:
        self.switch_to_state(HtmlTokenizer.ParseState.Plaintext)

    def switch_to_rawtext_state(self) -> None:
        self.switch_to_state(HtmlTokenizer.ParseState.Rawtext)

    def switch_to_rcdata_state(self) -> None:
        self.switch_to_state(HtmlTokenizer.ParseState.Rcdata)

    def switch_to_script_data_state(self) -> None:
        self.switch_to_state(HtmlTokenizer.ParseState.ScriptData)

    def switch_to_state(self, state: HtmlTokenizer.ParseState) -> None:
        self.__state = state

    def try_consume_ascii_case_insensitive(self, str: str) -> bool:
        if self.__stream.next_string_equals(str, True):
            self.__stream.consume_char(len(str))
            return True
        return False

    def try_consume_conditional_expression(self) -> HtmlTokenizer.ConditionalExpressionConsumeResult:
        R = HtmlTokenizer.ConditionalExpressionConsumeResult

        # The fact that the list of supported features is null indicates that the calling code explicitly asks
        # the HTML parser not to support conditional comments. Note that no modern browsers support them.
        if self.__supported_features is None:
            return R.NotFound

        # Set a bookmark so that we can unconsume input in case the condition is not met.
        expression_start = self.__stream.set_bookmark()

        consume_result = R.NotFound

        if self.try_consume_ascii_case_insensitive("[if"):
            expression_text = StringBuilder()

            self.__stream.consume_char()
            while self.__stream.current_char != HtmlStream.EofChar:
                # Conditional expressions end with ']>'
                if self.__stream.current_char == ']':
                    self.__stream.consume_char()
                    if self.__stream.current_char == '>':
                        consume_result = R.Invalid
                        break
                    self.__stream.unconsume_char()

                expression_text.append(HtmlTokenizer.replace_null(self.__stream.current_char))
                self.__stream.consume_char()

            # The end-of-file character will be reprocessed at a higher level.
            if self.__stream.current_char == HtmlStream.EofChar:
                self.__stream.unconsume_char()

            if consume_result != R.NotFound:
                # It is a conditional comment. Let's try to parse and match its expression.
                expression = ConditionalExpression.parse(expression_text.to_string())
                if expression is not None:
                    # Ths expression is parsed sucessfully. Let's check whether available features match the expression.
                    consume_result = R.Matched if expression.matches(self.__supported_features) else R.NotMatched

        # It is not a conditional comment or its expression doesn't match the features. The text will be reprocessed.
        if consume_result != R.Matched:
            self.__stream.unconsume_to_bookmark(expression_start)

        return consume_result

    def try_consume_ordinal(self, str: str) -> bool:
        if self.__stream.next_string_equals(str, False):
            self.__stream.consume_char(len(str))
            return True
        return False

    def try_consume_revealed_comment_end_tag(self) -> bool:
        if not self.try_consume_ascii_case_insensitive("<![endif]"):
            return False

        self.__stream.consume_char()
        return self.__stream.current_char == '>'

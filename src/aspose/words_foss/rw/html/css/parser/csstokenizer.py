from __future__ import annotations
import math
import sys

from aspose.words_foss.rw.html.css.parser.tokens.cssdelimtoken import CssDelimToken
from aspose.words_foss.rw.html.css.parser.csstoken import CssToken
from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.bidi import unicodeutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.html.css.parser.tokens.cssdimensiontoken import CssDimensionToken
    from aspose.words_foss.rw.html.css.parser.tokens.csshashtoken import CssHashToken
    from aspose.words_foss.rw.html.css.parser.tokens.cssnumbertoken import CssNumberToken
    from aspose.words_foss.rw.html.css.parser.tokens.csstexttoken import CssTextToken
    from aspose.words_foss.rw.html.css.parser.csstokenizerstream import CssTokenizerStream
    from dotnet.encoding import StringBuilder
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    unicodeutil = _lazy_import(globals(), 'unicodeutil', 'aspose.foundation.bidi', 'unicodeutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CssDimensionToken = _lazy_import(globals(), 'CssDimensionToken', 'aspose.words_foss.rw.html.css.parser.tokens.cssdimensiontoken', 'CssDimensionToken')
    CssHashToken = _lazy_import(globals(), 'CssHashToken', 'aspose.words_foss.rw.html.css.parser.tokens.csshashtoken', 'CssHashToken')
    CssNumberToken = _lazy_import(globals(), 'CssNumberToken', 'aspose.words_foss.rw.html.css.parser.tokens.cssnumbertoken', 'CssNumberToken')
    CssTextToken = _lazy_import(globals(), 'CssTextToken', 'aspose.words_foss.rw.html.css.parser.tokens.csstexttoken', 'CssTextToken')
    CssTokenizerStream = _lazy_import(globals(), 'CssTokenizerStream', 'aspose.words_foss.rw.html.css.parser.csstokenizerstream', 'CssTokenizerStream')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssTokenizer:
    __max_escaped_code_point_length: int = 6
    __whitespace: CssToken = CssToken(CssTokenType.Whitespace)
    __comma: CssToken = CssToken(CssTokenType.Comma)
    __colon: CssToken = CssToken(CssTokenType.Colon)
    __semicolon: CssToken = CssToken(CssTokenType.Semicolon)
    __cdo: CssToken = CssToken(CssTokenType.Cdo)
    __cdc: CssToken = CssToken(CssTokenType.Cdc)
    __round_bracket_left: CssToken = CssToken(CssTokenType.RoundBracketLeft)
    __round_bracket_right: CssToken = CssToken(CssTokenType.RoundBracketRight)
    __square_bracket_left: CssToken = CssToken(CssTokenType.SquareBracketLeft)
    __square_bracket_right: CssToken = CssToken(CssTokenType.SquareBracketRight)
    __block_bracket_left: CssToken = CssToken(CssTokenType.BlockBracketLeft)
    __block_bracket_right: CssToken = CssToken(CssTokenType.BlockBracketRight)
    __bad_url: CssToken = CssToken(CssTokenType.BadUrl)
    __bad_string: CssToken = CssToken(CssTokenType.BadString)
    __exclamation_mark: CssToken = CssDelimToken('!')
    __tilde: CssToken = CssDelimToken('~')
    __equals_sign: CssToken = CssDelimToken('=')
    __greater_than_sign: CssToken = CssDelimToken('>')
    __dash: CssToken = CssDelimToken('|')
    __plus: CssToken = CssDelimToken('+')
    __minus: CssToken = CssDelimToken('-')
    __asterisk: CssToken = CssDelimToken('*')
    __slash: CssToken = CssDelimToken('/')

    def __init__(self, css: str) -> None:
        self.__stream = CssTokenizerStream(css)
        self.__text_buffer = StringBuilder()
        self.__hex_number_buffer = StringBuilder(CssTokenizer.__max_escaped_code_point_length)
        self.__current_token = None

    @property
    def current_token(self) -> CssToken:
        return self.__current_token

    @current_token.setter
    def current_token(self, value: CssToken) -> None:
        self.__current_token = value

    def consume_bad_url(self) -> CssToken:
        self.__text_buffer.length = 0
        while True:
            self.__stream.consume_char()
            if self.__stream.current == ')' or self.__stream.current == CssTokenizerStream.EofChar:
                return CssTokenizer.__bad_url
            if CssTokenizer.is_valid_escape(self.__stream.current, self.__stream.next):
                self.consume_escaped_code_point(self.__text_buffer)

    def consume_comments(self) -> None:
        while self.__stream.next == '/' and self.__stream.next_2 == '*':
            self.__stream.consume_char()  # '/'
            self.__stream.consume_char()  # '*'

            # In case the comment is not closed properly we might end up skipping everything up to the EOF.
            while not self.__stream.is_at_eof():
                # This might be the '*' character of the closing sequence "*/".
                self.__stream.consume_char()

                if self.__stream.current == '*' and self.__stream.next == '/':
                    self.__stream.consume_char()  # '/'

                    # Reached the closing sequence "*/" of the comment.
                    break

    def consume_escaped_code_point(self, stringBuilder: StringBuilder) -> None:
        if self.__stream.is_at_eof():
            stringBuilder.append(unicodeutil.ReplacementChar)
            return

        self.__stream.consume_char()

        if stringutil.is_hex_digit(self.__stream.current):
            self.__hex_number_buffer.length = 0
            self.__hex_number_buffer.append(self.__stream.current)
            # Consume as many hex digits as possible but no more than max length.
            while (self.__hex_number_buffer.length < self.__max_escaped_code_point_length) and \
                    stringutil.is_hex_digit(self.__stream.next):
                self.__stream.consume_char()
                self.__hex_number_buffer.append(self.__stream.current)
            if CssTokenizer.is_whitespace(self.__stream.next):
                self.__stream.consume_char()
            CssTokenizer.parse_hex_escape_code(stringBuilder, self.__hex_number_buffer.to_string())
        else:
            stringBuilder.append(self.__stream.current)

    def consume_hash_token(self) -> CssToken:
        if CssTokenizer.is_name_code_point(self.__stream.next) or \
                CssTokenizer.is_valid_escape(self.__stream.next, self.__stream.next_2):
            is_identifier = CssTokenizer.is_identifier(
                self.__stream.next, self.__stream.next_2, self.__stream.next_3)
            return CssHashToken(self.consume_name(), is_identifier)
        return CssTokenizer.create_delim_token(self.__stream.current)

    def consume_ident_like_token(self) -> CssToken:
        name = self.consume_name()

        if self.__stream.next == '(':
            if stringutil.ascii_lower_case(name) == "url":
                self.__stream.consume_char()
                return self.consume_url()
            else:
                self.__stream.consume_char()
                return CssTextToken(CssTokenType.Function, name)
        return CssTextToken(CssTokenType.Ident, name)

    def consume_name(self) -> str:
        self.__text_buffer.length = 0
        while self.__stream.consume_char():
            if CssTokenizer.is_name_code_point(self.__stream.current):
                self.__text_buffer.append(self.__stream.current)
            elif CssTokenizer.is_valid_escape(self.__stream.current, self.__stream.next):
                self.consume_escaped_code_point(self.__text_buffer)
            else:
                self.__stream.reconsume_char()
                break
        return self.__text_buffer.to_string()

    def consume_numeric_token(self) -> CssToken:
        is_integer = True
        is_signed = False
        is_negative = False

        self.__text_buffer.length = 0

        # Optional sign.
        if self.__stream.next == '-':
            # This is used to resolve parsing errors and clamp too large and too small values to the valid range.
            is_negative = True
        if self.__stream.next == '+' or self.__stream.next == '-':
            is_signed = True
            self.__stream.consume_char()
            self.__text_buffer.append(self.__stream.current)

        # Whole part.
        while stringutil.is_digit(ord(self.__stream.next)):
            self.__stream.consume_char()
            self.__text_buffer.append(self.__stream.current)

        # Optional fractional part.
        if self.__stream.next == '.' and stringutil.is_digit(ord(self.__stream.next_2)):
            # It's not an integer. It's a floating-point number.
            is_integer = False

            self.__stream.consume_char()
            self.__text_buffer.append(self.__stream.current)
            self.__stream.consume_char()
            self.__text_buffer.append(self.__stream.current)

            while stringutil.is_digit(ord(self.__stream.next)):
                self.__stream.consume_char()
                self.__text_buffer.append(self.__stream.current)

        # Optional exponent part. For example, "e123" or "E+456".
        has_negative_exponent = False
        a = self.__stream.next
        b = self.__stream.next_2
        c = self.__stream.next_3
        if a == 'e' or a == 'E':
            if b == '-':
                # This is used to resolve parsing errors and clamp too large and too small values to the valid range.
                has_negative_exponent = True

            characters_to_consume = 0
            if stringutil.is_digit(ord(b)):
                characters_to_consume = 2
            elif (b == '+' or b == '-') and stringutil.is_digit(ord(c)):
                characters_to_consume = 3

            # If a valid exponent prefix found.
            if characters_to_consume > 0:
                # It's not an integer. It's a number in the scientific notation.
                is_integer = False

                for _ in range(characters_to_consume):
                    self.__stream.consume_char()
                    self.__text_buffer.append(self.__stream.current)

                while stringutil.is_digit(ord(self.__stream.next)):
                    self.__stream.consume_char()
                    self.__text_buffer.append(self.__stream.current)

        # Convert string to number. Take the exponent into consideration.
        value = formatterpal.try_parse_double_invariant(self.__text_buffer.to_string())

        # Java parse double differently
        if math.isinf(value):
            value = -sys.float_info.max if is_negative else sys.float_info.max

        if math.isnan(value):
            # We get here if the exponent is too large and the number is either too large or too small.
            if has_negative_exponent:
                # The number is too small.
                value = 0.0
            else:
                # The number is too large.
                value = -sys.float_info.max if is_negative else sys.float_info.max

        if CssTokenizer.is_identifier(self.__stream.next, self.__stream.next_2, self.__stream.next_3):
            unit = self.consume_name()
            return CssDimensionToken(value, unit, is_integer, is_signed)

        number_token_type = CssTokenType.Number
        if self.__stream.next == '%':
            self.__stream.consume_char()
            number_token_type = CssTokenType.Percentage

        return CssNumberToken(number_token_type, value, is_integer, is_signed)

    def consume_string_token(self) -> CssToken:
        self.__text_buffer.length = 0
        ending_character = self.__stream.current
        while self.__stream.consume_char() and self.__stream.current != ending_character:
            ch = self.__stream.current
            if ch == '\n':
                self.__stream.reconsume_char()
                return CssTokenizer.__bad_string
            elif ch == '\\':
                if not self.__stream.is_at_eof():
                    if self.__stream.next == '\n':
                        self.__stream.consume_char()
                    else:
                        self.consume_escaped_code_point(self.__text_buffer)
            else:
                self.__text_buffer.append(ch)

        return CssTextToken(CssTokenType.String, self.__text_buffer.to_string())

    def consume_url(self) -> CssToken:
        self.consume_whitespace()

        if self.__stream.is_at_eof():
            return CssTextToken(CssTokenType.Url, '')

        if self.__stream.next == '"' or self.__stream.next == "'":
            self.__stream.consume_char()
            url_string_token = self.consume_string_token()
            if url_string_token.type_ == CssTokenType.BadString:
                return self.consume_bad_url()

            self.consume_whitespace()

            ended_normally = self.__stream.next == ')'
            if ended_normally or self.__stream.is_at_eof():
                if ended_normally:
                    self.__stream.consume_char()
                return CssTextToken(CssTokenType.Url, url_string_token.text)

            return self.consume_bad_url()

        self.__text_buffer.length = 0
        while True:
            self.__stream.consume_char()

            if CssTokenizer.is_whitespace(self.__stream.current):
                self.consume_whitespace()

                ended_normally = self.__stream.next == ')'
                if ended_normally or self.__stream.is_at_eof():
                    if ended_normally:
                        self.__stream.consume_char()
                    return CssTextToken(CssTokenType.Url, self.__text_buffer.to_string())

                return self.consume_bad_url()

            if CssTokenizer.is_non_printable(self.__stream.current):
                return self.consume_bad_url()

            ch = self.__stream.current
            if ch == ')' or ch == CssTokenizerStream.EofChar:
                return CssTextToken(CssTokenType.Url, self.__text_buffer.to_string())
            elif ch == '"' or ch == "'" or ch == '(':
                return self.consume_bad_url()
            elif ch == '\\':
                if CssTokenizer.is_valid_escape(self.__stream.current, self.__stream.next):
                    self.consume_escaped_code_point(self.__text_buffer)
                else:
                    return self.consume_bad_url()
            else:
                self.__text_buffer.append(ch)

    def consume_whitespace(self) -> bool:
        any_whitespace_consumed = False
        while CssTokenizer.is_whitespace(self.__stream.next):
            self.__stream.consume_char()
            any_whitespace_consumed = True
        return any_whitespace_consumed

    def consume_whitespace_with_optional_comments(self) -> bool:
        consumed_more_whitespace = True
        any_whitespace_consumed = False
        while consumed_more_whitespace:
            self.consume_comments()
            consumed_more_whitespace = self.consume_whitespace()
            if consumed_more_whitespace:
                any_whitespace_consumed = True
        return any_whitespace_consumed

    @staticmethod
    def create_delim_token(c: str) -> CssToken:
        if c == '!':
            return CssTokenizer.__exclamation_mark
        elif c == '~':
            return CssTokenizer.__tilde
        elif c == '=':
            return CssTokenizer.__equals_sign
        elif c == '>':
            return CssTokenizer.__greater_than_sign
        elif c == '|':
            return CssTokenizer.__dash
        elif c == '+':
            return CssTokenizer.__plus
        elif c == '-':
            return CssTokenizer.__minus
        elif c == '*':
            return CssTokenizer.__asterisk
        elif c == '/':
            return CssTokenizer.__slash
        else:
            return CssDelimToken(c)

    @staticmethod
    def get_tokens(css: str) -> list[CssToken]:
        result: list[CssToken] = []
        tokenizer = CssTokenizer(css)
        while tokenizer.move_next():
            result.append(tokenizer.current_token)
        return result

    @staticmethod
    def is_identifier(a: str, b: str, c: str) -> bool:
        if CssTokenizer.is_name_start_code_point(a):
            return True

        if a == '-':
            return CssTokenizer.is_name_start_code_point(b) or CssTokenizer.is_valid_escape(b, c)

        if a == '\\':
            return CssTokenizer.is_valid_escape(a, b)

        return False

    @staticmethod
    def is_name_code_point(c: str) -> bool:
        return CssTokenizer.is_name_start_code_point(c) or stringutil.is_digit(ord(c)) or c == '-'

    @staticmethod
    def is_name_start_code_point(c: str) -> bool:
        return stringutil.is_letter(ord(c)) or c == '_' or c >= '\u0080'

    @staticmethod
    def is_non_printable(c: str) -> bool:
        # Note that zero code points (U+0000 NULL) are not on this list, because they are removed from the source CSS
        # during preprocessing and our tokenizer emits U+0000 NULL at end-of-file.
        return ('\u0001' <= c <= '\u0008') or \
            c == '\u000B' or \
            ('\u000E' <= c <= '\u001F') or \
            c == '\u007F'

    @staticmethod
    def is_number(a: str, b: str, c: str) -> bool:
        if stringutil.is_digit(ord(a)):
            return True

        if a == '+' or a == '-':
            return stringutil.is_digit(ord(b)) or (b == '.' and stringutil.is_digit(ord(c)))
        if a == '.':
            return stringutil.is_digit(ord(b))
        return False

    @staticmethod
    def is_valid_escape(a: str, b: str) -> bool:
        return a == '\\' and b != CssTokenizerStream.EofChar and b != '\n'

    @staticmethod
    def is_whitespace(c: str) -> bool:
        return c == ' ' or c == '\n' or c == '\t'

    def move_next(self) -> bool:
        self.__current_token = CssToken.Eof

        if self.consume_whitespace_with_optional_comments():
            self.__current_token = CssTokenizer.__whitespace
            return True

        if self.__stream.is_at_eof():
            return False

        self.__stream.consume_char()
        ch = self.__stream.current

        if CssTokenizer.is_name_start_code_point(ch):
            self.__stream.reconsume_char()
            self.__current_token = self.consume_ident_like_token()
            return True

        if stringutil.is_digit(ord(ch)):
            self.__stream.reconsume_char()
            self.__current_token = self.consume_numeric_token()
            return True

        if ch == '"' or ch == "'":
            self.__current_token = self.consume_string_token()
        elif ch == '#':
            self.__current_token = self.consume_hash_token()
        elif ch == '(':
            self.__current_token = CssTokenizer.__round_bracket_left
        elif ch == ')':
            self.__current_token = CssTokenizer.__round_bracket_right
        elif ch == '+':
            if CssTokenizer.is_number(ch, self.__stream.next, self.__stream.next_2):
                self.__stream.reconsume_char()
                self.__current_token = self.consume_numeric_token()
            else:
                self.__current_token = CssTokenizer.create_delim_token(ch)
        elif ch == ',':
            self.__current_token = CssTokenizer.__comma
        elif ch == '-':
            if CssTokenizer.is_number(ch, self.__stream.next, self.__stream.next_2):
                self.__stream.reconsume_char()
                self.__current_token = self.consume_numeric_token()
            elif CssTokenizer.is_identifier(ch, self.__stream.next, self.__stream.next_2):
                self.__stream.reconsume_char()
                self.__current_token = self.consume_ident_like_token()
            elif self.__stream.next == '-' and self.__stream.next_2 == '>':
                self.__stream.consume_char()  # '-'
                self.__stream.consume_char()  # '>'
                self.__current_token = CssTokenizer.__cdc
            else:
                self.__current_token = CssTokenizer.create_delim_token(ch)
        elif ch == '.':
            if CssTokenizer.is_number(ch, self.__stream.next, self.__stream.next_2):
                self.__stream.reconsume_char()
                self.__current_token = self.consume_numeric_token()
            else:
                self.__current_token = CssTokenizer.create_delim_token(ch)
        elif ch == ':':
            self.__current_token = CssTokenizer.__colon
        elif ch == ';':
            self.__current_token = CssTokenizer.__semicolon
        elif ch == '<':
            if self.__stream.next == '!' and self.__stream.next_2 == '-' and self.__stream.next_3 == '-':
                self.__stream.consume_char()  # '!'
                self.__stream.consume_char()  # '-'
                self.__stream.consume_char()  # '-'
                self.__current_token = CssTokenizer.__cdo
            else:
                self.__current_token = CssTokenizer.create_delim_token(ch)
        elif ch == '@':
            if CssTokenizer.is_identifier(self.__stream.next, self.__stream.next_2, self.__stream.next_3):
                name = self.consume_name()
                self.__current_token = CssTextToken(CssTokenType.AtKeyword, name)
            else:
                self.__current_token = CssTokenizer.create_delim_token(ch)
        elif ch == '[':
            self.__current_token = CssTokenizer.__square_bracket_left
        elif ch == ']':
            self.__current_token = CssTokenizer.__square_bracket_right
        elif ch == '\\':
            if CssTokenizer.is_valid_escape(ch, self.__stream.next):
                self.__stream.reconsume_char()
                self.__current_token = self.consume_ident_like_token()
            else:
                self.__current_token = CssTokenizer.create_delim_token(ch)
        elif ch == '{':
            self.__current_token = CssTokenizer.__block_bracket_left
        elif ch == '}':
            self.__current_token = CssTokenizer.__block_bracket_right
        else:
            self.__current_token = CssTokenizer.create_delim_token(ch)

        return True

    @staticmethod
    def parse_hex_escape_code(stringBuilder: StringBuilder, escapedCode: str) -> None:
        code_point = formatterpal.parse_hex(escapedCode)
        if code_point == 0 or not unicodeutil.is_valid_utf_32(code_point) or unicodeutil.is_surrogate(code_point):
            # Replace an invalid character.
            stringBuilder.append(unicodeutil.ReplacementChar)
        else:
            unicodeutil.append_utf_32(stringBuilder, code_point)
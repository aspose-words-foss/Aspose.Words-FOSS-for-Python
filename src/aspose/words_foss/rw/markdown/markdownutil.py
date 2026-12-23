from __future__ import annotations
from aspose.words_foss.rw.markdown.markdownutil_partial_part_1 import are_balanced, get_left_indent, get_linked_in_range, get_number_after_substring, normalize, resolve_whitespaces_and_line_breaks, to_block_type, unescape_quotes_and_parentheses
import unicodedata

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.markdownutil_partial_part_1 import get_priority
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from dotnet.encoding import Encoding
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.markdown.flankingtype import FlankingType
    from aspose.words_foss.rw.markdown.listmarker import ListMarker
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FlankingType = _lazy_import(globals(), 'FlankingType', 'aspose.words_foss.rw.markdown.flankingtype', 'FlankingType')
    ListMarker = _lazy_import(globals(), 'ListMarker', 'aspose.words_foss.rw.markdown.listmarker', 'ListMarker')

__escapable_markup_symbols: list[str] = [
    "'", '.', '+', '-', '=', '*', '_', '`', '~', ':', '!', '#', '$', '%', '&', '@', '/', '?', '^',
    '|', ';', '\\', '"', '<', '>', '[', ']', '(', ')', '{', '}',
]
__escapable_markup_characters: list[str] = ['*', '_']
__markup_symbols_for_escaping: list[str] = ["(", ")", "<", ">"]
__square_brackets: list[str] = ["[", "]"]
TabSize: int = 4
QuoteStyleName: str = "Quote"
ListStyleName: str = "List"
SetextHeadingStyleName: str = "SetextHeading"
HeadingStyleName: str = "Heading"
FencedCodeStyleName: str = "FencedCode"
IndentedCodeStyleName: str = "IndentedCode"
FootnoteStyleName: str = "Footnote Text"
InlineCodeStyleName: str = "InlineCode"
SpaceChar: str = " "
SoftLineBreakChar: str = "\ue00b"
HardLineBreakSlashChar: str = "\ue00d"
HardLineBreakSpacesChar: str = "\ue00a"
HardLineBreakSlash: str = HardLineBreakSlashChar
__double_quote: str = '"'
__escaped_double_quote: str = '\\"'


def _char_at(text: str, index: int) -> str:
    if index < 0 or index >= len(text):
        raise IndexOutOfRangeException()
    return text[index]


def _index_of_char(text: str, c: str, start_index: int, count: int) -> int:
    if start_index < 0 or start_index > len(text):
        raise ArgumentOutOfRangeException("startIndex")
    if count < 0 or count > len(text) - start_index:
        raise ArgumentOutOfRangeException("count")
    return text.find(c, start_index, start_index + count)


def _char_is_white_space(c: str) -> bool:
    return c in ("\t", "\n", "\v", "\f", "\r", "\x85") or unicodedata.category(c) in ("Zs", "Zl", "Zp")


def _char_is_letter_or_digit(c: str) -> bool:
    category = unicodedata.category(c)
    return category[0] == "L" or category == "Nd"


def _char_is_punctuation(c: str) -> bool:
    return unicodedata.category(c)[0] == "P"


def escape_double_quotes(text: str) -> str:
    if text is None:
        return None
    return text.replace(__escaped_double_quote, __double_quote).replace(__double_quote, __escaped_double_quote)


def escape_markup_symbols(text: str) -> str:
    return escape_symbols(text, __markup_symbols_for_escaping)


def escape_square_brackets(text: str) -> str:
    return escape_symbols(text, __square_brackets)


def escape_symbols(text: str, symbols: list[str]) -> str:
    result = text
    for symbol in symbols:
        escaped = controlchar.BackslashChar + symbol
        result = result.replace(symbol, escaped)
    return result


def get_chars_count(text: str, start: int, requiredLength: int) -> int:
    if not stringutil.has_chars(text):
        return 0
    start_diff = start
    while (requiredLength > 0) and (start_diff < len(text)):
        requiredLength -= get_length(_char_at(text, start_diff))
        start_diff += 1
    return start_diff - start


def get_flanking_type(prevChar: str, nextChar: str) -> FlankingType:
    is_left = is_left_flanking(prevChar, nextChar)
    is_right = is_right_flanking(prevChar, nextChar)
    if is_left and is_right:
        return FlankingType.Both
    if is_left:
        return FlankingType.Left
    if is_right:
        return FlankingType.Right
    return FlankingType.None_


def get_length(c: str) -> int:
    if c is None:
        return 0
    length = 0
    for ch in c:
        length += TabSize if ch == controlchar.TabChar else 1
    return length


def has_non_escaped_characters(text: str, startIndex: int, endIndex: int, *values: str) -> bool:
    chars = list(values)
    prev_char = "\x00"
    for i in range(startIndex, endIndex + 1):
        cur_char = _char_at(text, i)
        if arrayutil.find_char_in_array(chars, cur_char) and (prev_char != controlchar.BackslashChar):
            return True
        prev_char = cur_char
    return False


def index_of_non_whitespace(text: str, startIndex: int, endIndex: int) -> int:
    if text is not None:
        for i in range(startIndex, endIndex + 1):
            if not is_whitespace_character(_char_at(text, i)):
                return i
    return -1


def index_of_unescaped(text: str, c: str, startIndex: int, endIndex: int) -> int:
    while startIndex < endIndex:
        startIndex = _index_of_char(text, c, startIndex, endIndex - startIndex + 1)
        if startIndex == -1:
            return -1
        if is_escaped(text, startIndex):
            startIndex += 1
        else:
            return startIndex
    return -1


def index_of_whitespace(text: str, startIndex: int, endIndex: int) -> int:
    if text is not None:
        for i in range(startIndex, endIndex + 1):
            if is_whitespace_character(_char_at(text, i)):
                return i
    return -1


def is_ascii_control_char(c: str) -> bool:
    code = ord(c)
    return (0 <= code <= 0x1F) or code == 0x7F


def is_bullet_list_item(line: StringBuilder) -> bool:
    # There must be at least list marker followed by whitespace character.
    if line.length < 2:
        return False
    if not is_bullet_list_marker(line[0]):
        return False
    if not stringutil.is_white_space(ord(line[1])):
        return False
    return True


def is_bullet_list_marker(c: str) -> bool:
    return (c == '-') or (c == '+') or (c == '*')


def is_escapable_markup_character(c: str) -> bool:
    return arrayutil.find_char_in_array(__escapable_markup_characters, c)


def is_escaped(text: str, index: int) -> bool:
    escaping_start = index - 1
    while (escaping_start >= 0) and (text[escaping_start] == controlchar.BackslashChar):
        escaping_start -= 1
    length = (index - escaping_start) + 1
    return (length % 2) == 1


def is_intraword(prevChar: str, nextChar: str) -> bool:
    return _char_is_letter_or_digit(prevChar) and _char_is_letter_or_digit(nextChar)


def is_left_flanking(prevChar: str, nextChar: str) -> bool:
    return (not is_white_space(nextChar)) and (
        (not is_punctuation(nextChar)) or is_white_space(prevChar) or is_punctuation(prevChar)
    )


def is_ordered_list_item(line: StringBuilder) -> bool:
    # The ordered list must start from a digits.
    i = 0
    while (i < line.length) and stringutil.is_digit(ord(line[i])):
        i += 1
    # The length of ordered list number must be less than 10.
    if (i == 0) or (i >= 10):
        return False
    # There must be at least ordered list marker followed by whitespace character.
    if (i + 1) >= line.length:
        return False
    if not is_ordered_list_marker(line[i]):
        return False
    if not stringutil.is_white_space(ord(line[i + 1])):
        return False
    return True


def is_ordered_list_marker(c: str) -> bool:
    return (c == '.') or (c == ')')


def is_punctuation(c: str) -> bool:
    return (
        (c == '$')
        or (c == '+')
        or (c == '<')
        or (c == '=')
        or (c == '>')
        or (c == '\\')
        or (c == '^')
        or (c == '`')
        or (c == '~')
        or (c == '|')
        or _char_is_punctuation(c)
    )


def is_right_flanking(prevChar: str, nextChar: str) -> bool:
    return (not is_white_space(prevChar)) and (
        (not is_punctuation(prevChar)) or is_white_space(nextChar) or is_punctuation(nextChar)
    )


def is_white_space(c: str) -> bool:
    return _char_is_white_space(c) or (c == SoftLineBreakChar)


def is_whitespace_character(c: str) -> bool:
    return (
        (c == controlchar.SpaceChar)
        or (c == controlchar.TabChar)
        or (c == controlchar.LineFeedChar)
        or (c == controlchar.LineBreakChar)
        or (c == controlchar.PageBreakChar)
        or (c == controlchar.ParagraphBreakChar)
        # WORDSNET-18341 Also added SoftLineBreakChar as it actually
        # will be converted to some of the whitespace characters.
        or (c == SoftLineBreakChar)
    )


def level_to_setext_heading_char(level: int) -> str:
    from aspose.words_foss.rw.markdown.setextheadingblock import SetextHeadingBlock

    if level == 1:
        return SetextHeadingBlock.Heading1Char
    if level == 2:
        return SetextHeadingBlock.Heading2Char
    raise InvalidOperationException("Invalid level for a SetextHeading: '{}'".format(level))


def list_marker_to_char(marker: ListMarker) -> str:
    if marker == ListMarker.Dot:
        return '.'
    if marker == ListMarker.Parenthesis:
        return ')'
    if marker == ListMarker.Minus:
        return '-'
    if marker == ListMarker.Plus:
        return '+'
    if marker == ListMarker.Asterisk:
        return '*'
    if marker == ListMarker.None_:
        return controlchar.SpaceChar
    raise InvalidOperationException("Unknown list marker: '{}'".format(marker.name))


def replace_with_hex_ref(s: str, charactersToReplace: str) -> str:
    sb = StringBuilder()
    for c in s:
        if charactersToReplace.find(c) == -1:
            sb.append(c)
            continue
        data = Encoding.UTF8.get_bytes([c])
        hex_code = stringutil.bytes_to_hex(data)
        sb.append("&#x").append(hex_code).append(";")
    return sb.to_string()


def to_bullet_list_marker(c: str) -> ListMarker:
    if _char_is_white_space(c):
        return ListMarker.None_
    if c == '+':
        return ListMarker.Plus
    if c == '*':
        return ListMarker.Asterisk
    return ListMarker.Minus


def to_list_marker(c: str) -> ListMarker:
    if _char_is_white_space(c):
        return ListMarker.None_
    if c == '.':
        return ListMarker.Dot
    if c == ')':
        return ListMarker.Parenthesis
    if c == '+':
        return ListMarker.Plus
    if c == '*':
        return ListMarker.Asterisk
    return ListMarker.Minus


def to_ordered_list_marker(c: str) -> ListMarker:
    if _char_is_white_space(c):
        return ListMarker.None_
    if c == ')':
        return ListMarker.Parenthesis
    return ListMarker.Dot


def un_escape(text: str) -> StringBuilder:
    unescaped_text = StringBuilder()
    if len(text) == 0:
        return unescaped_text
    prev_char = text[0]
    for i in range(1, len(text)):
        cur_char = text[i]
        if (prev_char != controlchar.BackslashChar) or not is_escapable_markup_character(cur_char):
            unescaped_text.append(prev_char)
        prev_char = cur_char
    unescaped_text.append(prev_char)
    return unescaped_text


def unescape_markup_symbols(text: str) -> str:
    return unescape_symbols(text, __escapable_markup_symbols)


def unescape_square_brackets(text: str) -> str:
    return unescape_symbols(text, __square_brackets)


def unescape_symbols(text: str, symbols: list[str]) -> str:
    result = text
    if controlchar.BackslashChar in result:
        for symbol in symbols:
            escaped = controlchar.BackslashChar + symbol
            result = result.replace(escaped, symbol)
    return result
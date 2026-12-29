from __future__ import annotations
from typing import overload

from aspose.foundation.base import debug
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.delimiterpriority import DelimiterPriority
    from aspose.words_foss.rw.markdown.delimitertype import DelimiterType
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CompareOptions
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.model.formatting.irowattrsource import IRowAttrSource
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.formatting import tableattr
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    Delimiter = _lazy_import(globals(), 'Delimiter', 'aspose.words_foss.rw.markdown.delimiter', 'Delimiter')
    DelimiterPriority = _lazy_import(globals(), 'DelimiterPriority', 'aspose.words_foss.rw.markdown.delimiterpriority', 'DelimiterPriority')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CompareOptions = _lazy_import(globals(), 'CompareOptions', 'dotnet.globalization', 'CompareOptions')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')


@overload
def are_balanced(text: str, startIndex: int, endIndex: int, leftBracket: str, rightBracket: str, /) -> bool: ...
@overload
def are_balanced(opening: Delimiter, closing: Delimiter, leftBracket: str, rightBracket: str, /) -> bool: ...
def are_balanced(text: str | Delimiter, startIndex: int | Delimiter, endIndex: int | str, leftBracket: str, rightBracket: str = ..., /) -> bool:
    if isinstance(text, Delimiter):
        # The Delimiter overload: its four arguments arrive in the first four positions.
        opening, closing, left_bracket, right_bracket = text, startIndex, endIndex, leftBracket
        source_text = opening.text
        first_index = opening.end + 1
        last_index = closing.start - 1

        left_counter = 0
        right_counter = 0
        prev_char = '\0'
        for i in range(first_index, last_index + 1):
            # Skip characters inside linked delimiters with higher priority.
            if get_priority(i, opening, closing) > closing.priority:
                prev_char = '\0'
                continue

            if not (0 <= i < len(source_text)):
                from dotnet.exceptions import IndexOutOfRangeException
                raise IndexOutOfRangeException()
            cur_char = source_text[i]
            # Skip escaped characters.
            if prev_char != controlchar.BackslashChar:
                if cur_char == left_bracket:
                    left_counter += 1
                elif cur_char == right_bracket:
                    right_counter += 1

                if left_counter < right_counter:
                    return False

            prev_char = cur_char

        return left_counter == right_counter

    # The string overload.

    left_counter = 0
    right_counter = 0
    prev_char = '\0'
    for i in range(startIndex, endIndex + 1):
        if not (0 <= i < len(text)):
            from dotnet.exceptions import IndexOutOfRangeException
            raise IndexOutOfRangeException()
        cur_char = text[i]
        # Skip escaped characters.
        if prev_char != controlchar.BackslashChar:
            if cur_char == leftBracket:
                left_counter += 1
            elif cur_char == rightBracket:
                right_counter += 1

            if left_counter < right_counter:
                return False

        prev_char = cur_char

    return left_counter == right_counter


def get_left_indent(node: Node) -> int:
    if node is None:
        return -1

    node_type = node.node_type
    if node_type == NodeType.Paragraph:
        paragraph: Paragraph = node
        return int(paragraph.fetch_para_attr(paraattr.LeftIndent, RevisionsView.Original))

    if node_type == NodeType.Table:
        table: Table = node
        first_row = table.first_row
        if first_row is not None:
            row_attr: IRowAttrSource = first_row
            return int(row_attr.fetch_row_attr(tableattr.LeftIndent))
        return 0

    # Skip bookmarks.
    if node_type == NodeType.BookmarkStart or node_type == NodeType.BookmarkEnd:
        return get_left_indent(node.previous_sibling)

    return -1


def get_linked_in_range(type: DelimiterType, a: Delimiter, b: Delimiter) -> Delimiter:

    start = a if a.is_before(b) else b
    end = b if a is start else a

    # The boundaries are not included.
    start = start.next_node
    while start is not end:
        if not start.is_not_included and start.is_linked and start.type_ == type:
            return start

        start = start.next_node

    return None


def get_number_after_substring(text: str, substring: str) -> int:
    substring_idx = CultureInfo.invariant_culture.compare_info.index_of(text, substring, CompareOptions.IgnoreCase)

    if substring_idx == -1:
        return -1

    number_idx = substring_idx + len(substring)

    # One dot (.) is allowed just after substring to increase readability.
    if number_idx < len(text) and text[number_idx] == '.':
        number_idx += 1

    number_length = 0
    while number_idx + number_length < len(text) and stringutil.is_digit(ord(text[number_idx + number_length])):
        number_length += 1

    if number_length == 0:
        return 0

    number = text[number_idx:number_idx + number_length]

    return formatterpal.parse_int(number)


def get_priority(position: int, left: Delimiter, right: Delimiter) -> DelimiterPriority:

    priority = DelimiterPriority.Lowest

    start = left
    while start is not right:
        if not start.is_not_included and start.is_linked:
            if start.end < position and position < start.linked_delimiter.start:
                priority = start.priority

        start = start.next_node

    return priority


def normalize(text: str) -> str:
    from aspose.words_foss.rw.markdown import markdownutil

    # First, line endings are converted to spaces.
    normalized_text = text.replace(markdownutil.SoftLineBreakChar, controlchar.SpaceChar)

    # If the resulting string both begins and ends with a space character, but does not consist entirely
    # of space characters, a single space character is removed from the front and back.
    if (not stringutil.contains_only_whitespaces(normalized_text)
            and normalized_text[0] == controlchar.SpaceChar
            and normalized_text[len(normalized_text) - 1] == controlchar.SpaceChar):
        normalized_text = normalized_text[1:len(normalized_text) - 1]

    return normalized_text


def resolve_whitespaces_and_line_breaks(block: Block, softLineBreakCharReplacement: str) -> str:
    from aspose.words_foss.rw.markdown import markdownutil
    from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock

    lines: list[StringBuilder] = []

    current_line = StringBuilder()
    for c in block.text:
        # We need to remove leading spaces in the beginning of each line.
        if current_line.length == 0 and markdownutil.is_whitespace_character(c):
            # For the non-first line we are obviously at the very beginning in this point.
            if len(lines) > 0:
                continue

            # Otherwise, we need some checks to ensure we are at the beginning of the text line:
            is_skip = True
            cur_block = block
            while cur_block is not None:
                if cur_block.get_previous_sibling(
                        BlockType.Inline,
                        BlockType.Underline,
                        BlockType.BoldInline,
                        BlockType.ItalicInline,
                        BlockType.Strikethrough,
                        BlockType.InlineCode,
                        BlockType.Autolink,
                        BlockType.ImageDescription,
                        BlockType.LinkText,
                        BlockType.FootnoteReference,
                        BlockType.LinkDestination) is not None:
                    is_skip = False
                    break

                cur_block = cur_block.parent
                if isinstance(cur_block, InlineContainerBlock):
                    break

            if is_skip:
                continue

        if c == markdownutil.SoftLineBreakChar:
            # Trim all whitespaces from end and place space character instead of soft line break char.
            stringutil.trim_end(current_line)
            current_line.append(softLineBreakCharReplacement)
        elif c == markdownutil.HardLineBreakSlashChar:
            # Don't trim anything and start a new line.
            current_line.append(controlchar.LineBreakChar)
        elif c == markdownutil.HardLineBreakSpacesChar:
            # Trim all whitespaces from end and start a new line.
            stringutil.trim_end(current_line)
            current_line.append(controlchar.LineBreakChar)
        else:
            current_line.append(c)
            continue

        lines.append(current_line)
        current_line = StringBuilder()

    lines.append(current_line)

    sb = lines[0]
    for i in range(1, len(lines)):
        sb.append(lines[i])

    return sb.to_string()


def to_block_type(style: Style) -> BlockType:
    from aspose.words_foss.rw.markdown import markdownutil

    if style is not None:
        if style.name.startswith(markdownutil.QuoteStyleName):
            return BlockType.Quote

        if style.name.startswith(markdownutil.ListStyleName):
            return BlockType.BulletListItem

        if style.name.startswith(markdownutil.IndentedCodeStyleName):
            return BlockType.IndentedCode

        if style.name.startswith(markdownutil.FencedCodeStyleName):
            return BlockType.FencedCode

        if style.name.startswith(markdownutil.SetextHeadingStyleName):
            return BlockType.SetextHeading

        if style.name.startswith(markdownutil.InlineCodeStyleName):
            return BlockType.InlineCode

        if style.is_heading:
            return BlockType.AtxHeading

    return BlockType.Paragraph


def unescape_quotes_and_parentheses(text: str) -> str:
    from aspose.words_foss.rw.markdown import markdownutil

    quote = "'"
    escaped_quote = "\\'"
    parenthesis = ")"
    escaped_parenthesis = "\\)"

    if text is None:
        return None

    return (text
            .replace(escaped_quote, quote)
            .replace(markdownutil.__escaped_double_quote, markdownutil.__double_quote)
            .replace(escaped_parenthesis, parenthesis))
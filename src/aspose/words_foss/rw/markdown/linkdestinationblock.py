from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from aspose.words_foss.rw.markdown.linkdestinationclosingdelimiter import LinkDestinationClosingDelimiter
from aspose.words_foss.rw.markdown.linkdestinationopeningdelimiter import LinkDestinationOpeningDelimiter
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.rw.markdown import markdownutil
    from aspose.foundation.base.uri import URI
    from aspose.foundation.images import imageutil
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.htmlcommon.dataurl import DataUrl
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')
    URI = _lazy_import(globals(), 'URI', 'aspose.foundation.base.uri', 'URI')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    DataUrl = _lazy_import(globals(), 'DataUrl', 'aspose.words_foss.rw.htmlcommon.dataurl', 'DataUrl')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext


class LinkDestinationBlock(ContainerBlock):
    OpeningDelimiter: str = LinkDestinationOpeningDelimiter.Character
    ClosingDelimiter: str = LinkDestinationClosingDelimiter.Character

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Inline

    def get_unescaped_uri(self) -> str:
        text = super().text
        end_index = len(text) - 1

        if LinkDestinationBlock.is_valid_svg_data_url(text):
            return text.replace("\v", "%20")

        open_angle_bracket = markdownutil.index_of_unescaped(text, '<', 0, end_index)
        close_angle_bracket = (
            -1
            if open_angle_bracket == -1
            else markdownutil.index_of_unescaped(text, '>', open_angle_bracket, end_index)
        )
        start_non_whitespace = markdownutil.index_of_non_whitespace(text, 0, end_index)

        if (open_angle_bracket > -1) and (close_angle_bracket > -1) and (open_angle_bracket <= start_non_whitespace):
            text = text[open_angle_bracket + 1:close_angle_bracket]
            return text

        # Skip leading whitespace characters in Uri.
        uri_start = start_non_whitespace
        # Uri can be empty.
        if uri_start == -1:
            return ""

        uri_end = markdownutil.index_of_whitespace(text, uri_start, end_index) - 1
        if uri_end < 0:
            uri_end = end_index

        # Valid URI can be surrounded with '<' and '>'.
        # Remove them to get `pure` text of URI.
        if LinkDestinationBlock.is_in_angle_brackets(text, uri_start, uri_end):
            uri_start += 1
            uri_end -= 1

        return text[uri_start:uri_end + 1]

    @staticmethod
    def is_in_angle_brackets(text: str, startIndex: int, endIndex: int) -> bool:

        length = (endIndex - startIndex) + 1
        # There should be at least `<` and `>`.
        if length < 2:
            return False

        # Check closing `>` is not escaped.
        if text[endIndex - 1] == controlchar.BackslashChar:
            return False

        return (text[startIndex] == '<') and (text[endIndex] == '>')

    @property
    def is_svg_data_url(self) -> bool:
        return LinkDestinationBlock.is_valid_svg_data_url(super().text)

    @staticmethod
    def is_title_closing(c: str) -> bool:
        return (c == '"') or (c == "'") or (c == ')')

    @staticmethod
    def is_title_opening(c: str) -> bool:
        return (c == '"') or (c == "'") or (c == '(')

    @overload
    @staticmethod
    def is_valid(text: str, startIndex: int, endIndex: int, /) -> bool: ...
    @overload
    @staticmethod
    def is_valid(opening: Delimiter, closing: Delimiter, /) -> bool: ...
    @staticmethod
    def is_valid(text: str | Delimiter, startIndex: int | Delimiter, endIndex: int = ..., /) -> bool:
        if endIndex is ...:
            opening = text
            closing = startIndex

            return LinkDestinationBlock.is_valid_svg_data_url(
                opening.text[opening.end + 1:closing.start]
            ) or LinkDestinationBlock.is_valid(opening.text, opening.end + 1, closing.start - 1)

        open_angle_bracket = markdownutil.index_of_unescaped(text, '<', startIndex, endIndex)
        close_angle_bracket = (
            -1
            if open_angle_bracket == -1
            else markdownutil.index_of_unescaped(text, '>', open_angle_bracket, endIndex)
        )

        start_non_whitespace = markdownutil.index_of_non_whitespace(text, startIndex, endIndex)

        # Check URI.
        use_angle_brackets = (
            (open_angle_bracket > -1)
            and (close_angle_bracket > -1)
            and (open_angle_bracket <= start_non_whitespace)
        )
        uri_start = open_angle_bracket if use_angle_brackets else start_non_whitespace
        if uri_start == -1:
            # The empty URI is allowed.
            return True

        uri_end = (
            close_angle_bracket
            if use_angle_brackets
            else markdownutil.index_of_whitespace(text, uri_start, endIndex)
        )

        if uri_end == -1:
            uri_end = endIndex

        if not LinkDestinationBlock.is_valid_uri(text, uri_start, uri_end):
            return False

        # Check Title.
        title_start = markdownutil.index_of_non_whitespace(text, uri_end + 1, endIndex)
        # Uri and title must have at least one space between each other.
        if (title_start == uri_end + 1) and (markdownutil.index_of_whitespace(text, startIndex, endIndex) < 0):
            return False
        if title_start == -1:
            # The empty title is allowed.
            return True

        if not LinkDestinationBlock.is_valid_title(text, title_start, endIndex):
            return False

        return True

    @staticmethod
    def is_valid_svg_data_url(text: str) -> bool:
        data_url = DataUrl.parse(text)
        if data_url is not None:
            data_bytes = data_url.get_data_in_utf_8()
            if len(data_bytes) > 0:
                return imageutil.is_svg(data_bytes)

        return False

    @staticmethod
    def is_valid_title(text: str, titleStart: int, titleEnd: int) -> bool:

        # Trim whitespace characters from the end.
        while (titleEnd >= 0) and markdownutil.is_whitespace_character(text[titleEnd]):
            titleEnd -= 1

        length = (titleEnd - titleStart) + 1

        # A link title can be empty.
        if length < 1:
            return True

        # If link title is not empty, then it must be wrapped into opening and closing delimiters.
        if length < 2:
            return False

        # Check link title has opening delimiter.
        opening_delimiter = text[titleStart]
        if not LinkDestinationBlock.is_title_opening(opening_delimiter):
            return False

        # Check closing delimiter is not escaped.
        if text[titleEnd - 1] == controlchar.BackslashChar:
            return False

        # Check link title has closing delimiter.
        closing_delimiter = text[titleEnd]
        if not LinkDestinationBlock.is_title_closing(closing_delimiter):
            return False

        # Check that closing delimiter corresponds to an opening one.
        expected_closing_delimiter = ')' if opening_delimiter == '(' else opening_delimiter
        if closing_delimiter != expected_closing_delimiter:
            return False

        # At last, check there is no unescaped opening or closing delimiters.
        if markdownutil.has_non_escaped_characters(
            text, titleStart + 1, titleEnd - 1, opening_delimiter, closing_delimiter
        ):
            return False

        return True

    @staticmethod
    def is_valid_uri(text: str, uriStart: int, uriEnd: int) -> bool:
        # There are two rules for the URI. First one is when URI is enclosed in '<' and '>'
        # and the second one when it is not.
        if LinkDestinationBlock.is_in_angle_brackets(text, uriStart, uriEnd):
            if markdownutil.has_non_escaped_characters(text, uriStart + 1, uriEnd - 1, '<', '>'):
                return False

            return text.find(markdownutil.SoftLineBreakChar, uriStart, uriEnd) == -1
        else:
            if len(text) == 0:
                return False

            if text[uriStart] == '<':
                return False

            for i in range(uriStart, uriEnd):
                ch = text[i]
                if markdownutil.is_ascii_control_char(ch):
                    return False

                if ch == markdownutil.SpaceChar:
                    return False

                if ch == markdownutil.SoftLineBreakChar:
                    return False

                if (ch == markdownutil.HardLineBreakSlashChar) or (ch == markdownutil.HardLineBreakSpacesChar):
                    return False

            return markdownutil.are_balanced(text, uriStart, uriEnd, '(', ')')

    @property
    def text(self) -> str:
        # The spec editor as well as GitLab are both ignore a link destination text inside ImageDescription.
        return "" if self.get_parent(BlockType.ImageDescription) is not None else super().text

    @property
    def title(self) -> str:
        # Remove Uri string from the destination text.
        text = super().text
        if LinkDestinationBlock.is_valid_svg_data_url(text):
            return ""
        uri = self.get_unescaped_uri()
        if len(uri) == 0:
            return ""
        uri_pos = text.find(uri)
        if uri_pos < 0:
            return ""
        text = text[uri_pos + len(uri) - 1:]

        end_index = len(text) - 1
        # Skip leading whitespace characters in Uri.
        uri_start = markdownutil.index_of_non_whitespace(text, 0, end_index)
        # In case of Uri is empty, the title is empty too.
        if uri_start == -1:
            return ""

        uri_end = markdownutil.index_of_whitespace(text, uri_start, end_index) - 1
        # There can be only Uri without Title in this destination.
        if uri_end < 0:
            return ""

        title_start = markdownutil.index_of_non_whitespace(text, uri_end + 1, end_index)
        # The title can be empty.
        if title_start == -1:
            return ""

        # Skip whitespace characters from the end.
        while markdownutil.is_whitespace_character(text[end_index]):
            end_index -= 1

        # Valid title is always inside surrounding opening and closing delimiters `"`, `'`, `(`.
        # Remove them to get `pure` text of title.
        title = text[title_start + 1:end_index]

        # WORDSNET-18341 Line breaks are allowed in link text. Preserve it by
        # replacing with LineBreak, otherwise it will be removed in Block.Write().
        title = title.replace(markdownutil.SoftLineBreakChar, controlchar.LineBreakChar)

        return markdownutil.unescape_quotes_and_parentheses(title).strip()

    def try_append(self, block: Block) -> bool:

        self.add(block)
        return True

    def try_parse(self, txtLine: str, start: int) -> bool:
        return False

    @property
    def type_(self) -> BlockType:
        return BlockType.LinkDestination

    @property
    def uri(self) -> str:
        uri = URI(markdownutil.unescape_markup_symbols(self.get_unescaped_uri()))
        return uri.to_string(True)

    def write(self, context: 'MarkdownReaderContext') -> None:
        # A LinkDestination should be never written independently, but only along with a LinkText or ImageDescription,
        # which are always go before it. So, nothing to do here.
        pass
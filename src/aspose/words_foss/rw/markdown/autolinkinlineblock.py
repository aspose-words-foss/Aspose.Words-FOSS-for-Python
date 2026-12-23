from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.foundation.base import debug
from aspose.words_foss.rw.markdown.autolinkclosingdelimiter import AutoLinkClosingDelimiter
from aspose.words_foss.rw.markdown.autolinkopeningdelimiter import AutoLinkOpeningDelimiter
from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.rw.markdown import markdownutil
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext


class AutolinkInlineBlock(ContainerBlock):
    OpeningDelimiter: str = AutoLinkOpeningDelimiter.Character
    ClosingDelimiter: str = AutoLinkClosingDelimiter.Character
    __allowed_special_email_chars: list[str] = [
        '.', '+', '-', '!', '#', '$', '%', '&', "'", '*',
        '/', '=', '?', '^', '_', '`', '{', '|', '}', '~',
    ]
    __allowed_special_scheme_chars: list[str] = ['.', '+', '-']
    __commercial_at: str = '@'
    __colon: str = ':'
    __dot: str = '.'
    __hyphen: str = '-'

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Inline

    @property
    def is_email(self) -> bool:
        has_commercial_at = False
        base_text = super().text
        for c in base_text:
            if c == self.__commercial_at:
                has_commercial_at = True
            elif c == self.__colon:
                return False
        return has_commercial_at

    @overload
    @staticmethod
    def is_valid(opening: Delimiter, closing: Delimiter, /) -> bool: ...
    @overload
    @staticmethod
    def is_valid(text: str, startIndex: int, endIndex: int, /) -> bool: ...
    @staticmethod
    def is_valid(opening: Delimiter | str, closing: Delimiter | int, endIndex: int = ..., /) -> bool:
        if endIndex is ...:
            return AutolinkInlineBlock.is_valid(opening.text, opening.end + 1, closing.start - 1)
        return (AutolinkInlineBlock.is_valid_uri(opening, closing, endIndex)
                or AutolinkInlineBlock.is_valid_email(opening, closing, endIndex))

    @staticmethod
    def is_valid_email(text: str, startIndex: int, endIndex: int) -> bool:

        length = endIndex - startIndex + 1

        # There must be at least @.
        if length < 1:
            return False

        last_domain_char = text[endIndex]
        # The domain cannot be empty.
        if (last_domain_char == AutolinkInlineBlock.__commercial_at) or (last_domain_char == AutolinkInlineBlock.__dot):
            return False

        # Find end of the local-part of the email address.
        local_part_end_idx = text.find(AutolinkInlineBlock.__commercial_at, startIndex, startIndex + length)
        if local_part_end_idx == -1:
            return False

        # Verify local-part of the email address.
        if not AutolinkInlineBlock.is_valid_email_local_part(text, startIndex, local_part_end_idx - 1):
            return False

        # Verify all domains of the email address.
        domain_start_idx = local_part_end_idx + 1
        while domain_start_idx <= endIndex:
            length = endIndex - domain_start_idx + 1
            # The end is either position of the next dot or the position just after text length.
            domain_end_idx = text.find(AutolinkInlineBlock.__dot, domain_start_idx, domain_start_idx + length)
            if domain_end_idx == -1:
                domain_end_idx = endIndex
            else:
                domain_end_idx -= 1

            # Verify email domain.
            if not AutolinkInlineBlock.is_valid_email_domain(text, domain_start_idx, domain_end_idx):
                return False

            # Advance to the position just after the Dot separator.
            domain_start_idx = domain_end_idx + 2

        return True

    @staticmethod
    def is_valid_email_domain(text: str, startIndex: int, endIndex: int) -> bool:

        min_domain_length = 1
        max_domain_length = 63

        length = endIndex - startIndex + 1
        if (length < min_domain_length) or (length > max_domain_length):
            return False

        # The first character must be letter or digit.
        if not stringutil.is_letter_or_digit(ord(text[startIndex])):
            return False

        # The very last character cannot be a hyphen.
        if text[endIndex] == AutolinkInlineBlock.__hyphen:
            return False

        # The inner characters must be letters, digits or hyphen.
        for i in range(startIndex + 1, endIndex + 1):
            if (not stringutil.is_letter_or_digit(ord(text[i]))) and (text[i] != AutolinkInlineBlock.__hyphen):
                return False

        return True

    @staticmethod
    def is_valid_email_local_part(text: str, startIndex: int, endIndex: int) -> bool:

        length = endIndex - startIndex + 1

        # Email local part can be empty.
        if length < 1:
            return True

        # The first character cannot be Dot.
        if text[startIndex] == AutolinkInlineBlock.__dot:
            return False

        for i in range(startIndex, endIndex + 1):
            c = text[i]
            # These are only the allowed characters.
            if (not stringutil.is_letter_or_digit(ord(c))) and (not arrayutil.find_char_in_array(AutolinkInlineBlock.__allowed_special_email_chars, c)):
                return False

            # Dots cannot appear consecutively.
            if (c == AutolinkInlineBlock.__dot) and (text[i - 1] == AutolinkInlineBlock.__dot):
                return False

        return True

    @staticmethod
    def is_valid_scheme(text: str, startIndex: int, endIndex: int) -> bool:

        min_scheme_length = 2
        max_scheme_length = 32

        length = endIndex - startIndex + 1

        # Check schema length is valid.
        if (length < min_scheme_length) or (length > max_scheme_length):
            return False

        # The scheme must be started from a letter.
        if not stringutil.is_letter(ord(text[startIndex])):
            return False

        for i in range(startIndex + 1, endIndex + 1):
            if (not stringutil.is_letter_or_digit(ord(text[i]))) and (not arrayutil.find_char_in_array(AutolinkInlineBlock.__allowed_special_scheme_chars, text[i])):
                return False

        return True

    @staticmethod
    def is_valid_uri(text: str, startIndex: int, endIndex: int) -> bool:

        length = endIndex - startIndex + 1

        scheme_separator_idx = text.find(AutolinkInlineBlock.__colon, startIndex, startIndex + length)
        # There must be a scheme separator.
        if scheme_separator_idx == -1:
            return False

        if not AutolinkInlineBlock.is_valid_scheme(text, startIndex, scheme_separator_idx - 1):
            return False

        # Check URI characters.
        for i in range(scheme_separator_idx + 1, endIndex + 1):
            c = text[i]
            if markdownutil.is_ascii_control_char(c):
                return False

            if c == markdownutil.SpaceChar:
                return False

            if c == markdownutil.SoftLineBreakChar:
                return False

            if (c == '<') or (c == '>'):
                return False

        return True

    @property
    def text(self) -> str:
        base_text = super().text
        return f"{self.OpeningDelimiter}{base_text}{self.ClosingDelimiter}"

    def try_append(self, block: Block) -> bool:

        self.add(block)
        return True

    def try_parse(self, txtLine: str, start: int) -> bool:
        return False

    @property
    def type_(self) -> BlockType:
        return BlockType.Autolink

    @property
    def url(self) -> str:
        base_text = super().text
        return f"mailto:{base_text}" if self.is_email else base_text

    def write(self, context: 'MarkdownReaderContext') -> None:
        base_text = super().text
        context.open(self)
        context.builder.insert_hyperlink(base_text, self.url, False)
        context.close(self)
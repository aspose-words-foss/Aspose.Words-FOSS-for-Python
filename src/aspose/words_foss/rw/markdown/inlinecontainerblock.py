from __future__ import annotations
from aspose.words_foss.model.text import controlchar
from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from aspose.words_foss.rw.markdown.inlinecontainerblock_partial_part_1 import InlineContainerBlock_partial_part_1
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown import markdownutil
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.rw.markdown.imagedescriptionopeningdelimiter import ImageDescriptionOpeningDelimiter
    from aspose.words_foss.rw.markdown.linktextclosingdelimiter import LinkTextClosingDelimiter
    from aspose.words_foss.rw.markdown.linktextopeningdelimiter import LinkTextOpeningDelimiter
    from aspose.words_foss.model.loading.markdownloadoptions import MarkdownLoadOptions
else:
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')


class InlineContainerBlock(InlineContainerBlock_partial_part_1, ContainerBlock):
    LineSeparator: str = controlchar.LineBreakChar

    def __init__(self) -> None:
        super().__init__()
        self.__content_lines: list[str] = []

    def can_be_linked_image_description_delimiters(self, imageDescOpen: ImageDescriptionOpeningDelimiter, linkTextClose: LinkTextClosingDelimiter) -> bool:
        if imageDescOpen is None or linkTextClose is None:
            return False

        if linkTextClose.has_link_destination:
            return True

        link_text = ""
        if imageDescOpen.start < linkTextClose.end:
            link_text = CultureInfo.invariant_culture.text_info.to_upper(
                imageDescOpen.text[imageDescOpen.start + 2:linkTextClose.end])

        return link_text in self.document.link_definitions

    def can_be_linked_link_text_delimiters(self, linkTextOpen: LinkTextOpeningDelimiter, linkTextClose: LinkTextClosingDelimiter) -> bool:
        if linkTextOpen is None or linkTextClose is None:
            return False

        if linkTextClose.has_link_destination or linkTextClose.has_reference_link_text or linkTextClose.has_collapsed_link_text:
            return True

        link_text = ""
        if linkTextOpen.start < linkTextClose.end:
            link_text = CultureInfo.invariant_culture.text_info.to_upper(
                linkTextOpen.text[linkTextOpen.start + 1:linkTextClose.end])

        return link_text in self.document.link_definitions

    @property
    def content_lines(self) -> list[str]:
        return self.__content_lines

    def get_inline_text(self) -> str:
        sb = StringBuilder()
        lines = self.content_lines
        for i in range(len(lines)):
            line = lines[i]
            # Do not append an empty line.
            if len(line) > 0:
                sb.append(line)

                # Append EOL to each line except of very last one.
                if i < len(lines) - 1:
                    sb.append(markdownutil.SoftLineBreakChar)

        return sb.to_string().strip()

    @staticmethod
    def index_of_hard_line_break(txtLine: str) -> int:
        if not stringutil.has_chars(txtLine):
            return -1

        index = len(txtLine) - 1

        # Check case with backslash at the end of line.
        if txtLine[index] == '\\' and not markdownutil.is_escaped(txtLine, index):
            return index

        # Check case with 2 or more spaces at the end of line.
        while index >= 0 and txtLine[index] == ' ':
            index -= 1

        return (index + 1) if (len(txtLine) - index) > 2 else -1

    @property
    def load_options(self) -> MarkdownLoadOptions:
        return None if self.document is None else self.document.load_options

    @staticmethod
    def parse_hard_line_breaks(text: str) -> str:
        sb = StringBuilder()

        start_index = 0
        soft_line_break_index = text.find(markdownutil.SoftLineBreakChar)
        while soft_line_break_index != -1:
            line = text[start_index:soft_line_break_index]
            if len(line) > 0:
                hard_line_break_index = InlineContainerBlock.index_of_hard_line_break(line)
                if hard_line_break_index != -1:
                    sb.append(line[:hard_line_break_index])
                    sb.append(
                        markdownutil.HardLineBreakSlashChar
                        if line[hard_line_break_index] == '\\'
                        else markdownutil.HardLineBreakSpacesChar)
                else:
                    sb.append(line)
                    sb.append(markdownutil.SoftLineBreakChar)
            else:
                sb.append(markdownutil.SoftLineBreakChar)

            start_index = soft_line_break_index + 1
            soft_line_break_index = text.find(markdownutil.SoftLineBreakChar, start_index)

        sb.append(text[start_index:])
        return sb.to_string()

    def to_string(self) -> str:
        content_lines = StringBuilder(len(self.content_lines))
        for content_line in self.content_lines:
            content_lines.append("{" + content_line + "}")

        return "{}, Lines: {}".format(ContainerBlock.to_string(self), content_lines.to_string())

    def __str__(self) -> str:
        return self.to_string()
from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.block import Block
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CompareOptions
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.rw.html.parser.tokens.htmltagtoken import HtmlTagToken
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.rw.markdown import markdownutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CompareOptions = _lazy_import(globals(), 'CompareOptions', 'dotnet.globalization', 'CompareOptions')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext


class HtmlTagBlock(Block):
    def __init__(self, htmlTagToken: HtmlTagToken) -> None:
        super().__init__()
        argumentutil.check_not_null(htmlTagToken, "htmlTagToken")
        self.__html_tag_token: HtmlTagToken = htmlTagToken

    @property
    def attributes_text(self) -> str:
        sb = StringBuilder()
        for attribute in self.__html_tag_token.attributes:
            sb.append(attribute.name)
            if stringutil.has_chars(attribute.name) and stringutil.has_chars(attribute.value):
                sb.append('=')

            if stringutil.has_chars(attribute.value):
                sb.append('"')
            sb.append(attribute.value)
            if stringutil.has_chars(attribute.value):
                sb.append('"')

            sb.append(' ')

        # Remove space separator after very last attribute.
        if self.__html_tag_token.attributes.count > 0:
            sb.length -= 1

        return sb.to_string()

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Inline

    @property
    def heading_tag_level(self) -> int:
        tag_name = self.tag_name
        # TagName.Length counts UTF-16 code units; two of them here.
        if (len(tag_name.encode("utf-16-le", "surrogatepass")) == 4
                and CultureInfo.invariant_culture.compare_info.is_prefix(
                    tag_name, "h", CompareOptions.IgnoreCase)):
            level = formatterpal.try_parse_int(tag_name[1:])
            if level != -2147483648:
                return level

        return -1

    @property
    def is_cell(self) -> bool:
        return self.tag_name == "td"

    @property
    def is_para_or_heading(self) -> bool:
        return self.tag_name == "p" or self.heading_tag_level != -1

    @property
    def is_self_closing(self) -> bool:
        return self.__html_tag_token.is_self_closing

    @property
    def is_start(self) -> bool:
        return self.__html_tag_token.is_start

    @property
    def is_table(self) -> bool:
        return self.tag_name == "table"

    @property
    def raw_text(self) -> str:
        sb = StringBuilder("<") if self.__html_tag_token.is_start else StringBuilder("</")
        name = self.__html_tag_token.name

        sb.append(name)

        if stringutil.has_chars(self.attributes_text):
            if name == "http:" or name == "http":
                sb.append("//")
            elif not CultureInfo.invariant_culture.compare_info.is_suffix(
                    name, ":", CompareOptions.None_):
                sb.append(' ')

            sb.append(self.attributes_text)

        if self.__html_tag_token.is_start and self.__html_tag_token.is_self_closing:
            sb.append('/')

        sb.append('>')

        return sb.to_string()

    @property
    def tag_name(self) -> str:
        tag_name = self.__html_tag_token.name.replace(markdownutil.SoftLineBreakChar, ' ')
        return stringutil.remove_all_whitespaces(tag_name).to_string()

    @property
    def text(self) -> str:
        return self.raw_text

    def to_string(self) -> str:
        return f"HtmlTagBlock: '{self.tag_name}'"

    def __str__(self) -> str:
        return self.to_string()

    def try_append(self, block: Block) -> bool:
        return False

    def try_parse(self, txtLine: str, start: int) -> bool:
        return False

    @property
    def type_(self) -> BlockType:
        return BlockType.HtmlTag

    def write(self, context: 'MarkdownReaderContext') -> None:
        # There is no children, so just Open and Close.
        if self.__html_tag_token.is_start:
            context.open(self)
        else:
            context.close(self)
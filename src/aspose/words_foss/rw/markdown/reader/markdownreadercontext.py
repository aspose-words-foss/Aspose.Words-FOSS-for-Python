from __future__ import annotations
from aspose.words_foss.rw.markdown.reader.markdownreadercontext_partial_part_1 import MarkdownReaderContext_partial_part_1
from aspose.words_foss.rw.markdown.reader.markdownreadercontext_partial_part_2 import MarkdownReaderContext_partial_part_2
from aspose.words_foss.rw.markdown.reader.markdownreadercontext_partial_part_3 import MarkdownReaderContext_partial_part_3
from aspose.words_foss.rw.markdown.reader.markdownreadercontext_partial_part_4 import MarkdownReaderContext_partial_part_4
from aspose.words_foss.rw.markdown.reader.markdownreadercontext_partial_part_5 import MarkdownReaderContext_partial_part_5
from aspose.words_foss.rw.markdown.reader.markdownreadercontext_partial_part_6 import MarkdownReaderContext_partial_part_6

from aspose.foundation.collections.caseinsensitivehashset import CaseInsensitiveHashSet
from aspose.words_foss.model.document.document import Document
from dotnet.drawing import Color
from aspose.words_foss.model.footnotes.footnote import Footnote
from aspose.words_foss.model.lists.list import List
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.markdown.htmltagblock import HtmlTagBlock
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.borders.textureindex import TextureIndex
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    HtmlTagBlock = _lazy_import(globals(), 'HtmlTagBlock', 'aspose.words_foss.rw.markdown.htmltagblock', 'HtmlTagBlock')
    TextureIndex = _lazy_import(globals(), 'TextureIndex', 'aspose.words_foss.model.borders.textureindex', 'TextureIndex')


class MarkdownReaderContext(MarkdownReaderContext_partial_part_1, MarkdownReaderContext_partial_part_2, MarkdownReaderContext_partial_part_3, MarkdownReaderContext_partial_part_4, MarkdownReaderContext_partial_part_5, MarkdownReaderContext_partial_part_6):
    __static_init_arg_0: list[str] = [
    'p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'i', 'b', 'u', 'sup', 'sub', 'strong', 'strike', 'del',
    's', 'br', 'table', 'tr', 'td', 'code', 'html', 'head', 'meta', 'title', 'div', 'span', 'body',
]
    __known_html_tag_names: CaseInsensitiveHashSet = CaseInsensitiveHashSet()

    @classmethod
    def _static_init(cls) -> None:
        for table_index in range(len(cls.__static_init_arg_0)):
            cls.__known_html_tag_names.add(cls.__static_init_arg_0[table_index])

    def __init__(self, document: Document) -> None:
        self.__last_opened_block: Block = None
        self.__last_closed_block: Block = None
        self.__bullet_marker_to_list: IntToObjDictionary[List] = None
        self.__blocks_chain_hashcode_to_style: IntToObjDictionary[Style] = IntToObjDictionary()
        self.__level_lists: list[List] = [None] * 9
        self.__list_containers: IntToObjDictionary[ContainerBlock] = IntToObjDictionary()
        self.__used_block_styles: StringToIntDictionary = StringToIntDictionary(3)
        self.__bold_count: int = 0
        self.__italic_count: int = 0
        self.__strikethrough_count: int = 0
        self.__underline_count: int = 0
        self.__superscript_count: int = 0
        self.__subscript_count: int = 0
        self.__footnote: Footnote = None
        self.__saved_bold_count: int = 0
        self.__saved_italic_count: int = 0
        self.__saved_strikethrough_count: int = 0
        self.__saved_underline_count: int = 0
        self.__saved_superscript_count: int = 0
        self.__saved_subscript_count: int = 0
        self.__html_builder: StringBuilder = StringBuilder()
        self.__html_tag_starts: StringToIntDictionary = StringToIntDictionary()


        self.__builder: DocumentBuilder = DocumentBuilder(document)

        # Disable bold and italic explicitly to exclude affecting from a parent styles.
        self.__builder.bold = False
        self.__builder.italic = False
        self.__builder.font.strike_through = False

        # Set defaults for cute looking.
        default_para_pr = document.styles.default_para_pr
        default_para_pr.space_after = 160

        default_run_pr = document.styles.default_run_pr
        default_run_pr.name = "Calibri"
        default_run_pr.size = 22
        default_run_pr.size_bi = 22

        # Lets Normal inherit font size from the defaults.
        normal_style = self.__builder.document.styles.get_by_name("Normal", True)
        normal_style.run_pr.remove(fontattr.Size)
        normal_style.run_pr.remove(fontattr.SizeBi)

    def add_to_html_tags_start_count(self, name: str, value: int) -> None:
        count = self.__html_tag_starts[name]
        if StringToIntDictionary.is_null_substitute(count):
            count = 0

        if count <= 0 and value < 0:
            return

        self.__html_tag_starts[name] = count + value

    @property
    def builder(self) -> DocumentBuilder:
        return self.__builder

    @property
    def bullet_marker_to_list(self) -> IntToObjDictionary[List]:
        if self.__bullet_marker_to_list is None:
            self.__bullet_marker_to_list = IntToObjDictionary(4)

        return self.__bullet_marker_to_list

    def dec_html_tags_start_count(self, name: str) -> None:
        self.add_to_html_tags_start_count(name, -1)

    @staticmethod
    def decorate_code(style: Style) -> None:
        shading = Shading()
        shading.foreground_pattern_color = Color.from_argb(0xE2, 0xE2, 0xE2)
        shading.texture = TextureIndex.TextureSolid
        style.para_pr.shading = shading

        style.run_pr.name = "Consolas"
        style.run_pr.size = 20
        style.run_pr.size_bi = 20

    @staticmethod
    def decorate_inline_code(style: Style) -> None:
        style.run_pr.name = "Consolas"
        style.run_pr.color = DrColor.from_argb(0xC7, 0x25, 0x4E)
        style.run_pr.highlight_color = DrColor.from_argb(0xF9, 0xF2, 0xF4)
        style.run_pr.size = 20
        style.run_pr.size_bi = 20

    def fetch_style(self, name: str, styleType: StyleType) -> Style:
        # Try get an existing style.
        style = self.__builder.document.styles.get_by_name(name, True)

        # Create a new style.
        if style is None:
            style = self.__builder.document.styles.add(styleType, name)

        return style

    @property
    def html_tags_started_count(self) -> int:
        count = 0
        for tag_name in self.__html_tag_starts.keys:
            count += self.__html_tag_starts[tag_name]

        return count

    def inc_html_tags_start_count(self, name: str) -> None:
        self.add_to_html_tags_start_count(name, 1)

    @property
    def is_in_html(self) -> bool:
        return self.html_tags_started_count > 0

    @property
    def is_in_html_cell(self) -> bool:
        start = self.__last_opened_block
        if not isinstance(start, HtmlTagBlock):
            return False

        if start.tag_name != "td":
            return False

        end = self.__last_closed_block
        if not isinstance(end, HtmlTagBlock):
            return True

        if end.tag_name != "td":
            return True

        # Actually HTML tag pair can be even in another Paragraph. But for a while let's just check
        # this simple case with common parent.
        next_sibling = start.next_sibling
        while next_sibling is not None:
            # If </td> is after <td>, then this <td> is closed. Then we are not inside a cell.
            if end is next_sibling:
                return False

            next_sibling = next_sibling.next_sibling

        return True

    def save_current_formatting(self) -> None:
        self.__builder.push_font()
        self.__builder.push_para_pr()

        self.__saved_bold_count = self.__bold_count
        self.__saved_italic_count = self.__italic_count
        self.__saved_strikethrough_count = self.__strikethrough_count
        self.__saved_underline_count = self.__underline_count
        self.__saved_superscript_count = self.__superscript_count
        self.__saved_subscript_count = self.__subscript_count

    def start_footnote_paragraph(self) -> None:
        # The very first paragraph of Footnote definition was auto-created along with the Footnote
        # and originally contains only the footnote's marker with rest of text empty.
        # So, we just re-use it.
        # Note, even if this is a completely empty paragraph, it will have at least 2 children:
        # footnote Reference and space char after it as separator.
        if (self.__footnote.paragraphs.count == 1) and (self.__footnote.paragraphs[0].get_child_nodes(NodeType.Any, False).count == 1):
            footnote_para = self.__footnote.paragraphs[0]
        else:
            footnote_para = Paragraph(self.__builder.document)
            self.__footnote.paragraphs.add(footnote_para)

        self.__builder.move_to(footnote_para)

        # Write one space character as a separator between Footnote marker and text for a very first line.
        if self.__footnote.paragraphs.count == 1:
            self.__builder.write(" ")

    def write_text(self, text: str) -> None:
        html_tag_block = self.__last_opened_block if isinstance(self.__last_opened_block, HtmlTagBlock) else None
        if self.is_in_html and html_tag_block is not None:
            tag_name = html_tag_block.tag_name
            if tag_name == "tr" or tag_name == "table":
                # Don't write whitespace characters located between some HTML tags.
                # This can be also SoftLineBreaks.
                if text and text.strip():
                    self.__builder.write(text)
            elif tag_name == "td":
                # If 'td' block is still opened, then we can write text into it.
                # Otherwise, write text directly to the document Builder.
                if self.is_in_html_cell:
                    self.__html_builder.append(text)
                elif text and text.strip():
                    self.__builder.write(text)
            else:
                # As we inside raw HTML block, then append text to HTML StringBuilder.
                self.__html_builder.append(text)
        else:
            self.__builder.write(text)


MarkdownReaderContext._static_init()
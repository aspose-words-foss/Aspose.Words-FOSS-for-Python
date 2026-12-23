from __future__ import annotations
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
from aspose.words_foss.model.document.idocumentwriter import IDocumentWriter
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.sections.section import Section
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts import fontutil
    from aspose.words_foss.model.formatting import fontattr
    from dotnet.encoding import StreamWriter
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.saving.saveoutputparameters import SaveOutputParameters
    from aspose.words_foss.model.sections.story import Story
    from aspose.words_foss.model.saving.txtexportheadersfootersmode import TxtExportHeadersFootersMode
    from aspose.words_foss.model.saving.txtsaveoptionsbase import TxtSaveOptionsBase
else:
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    StreamWriter = _lazy_import(globals(), 'StreamWriter', 'dotnet.encoding', 'StreamWriter')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    SaveOutputParameters = _lazy_import(globals(), 'SaveOutputParameters', 'aspose.words_foss.model.saving.saveoutputparameters', 'SaveOutputParameters')
    TxtExportHeadersFootersMode = _lazy_import(globals(), 'TxtExportHeadersFootersMode', 'aspose.words_foss.model.saving.txtexportheadersfootersmode', 'TxtExportHeadersFootersMode')


class TxtWriterBase(DocumentVisitor, IDocumentWriter):
    __headers_footers_sorted_types: list[HeaderFooterType] = [
        HeaderFooterType.HeaderEven,
        HeaderFooterType.HeaderPrimary,
        HeaderFooterType.FooterEven,
        HeaderFooterType.FooterPrimary,
        HeaderFooterType.HeaderFirst,
        HeaderFooterType.FooterFirst,
    ]

    def __init__(self) -> None:
        super().__init__()
        self.__save_info: SaveInfo = None
        self.__save_options_base: TxtSaveOptionsBase = None
        self.__document: DocumentBase = None
        self.__builder: StringBuilder = None
        self.__main_builder: StringBuilder = None
        self.__headers_footers_builder: StringBuilder = None

    def after_node_accepted(self, node: Node) -> None:
        pass

    def before_node_accepted(self, node: Node) -> None:
        if node.node_type == NodeType.StructuredDocumentTagRangeStart:
            node.accept_as_composite_node(self)

    @property
    def builder(self) -> StringBuilder:
        return self.__builder

    @property
    def document(self) -> DocumentBase:
        return self.__document

    @staticmethod
    def get_text(run: Run) -> str:
        text = run.text

        if run.run_pr.contains(fontattr.Ruby):
            ruby = run.run_pr[fontattr.Ruby]
            text = ruby.get_text()

        if run.font.all_caps or TxtWriterBase.is_paragraph_all_caps(run):
            text = CultureInfo.current_culture.text_info.to_upper(text)

        # WORDSNET-25757 Convert text with single character (that is most probably symbol entity (<w:sym> element in DOCX))
        # with Wingding font from PUA to analogue character from some other Unicode area.
        # C# Length counts UTF-16 code units: a length of 1 is one code point in the BMP.
        if (len(text) == 1 and ord(text) <= 0xFFFF
                and run.run_pr.complex_name_ascii.resolve(run.document.get_theme_internal()) == "Wingdings"):
            return fontutil.wingding_to_unicode(text[0])

        return text

    @property
    def headers_footers_builder(self) -> StringBuilder:
        return self.__headers_footers_builder

    def init(self, doc: DocumentBase, saveOptions: TxtSaveOptionsBase) -> None:
        # Handling of char array TxtWriter.gSimplifiedBulletsCharacters is based on these constants.
        # Fix this handling inside ListNumberGenerator class if assertions are violated.

        self.__document = doc
        self.__save_options_base = saveOptions

        self.__main_builder = StringBuilder()
        self.__headers_footers_builder = StringBuilder()

        self.switch_to_builder(self.__main_builder)

    @staticmethod
    def is_paragraph_all_caps(run: Run) -> bool:
        parent_paragraph = run.parent_paragraph

        return (parent_paragraph is not None
                and parent_paragraph.paragraph_style is not None
                and parent_paragraph.paragraph_style.font is not None
                and parent_paragraph.paragraph_style.font.all_caps)

    @property
    def main_builder(self) -> StringBuilder:
        return self.__main_builder

    @property
    def save_info(self) -> SaveInfo:
        return self.__save_info

    @save_info.setter
    def save_info(self, value: SaveInfo) -> None:
        self.__save_info = value

    @property
    def save_options_base(self) -> TxtSaveOptionsBase:
        return self.__save_options_base

    def save_to_stream(self, saveInfo: SaveInfo) -> SaveOutputParameters:
        self.save_info = saveInfo

        self.init(saveInfo.Document, saveInfo.SaveOptions)

        child = self.__document.first_child
        while child is not None:
            self.write_section(child)
            child = child.next_sibling
        self.document.accept_end(self)

        # Save the text to the stream.
        writer = StreamWriter(saveInfo.Stream, self.__save_options_base.encoding)
        writer.write(self.__builder.to_string())
        writer.write(self.__headers_footers_builder.to_string())

        # Just flush, but do not close the stream because closing is the client's responsibility.
        writer.flush()

        return SaveOutputParameters("text/plain")

    def save_to_string(self, node: Node, saveOptions: TxtSaveOptionsBase) -> str:
        # FOSS

        self.init(node.document, saveOptions)

        self.before_node_accepted(node)
        node.accept(self)
        self.after_node_accepted(node)

        return self.builder.to_string()

    def switch_to_builder(self, builder: StringBuilder) -> None:
        self.__builder = builder

    def write_all_headers_footers(self, section: Section) -> None:
        # Switch to specified string builder.
        self.switch_to_builder(self.headers_footers_builder)

        for header_footer_type in TxtWriterBase.__headers_footers_sorted_types:
            self.write_header_footer(section, header_footer_type)
            # Insert paragraph break after each HeaderFooter to mimic Word behavior.
            if section.headers_footers[header_footer_type] is not None:
                self.__builder.append(self.save_options_base.paragraph_break)

        self.switch_to_builder(self.main_builder)

    def write_header_footer(self, section: Section, headerFooterType: HeaderFooterType) -> None:
        header = section.headers_footers[headerFooterType]
        if header is not None:
            self.write_story(header)

    def write_section(self, section: Section) -> None:
        if self.save_options_base.export_headers_footers_mode == TxtExportHeadersFootersMode.AllAtEnd:
            # When headers and footers are exported using this mode, their text is collected and
            # written at the very end of the document instead of at the current section.
            self.write_all_headers_footers(section)

        if self.save_options_base.export_headers_footers_mode == TxtExportHeadersFootersMode.PrimaryOnly:
            self.write_header_footer(section, HeaderFooterType.HeaderPrimary)

        if section.body is not None:
            self.write_story(section.body)

        if self.save_options_base.export_headers_footers_mode == TxtExportHeadersFootersMode.PrimaryOnly:
            self.write_header_footer(section, HeaderFooterType.FooterPrimary)

    def write_story(self, story: Story) -> None:
        story.accept(self)
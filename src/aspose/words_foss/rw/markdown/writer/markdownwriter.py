from __future__ import annotations
from aspose.words_foss.rw.markdown.writer.markdownwriter_partial_part_1 import MarkdownWriter_partial_part_1
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.saving.markdownsaveoptions import MarkdownSaveOptions
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.rw.txt.writer.txtwriterbase import TxtWriterBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.saving.htmlofficemathoutputmode import HtmlOfficeMathOutputMode
    from aspose.words_foss.model.saving.htmlsaveoptions import HtmlSaveOptions
    from aspose.words_foss.rw.markdown.writer.markdownfootnotewriter import MarkdownFootnoteWriter
    from aspose.words_foss.rw.markdown.writer.markdownimagewriter import MarkdownImageWriter
    from aspose.words_foss.rw.markdown.writer.markdownlinkdefinitionwriter import MarkdownLinkDefinitionWriter
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    HtmlOfficeMathOutputMode = _lazy_import(globals(), 'HtmlOfficeMathOutputMode', 'aspose.words_foss.model.saving.htmlofficemathoutputmode', 'HtmlOfficeMathOutputMode')
    HtmlSaveOptions = _lazy_import(globals(), 'HtmlSaveOptions', 'aspose.words_foss.model.saving.htmlsaveoptions', 'HtmlSaveOptions')
    MarkdownFootnoteWriter = _lazy_import(globals(), 'MarkdownFootnoteWriter', 'aspose.words_foss.rw.markdown.writer.markdownfootnotewriter', 'MarkdownFootnoteWriter')
    MarkdownImageWriter = _lazy_import(globals(), 'MarkdownImageWriter', 'aspose.words_foss.rw.markdown.writer.markdownimagewriter', 'MarkdownImageWriter')
    MarkdownLinkDefinitionWriter = _lazy_import(globals(), 'MarkdownLinkDefinitionWriter', 'aspose.words_foss.rw.markdown.writer.markdownlinkdefinitionwriter', 'MarkdownLinkDefinitionWriter')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class MarkdownWriter(MarkdownWriter_partial_part_1, TxtWriterBase):
    __horizontal_rule: str = "-----"

    def __init__(self) -> None:
        super().__init__()
        self.RawHtmlSaveOptions: HtmlSaveOptions = HtmlSaveOptions.create_save_fragment_options()
        self.__html_syntax_consumers: int = 0
        self.__table_writers: 'list[MarkdownTableWriter]' = []
        self.__field_writers: 'list[MarkdownFieldWriter]' = []
        self.__paragraph_writers: 'list[MarkdownParagraphWriter]' = []
        self.__prev_paragraph_writer: 'MarkdownParagraphWriter' = None
        self.__image_writer: MarkdownImageWriter = None
        self.__bookmarks: list[str] = []
        self.__footnote_writer: MarkdownFootnoteWriter = None
        self.__link_definition_writer: MarkdownLinkDefinitionWriter = None
        self.__is_list_labels_updated: bool = False
        self.RawHtmlSaveOptions.office_math_output_mode = HtmlOfficeMathOutputMode.MathML

    @property
    def footnote_writer(self) -> MarkdownFootnoteWriter:
        if self.__footnote_writer is None:
            self.__footnote_writer = MarkdownFootnoteWriter()
        return self.__footnote_writer

    @property
    def image_writer(self) -> MarkdownImageWriter:
        if self.__image_writer is None:
            # WORDSNET-24219 Set FileName in automatic mode when saving into FileStream.
            file_name = self.save_info.file_name
            if file_name is None:
                # FileStream.Name: the name a file stream was opened with
                stream_name = getattr(self.save_info.Stream, "name", None)
                if isinstance(stream_name, str):
                    file_name = stream_name
            self.__image_writer = MarkdownImageWriter(file_name, self.save_options, self.link_definition_writer)
        return self.__image_writer

    @property
    def is_in_footnote(self) -> bool:
        return self.__footnote_writer.is_in_footnote

    @staticmethod
    def is_in_text_box(node: Node) -> bool:
        shape = node.get_ancestor(NodeType.Shape)
        if not isinstance(shape, Shape):
            return False
        return shape.shape_type == ShapeType.TextBox

    @property
    def link_definition_writer(self) -> MarkdownLinkDefinitionWriter:
        if self.__link_definition_writer is None:
            self.__link_definition_writer = MarkdownLinkDefinitionWriter(self)
        return self.__link_definition_writer

    @property
    def prev_paragraph_writer(self) -> 'MarkdownParagraphWriter':
        return self.__prev_paragraph_writer

    @prev_paragraph_writer.setter
    def prev_paragraph_writer(self, value: 'MarkdownParagraphWriter') -> None:
        if value is not None:
            self.__prev_paragraph_writer = value

    @property
    def save_options(self) -> MarkdownSaveOptions:
        return self.save_options_base

    @property
    def use_html_syntax(self) -> bool:
        return self.__html_syntax_consumers > 0

    def visit_document_end(self, doc: Document) -> VisitorAction:
        self.footnote_writer.write_definitions(self)
        self.link_definition_writer.write_definitions(self)
        return VisitorAction.Continue

    def visit_header_footer_start(self, headerFooter: HeaderFooter) -> VisitorAction:
        self.__prev_paragraph_writer = None
        return VisitorAction.Continue
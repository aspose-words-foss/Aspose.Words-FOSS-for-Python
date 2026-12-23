from __future__ import annotations

from aspose.words_foss.rw.html.reader.htmltablereader_partial_part_1 import HtmlTableReader_partial_part_1
from aspose.words_foss.rw.html.reader.htmltablereader_partial_part_2 import HtmlTableReader_partial_part_2
from aspose.words_foss.rw.html.reader.htmltablereader_partial_part_3 import HtmlTableReader_partial_part_3
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.reader.htmlblockreader import HtmlBlockReader
    from aspose.words_foss.rw.html.reader.htmlcell import HtmlCell
    from aspose.words_foss.rw.html.reader.commonborder.htmlcommonborderresolver import HtmlCommonBorderResolver
    from aspose.words_foss.rw.html.reader.htmlhyperlinkresolver import HtmlHyperlinkResolver
    from aspose.words_foss.rw.html.reader.htmlrow import HtmlRow
    from aspose.words_foss.rw.html.reader.htmlrowgroup import HtmlRowGroup
    from aspose.words_foss.rw.html.reader.htmltable import HtmlTable
    from aspose.words_foss.rw.html.reader.ihtmlnodeprocessor import IHtmlNodeProcessor
    from aspose.words_foss.rw.html.css.documentstyleresolver.itableformatter import ITableFormatter


class HtmlTableReader(HtmlTableReader_partial_part_1, HtmlTableReader_partial_part_2, HtmlTableReader_partial_part_3):
    def __init__(self, builder: DocumentBuilder, cssStyleTracker: CssStyleTracker, tableFormatter: ITableFormatter, commonBorderResolver: HtmlCommonBorderResolver, nodeProcessor: IHtmlNodeProcessor, applyFormattingAsMsWord: bool, htmlBlockReader: HtmlBlockReader, hyperlinkResolver: HtmlHyperlinkResolver) -> None:

        self.__builder: DocumentBuilder = builder
        self.__css_style_tracker: CssStyleTracker = cssStyleTracker
        self.__table_formatter: ITableFormatter = tableFormatter
        self.__common_border_resolver: HtmlCommonBorderResolver = commonBorderResolver
        self.__node_processor: IHtmlNodeProcessor = nodeProcessor
        self.__apply_formatting_as_ms_word: bool = applyFormattingAsMsWord
        self.__html_block_reader: HtmlBlockReader = htmlBlockReader
        self.__hyperlink_resolver: HtmlHyperlinkResolver = hyperlinkResolver
        self.__html_table: HtmlTable = None
        self.__current_row_group: HtmlRowGroup = None
        self.__current_html_row: HtmlRow = None
        self.__current_html_cell: HtmlCell = None
        self.__current_html_row_can_be_table_header: bool = False
        self.__is_rtl_table: bool = False
        self.__inside_horizontal_css_border: CssBorder = None
        self.__inside_vertical_css_border: CssBorder = None
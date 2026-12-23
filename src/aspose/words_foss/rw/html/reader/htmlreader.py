from __future__ import annotations
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_1 import HtmlReader_partial_part_1
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_2 import HtmlReader_partial_part_2
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_3 import HtmlReader_partial_part_3
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_4 import HtmlReader_partial_part_4
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_5 import HtmlReader_partial_part_5
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_6 import HtmlReader_partial_part_6
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_7 import HtmlReader_partial_part_7
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_8 import HtmlReader_partial_part_8
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_9 import HtmlReader_partial_part_9
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_10 import HtmlReader_partial_part_10
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_11 import HtmlReader_partial_part_11
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_12 import HtmlReader_partial_part_12
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_13 import HtmlReader_partial_part_13
from aspose.words_foss.rw.html.reader.htmlreader_partial_part_14 import HtmlReader_partial_part_14

from typing import overload

from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.footnotes.footnote import Footnote
from aspose.words_foss.rw.html.reader.ihtmlnodeprocessor import IHtmlNodeProcessor
from aspose.words_foss.model.document.loadformat import LoadFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.rw.html.css.cssresolver import CssResolver
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter import DocumentFormatter
    from aspose.words_foss.rw.html.parser.feature import Feature
    from aspose.words_foss.rw.html.parser.features import Features
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.rw.html.reader.htmlbiditextarranger import HtmlBidiTextArranger
    from aspose.words_foss.rw.html.reader.htmlblockreader import HtmlBlockReader
    from aspose.words_foss.rw.html.reader.commonborder.htmlcommonborderresolver import HtmlCommonBorderResolver
    from aspose.words_foss.rw.html.reader.htmlcontrolreader import HtmlControlReader
    from aspose.words_foss.rw.html.css.htmlelementcategorizer import HtmlElementCategorizer
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.reader.htmlfixedpagedetector import HtmlFixedPageDetector
    from aspose.words_foss.rw.html.reader.htmlfixedwidthspanreader import HtmlFixedWidthSpanReader
    from aspose.words_foss.rw.html.reader.htmlfontfallbackutil import HtmlFontFallbackUtil
    from aspose.words_foss.rw.html.reader.htmlhyperlinkresolver import HtmlHyperlinkResolver
    from aspose.words_foss.rw.html.reader.htmllistreader import HtmlListReader
    from aspose.words_foss.rw.html.reader.htmllistreadermanager import HtmlListReaderManager
    from aspose.words_foss.rw.html.reader.htmloptionelementinfo import HtmlOptionElementInfo
    from aspose.words_foss.model.loading.htmlreadersettings import HtmlReaderSettings
    from aspose.words_foss.rw.htmlcommon.htmlresourceloader import HtmlResourceLoader
    from aspose.words_foss.rw.html.reader.htmlrubyreader import HtmlRubyReader
    from aspose.words_foss.rw.html.reader.htmltable import HtmlTable
    from aspose.words_foss.rw.html.reader.htmltablereader import HtmlTableReader
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    Feature = _lazy_import(globals(), 'Feature', 'aspose.words_foss.rw.html.parser.feature', 'Feature')
    Features = _lazy_import(globals(), 'Features', 'aspose.words_foss.rw.html.parser.features', 'Features')
    HtmlBlockReader = _lazy_import(globals(), 'HtmlBlockReader', 'aspose.words_foss.rw.html.reader.htmlblockreader', 'HtmlBlockReader')
    HtmlCommonBorderResolver = _lazy_import(globals(), 'HtmlCommonBorderResolver', 'aspose.words_foss.rw.html.reader.commonborder.htmlcommonborderresolver', 'HtmlCommonBorderResolver')
    HtmlFixedPageDetector = _lazy_import(globals(), 'HtmlFixedPageDetector', 'aspose.words_foss.rw.html.reader.htmlfixedpagedetector', 'HtmlFixedPageDetector')
    HtmlHyperlinkResolver = _lazy_import(globals(), 'HtmlHyperlinkResolver', 'aspose.words_foss.rw.html.reader.htmlhyperlinkresolver', 'HtmlHyperlinkResolver')
    HtmlListReaderManager = _lazy_import(globals(), 'HtmlListReaderManager', 'aspose.words_foss.rw.html.reader.htmllistreadermanager', 'HtmlListReaderManager')
    HtmlTable = _lazy_import(globals(), 'HtmlTable', 'aspose.words_foss.rw.html.reader.htmltable', 'HtmlTable')
    HtmlTableReader = _lazy_import(globals(), 'HtmlTableReader', 'aspose.words_foss.rw.html.reader.htmltablereader', 'HtmlTableReader')


class HtmlReader(HtmlReader_partial_part_1, HtmlReader_partial_part_2, HtmlReader_partial_part_3, HtmlReader_partial_part_4, HtmlReader_partial_part_5, HtmlReader_partial_part_6, HtmlReader_partial_part_7, HtmlReader_partial_part_8, HtmlReader_partial_part_9, HtmlReader_partial_part_10, HtmlReader_partial_part_11, HtmlReader_partial_part_12, HtmlReader_partial_part_13, HtmlReader_partial_part_14, IHtmlNodeProcessor):
    __bidi_context_separator_elements: list[str] = [
    'br', 'input', 'img', 'svg', 'math', 'object', 'embed', 'iframe', 'select', 'option',
    'textarea', 'a', 'ruby', 'table', 'caption', 'th', 'td',
]

    @overload
    def __init__(self, settings: HtmlReaderSettings, loadFormat: LoadFormat, resourceLoader: HtmlResourceLoader, /) -> None: ...
    @overload
    def __init__(self, settings: HtmlReaderSettings, loadFormat: LoadFormat, resourceLoader: HtmlResourceLoader, bookmarkNames: HashSetGeneric[str], /) -> None: ...
    def __init__(self, settings: HtmlReaderSettings, loadFormat: LoadFormat, resourceLoader: HtmlResourceLoader, bookmarkNames: HashSetGeneric[str] = ..., /) -> None:
        if bookmarkNames is ...:
            bookmarkNames = None


        self.__supported_features: Features = None
        self.__resource_loader: HtmlResourceLoader = resourceLoader
        self.__load_format: LoadFormat = loadFormat
        self.__last_node_in_cur_paragraph: Node = None
        self.__builder: DocumentBuilder = None
        self.__base_uri: str = None
        self.__table_nesting_level: int = 0
        self.__list_reader_manager: HtmlListReaderManager = HtmlListReaderManager()
        self.__fixed_width_span_reader: HtmlFixedWidthSpanReader = None
        self.__text_is_in_visual_order: bool = False
        self.__css_resolver: CssResolver = None
        self.__css_style_tracker: CssStyleTracker = None
        self.__style_resolver: DocumentFormatter = None
        self.__element_categorizer: HtmlElementCategorizer = None
        self.__css_rules: list[CssStyleRule] = None
        self.__common_border_resolver: HtmlCommonBorderResolver = HtmlCommonBorderResolver(settings.UseHtmlBlocks)
        self.__is_ignore_hyperlink_content: bool = False
        self.__is_footnote_reference_text: bool = False
        self.__current_footnote: Footnote = None
        self.__comments: IntToObjDictionary[Comment] = IntToObjDictionary()
        self.__comment_range_ends: IntToObjDictionary[CommentRangeEnd] = IntToObjDictionary()
        self.__fully_processed_comments: list[int] = []
        self.__footnotes: IntToObjDictionary[Footnote] = IntToObjDictionary()
        self.__endnotes: IntToObjDictionary[Footnote] = IntToObjDictionary()
        self.__apply_document_wide_formatting: bool = False
        self.__use_document_builder_formatting: bool = False
        self.__base_para_pr: ParaPr = None
        self.__base_paragraph_left_indent: float = 0.0
        self.__base_run_pr: RunPr = None
        self.__bidi_text_arranger: HtmlBidiTextArranger = None
        self.__ignored_any_script_nodes: bool = False
        self.__postponed_page_break_after_always: bool = False
        self.__vml_shape_reader: "HtmlVmlShapeReader" = None
        self.__ruby_reader: HtmlRubyReader = None
        self.__html_font_fallback_util: HtmlFontFallbackUtil = None
        self.__html_control_reader: HtmlControlReader = None
        self.__option_elements: list[HtmlOptionElementInfo] = []
        self.__paragraph_arranger: "HtmlParagraphArranger" = None
        self.__field_nodes_stack: list[FieldChar] = []
        self.__html_block_reader: HtmlBlockReader = HtmlBlockReader(not settings.UseHtmlBlocks, settings.ApplyFormattingAsMsWord)

        # Note that by default the features are not supported; VML images need them.
        if settings.SupportVml:
            self.__supported_features = Features()
            self.__supported_features.add(Feature("vml", 1, 0))
            # VML shapes exported by MS Word may contain parts marked with <!if !mso>.
            self.__supported_features.add(Feature("mso", 1, 0))

        self.__settings: HtmlReaderSettings = settings
        self.__html_hyperlink_resolver: HtmlHyperlinkResolver = HtmlHyperlinkResolver(settings.HyperlinkProcessor, bookmarkNames)
        self.__fixed_page_format_detector: HtmlFixedPageDetector = HtmlFixedPageDetector()

    @property
    def bookmark_ends(self) -> StringToObjDictionary[BookmarkEnd]:
        return self.__html_hyperlink_resolver.bookmark_ends

    def create_list_reader_if_needed(self) -> None:
        if self.current_list_reader is None:
            # WORDSNET-12935 In UseBuilderFormatting mode we don't want to override default positions of list item
            # markers.
            adjust_marker_positions = not self.__use_document_builder_formatting

            self.__list_reader_manager.create_list_reader(
                self.__builder,
                self.__style_resolver,
                self.__resource_loader,
                self.__base_uri,
                self.__base_paragraph_left_indent,
                adjust_marker_positions)

    @property
    def current_list_reader(self) -> HtmlListReader:
        return self.__list_reader_manager.current_list_reader

    def handle_table(self, node: HtmlElementNode) -> bool:

        html_table = HtmlTable.create(node, self.__css_style_tracker, self.__settings.ParseAsXhtml)
        if (html_table.row_count == 0) or (html_table.column_count == 0):
            # HTML reader doesn't create a table if the corresponding HTML table contains only an empty row
            # or only an empty caption. At this case we create bookmarks for the table, empty rows and empty captions.
            self.__html_hyperlink_resolver.add_pending_bookmark_if_needed(node)

            for i in range(html_table.row_count):
                self.__html_hyperlink_resolver.add_pending_bookmark_if_needed(html_table[i].node)

            for i in range(html_table.caption_count):
                self.__html_hyperlink_resolver.add_pending_bookmark_if_needed(html_table.get_caption(i).node)
            return False

        # If there is an empty paragraph just before the table in the HTML document, we should make sure it remains
        # an empty paragraph in the resulting document and is not used to store the table.
        self.__paragraph_arranger.close_current_paragraph_if_empty_in_html()

        # We should insert empty paragraph before table in empty list item.
        # WORDSNET-27545 Insert an empty paragraph only if the table will actually be created.
        self.__paragraph_arranger.insert_empty_paragraph_to_list_item_if_needed()

        self.__table_nesting_level += 1

        # WORDSNET-19132 A table defines a new context for list numbering.
        self.__list_reader_manager.open_new_context()

        table_reader = HtmlTableReader(
            self.__builder,
            self.__css_style_tracker,
            self.__style_resolver,
            self.__common_border_resolver,
            self,
            self.__settings.ApplyFormattingAsMsWord,
            self.__html_block_reader,
            self.__html_hyperlink_resolver)
        table = table_reader.process_table(html_table, self.__table_nesting_level == 1, node)

        # Close the list numbering context defined by this table.
        self.__list_reader_manager.close_context()

        # WORDSNET-7798 Here we have to insert an empty paragraph between adjacent tables
        # or MS Word will concatenate them and change layout.
        self.__html_block_reader.insert_separator_paragraph_before_table(table)

        self.__table_nesting_level -= 1
        return True
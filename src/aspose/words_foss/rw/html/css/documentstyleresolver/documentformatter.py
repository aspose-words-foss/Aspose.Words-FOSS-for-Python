from __future__ import annotations

from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter_partial_part_1 import DocumentFormatter_partial_part_1
from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter_partial_part_2 import DocumentFormatter_partial_part_2
from aspose.words_foss.rw.html.css.documentstyleresolver.itableformatter import ITableFormatter
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import cssborderstyleconverter
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import csspositionstyleconverter
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import csshrulealignmentstyleconverter
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import csshruleheightstyleconverter
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import csshrulenoshadestyleconverter
    from aspose.foundation.bidi.bidilevellist import BidiLevelList
    from aspose.words_foss.rw.html.css.boxmodel.cssboxmodel import CssBoxModel
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.cssfontfaceprovider import CssFontFaceProvider
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.rw.html.css.cssuseragentformatting import CssUserAgentFormatting
    from aspose.words_foss.rw.html.css.documentstyleresolver.fontformatter import FontFormatter
    from aspose.words_foss.rw.html.css.documentstyleresolver.fontformatterhtmlrules import FontFormatterHtmlRules
    from aspose.words_foss.rw.html.css.documentstyleresolver.fontformatterwordrules import FontFormatterWordRules
    from aspose.words_foss.rw.html.css.documentstyleresolver.generatedcontentlistlabelinfo import GeneratedContentListLabelInfo
    from aspose.words_foss.rw.html.css.htmlelementdisplaystate import HtmlElementDisplayState
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
    from aspose.words_foss.model.text.linebreakclear import LineBreakClear
    from aspose.words_foss.rw.html.css.documentstyleresolver.paragraphformatter import ParagraphFormatter
    from aspose.words_foss.rw.html.css.documentstyleresolver.paragraphformatterhtmlrules import ParagraphFormatterHtmlRules
    from aspose.words_foss.rw.html.css.documentstyleresolver.paragraphformatterwordrules import ParagraphFormatterWordRules
    from aspose.words_foss.rw.html.css.documentstyleresolver.sectionformatter import SectionFormatter
    from aspose.words_foss.rw.html.css.documentstyleresolver.sectionformatterhtmlrules import SectionFormatterHtmlRules
    from aspose.words_foss.rw.html.css.documentstyleresolver.sectionformatterwordrules import SectionFormatterWordRules
    from aspose.words_foss.model.drawing.sized import SizeD
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatter import StyleFormatter
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterhtmlrules import StyleFormatterHtmlRules
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterwordrules import StyleFormatterWordRules
else:
    cssborderstyleconverter = _lazy_import(globals(), 'cssborderstyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'cssborderstyleconverter')
    csspositionstyleconverter = _lazy_import(globals(), 'csspositionstyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'csspositionstyleconverter')
    csshrulealignmentstyleconverter = _lazy_import(globals(), 'csshrulealignmentstyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'csshrulealignmentstyleconverter')
    csshruleheightstyleconverter = _lazy_import(globals(), 'csshruleheightstyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'csshruleheightstyleconverter')
    csshrulenoshadestyleconverter = _lazy_import(globals(), 'csshrulenoshadestyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'csshrulenoshadestyleconverter')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    CssUserAgentFormatting = _lazy_import(globals(), 'CssUserAgentFormatting', 'aspose.words_foss.rw.html.css.cssuseragentformatting', 'CssUserAgentFormatting')
    FontFormatterHtmlRules = _lazy_import(globals(), 'FontFormatterHtmlRules', 'aspose.words_foss.rw.html.css.documentstyleresolver.fontformatterhtmlrules', 'FontFormatterHtmlRules')
    FontFormatterWordRules = _lazy_import(globals(), 'FontFormatterWordRules', 'aspose.words_foss.rw.html.css.documentstyleresolver.fontformatterwordrules', 'FontFormatterWordRules')
    ParagraphFormatterHtmlRules = _lazy_import(globals(), 'ParagraphFormatterHtmlRules', 'aspose.words_foss.rw.html.css.documentstyleresolver.paragraphformatterhtmlrules', 'ParagraphFormatterHtmlRules')
    ParagraphFormatterWordRules = _lazy_import(globals(), 'ParagraphFormatterWordRules', 'aspose.words_foss.rw.html.css.documentstyleresolver.paragraphformatterwordrules', 'ParagraphFormatterWordRules')
    SectionFormatterHtmlRules = _lazy_import(globals(), 'SectionFormatterHtmlRules', 'aspose.words_foss.rw.html.css.documentstyleresolver.sectionformatterhtmlrules', 'SectionFormatterHtmlRules')
    SectionFormatterWordRules = _lazy_import(globals(), 'SectionFormatterWordRules', 'aspose.words_foss.rw.html.css.documentstyleresolver.sectionformatterwordrules', 'SectionFormatterWordRules')
    StyleFormatterHtmlRules = _lazy_import(globals(), 'StyleFormatterHtmlRules', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterhtmlrules', 'StyleFormatterHtmlRules')
    StyleFormatterWordRules = _lazy_import(globals(), 'StyleFormatterWordRules', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterwordrules', 'StyleFormatterWordRules')


class DocumentFormatter(DocumentFormatter_partial_part_1, DocumentFormatter_partial_part_2, ITableFormatter):
    @overload
    def __init__(self, document: Document, styleTracker: CssStyleTracker, isLoadingHtmlAltChunk: bool, /) -> None: ...
    @overload
    def __init__(self, document: Document, defaultParagraphIstd: int, defaultFontIstd: int, omittedUserAgentFormatting: CssUserAgentFormatting, styleTracker: CssStyleTracker, useHtmlBlocks: bool, cssFontFaceProvider: CssFontFaceProvider, /) -> None: ...
    def __init__(self, document: Document, styleTracker: CssStyleTracker | int, isLoadingHtmlAltChunk: bool | int, omittedUserAgentFormatting: CssUserAgentFormatting = ..., styleTracker_5: CssStyleTracker = ..., useHtmlBlocks: bool = ..., cssFontFaceProvider: CssFontFaceProvider = ..., /) -> None:
        if styleTracker_5 is ...:

            self.__document: Document = document
            self.__css_style_tracker: CssStyleTracker = styleTracker
            self.__paragraph_formatter: ParagraphFormatter = ParagraphFormatterWordRules()
            self.__font_formatter: FontFormatter = FontFormatterWordRules(self.__document.font_provider, isLoadingHtmlAltChunk)
            self.__style_formatter: StyleFormatter = StyleFormatterWordRules(
                self.__document,
                self.__css_style_tracker,
                self.__paragraph_formatter,
                self.__font_formatter)
            self.__section_formatter: SectionFormatter = SectionFormatterWordRules(
                self.__document,
                self.__css_style_tracker)
            self.__remove_duplicate_direct_formatting: bool = True
        else:
            default_paragraph_istd = styleTracker
            default_font_istd = isLoadingHtmlAltChunk
            style_tracker = styleTracker_5
            use_html_blocks = useHtmlBlocks
            css_font_face_provider = cssFontFaceProvider
            omitted_user_agent_formatting = omittedUserAgentFormatting


            self.__document = document
            self.__css_style_tracker = style_tracker
            apply_user_agent_styles = (omitted_user_agent_formatting & CssUserAgentFormatting.Font) == 0
            self.__font_formatter = FontFormatterHtmlRules(apply_user_agent_styles, css_font_face_provider, self.__document.font_provider)
            self.__paragraph_formatter = ParagraphFormatterHtmlRules(use_html_blocks)
            self.__style_formatter = StyleFormatterHtmlRules(
                self.__document,
                self.__css_style_tracker,
                default_paragraph_istd,
                default_font_istd,
                self.__font_formatter,
                self.__paragraph_formatter)
            self.__section_formatter = SectionFormatterHtmlRules(
                self.__document,
                self.__css_style_tracker)
            self.__remove_duplicate_direct_formatting = False

    @property
    def before_pseudo_element_declarations(self) -> CssDeclarationCollection:
        return self.__css_style_tracker.before_pseudo_element_declarations

    @property
    def box_model(self) -> CssBoxModel:
        return self.__css_style_tracker.box_model

    @property
    def current_element(self) -> IHtmlElementProvider:
        return self.__css_style_tracker.current_element

    @property
    def current_element_has_children(self) -> bool:
        return self.__css_style_tracker.current_element_has_children

    @property
    def element_declarations(self) -> CssDeclarationCollection:
        return self.__css_style_tracker.element_declarations

    @property
    def element_display_state(self) -> HtmlElementDisplayState:
        return self.__css_style_tracker.element_display_state

    @property
    def element_display_type(self) -> CssDisplayType:
        return self.__css_style_tracker.element_display_type

    def get_active_bidi_levels(self) -> BidiLevelList:
        return self.__css_style_tracker.get_active_bidi_levels()

    def get_all_page_declarations(self) -> CssDeclarationCollection:
        return self.__css_style_tracker.get_all_page_declarations()

    def get_counter_value(self, counterName: str) -> int:
        return self.__css_style_tracker.get_counter_value(counterName)

    def get_effective_parent_element_size(self) -> SizeD:
        return self.__css_style_tracker.get_effective_parent_element_size()

    def get_generated_content(self) -> str:
        return self.__css_style_tracker.get_generated_content()

    def get_line_break_clear(self) -> LineBreakClear:
        return self.__css_style_tracker.get_line_break_clear()

    def get_list_label_info(self, skipListLevelsCount: int, currentListLevelNumber: int) -> GeneratedContentListLabelInfo:
        return self.__css_style_tracker.get_list_label_info(skipListLevelsCount, currentListLevelNumber)

    def get_list_level_count(self) -> int:
        return self.__css_style_tracker.get_list_level_count()

    def handle_paragraph_start(self) -> None:
        self.__style_formatter.handle_paragraph_start()

    def handle_span_end(self) -> None:
        self.__style_formatter.handle_span_end()

    def handle_span_start(self) -> None:
        self.__style_formatter.handle_span_start()

    def is_block_level_element(self) -> bool:
        return self.__css_style_tracker.is_block_level_element()

    def is_block_rtl(self) -> bool:
        return self.__css_style_tracker.is_block_rtl()

    def is_displayed_as_block(self) -> bool:
        display_type = self.element_display_type
        if display_type in (CssDisplayType.Block, CssDisplayType.ListItem, CssDisplayType.Table, CssDisplayType.TableCaption):
            return True
        return False

    def is_preformatted(self) -> bool:
        return self.__css_style_tracker.is_preformatted()

    def is_preformatted_with_line(self) -> bool:
        return self.__css_style_tracker.is_preformatted_with_line()

    def is_preformatted_with_wrap(self) -> bool:
        return self.__css_style_tracker.is_preformatted_with_wrap()

    def parent_element_display_type(self) -> CssDisplayType:
        return self.__css_style_tracker.parent_element_display_type()

    def parent_element_is_block_level(self) -> bool:
        return self.__css_style_tracker.parent_element_is_block_level()

    def pop_element(self) -> None:
        self.__css_style_tracker.pop_element()

    def post_update_document_wide_formatting(self) -> None:
        self.__style_formatter.post_update_styles()

    def push_element(self, element: IHtmlElementProvider, updateCounters: bool) -> None:
        self.__css_style_tracker.push_element(element, updateCounters)

    def switch_to_part(self, part: HtmlElementPart, updateCounters: bool) -> bool:
        return self.__css_style_tracker.switch_to_part(part, updateCounters)

    def to_horizontal_rule(self, horizontalRuleShape: Shape) -> None:
        if self.__css_style_tracker.is_empty:
            return

        csshrulenoshadestyleconverter.to_horizontal_rule(self.__css_style_tracker.element_declarations, horizontalRuleShape)
        csshrulealignmentstyleconverter.to_horizontal_rule(self.__css_style_tracker.element_declarations, horizontalRuleShape)
        csshruleheightstyleconverter.to_horizontal_rule(self.__css_style_tracker.element_declarations, horizontalRuleShape)
        for declaration in self.__css_style_tracker.element_declarations:
            declaration.to_horizontal_rule(horizontalRuleShape)

    def to_section(self, section: Section) -> None:
        self.__section_formatter.format(section)

    def to_shape(self, shape: Shape) -> None:
        cssborderstyleconverter.to_shape(self.__css_style_tracker.element_declarations, shape)
        for declaration in self.__css_style_tracker.element_declarations:
            declaration.to_shape(shape)
        csspositionstyleconverter.to_shape(self.__css_style_tracker.element_declarations, shape, self.__css_style_tracker.box_model)

    def update_default_section_properties(self, section: Section) -> None:
        self.__section_formatter.update_default_section_properties(section)

    def update_document_wide_formatting(self) -> None:
        self.__style_formatter.update_predefined_styles()
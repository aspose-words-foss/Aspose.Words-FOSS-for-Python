from __future__ import annotations
import math

from aspose.foundation.base.language import Language
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.document.breaktype import BreakType
    from aspose.words_foss.rw.html.css.cssclassfactory import CssClassFactory
    from aspose.words_foss.rw.html.css.cssfontfaceprovider import CssFontFaceProvider
    from aspose.words_foss.rw.html.css.cssuseragentformatting import CssUserAgentFormatting
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter import DocumentFormatter
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.rw.html.reader.htmlcontrolassdtreader import HtmlControlAsSdtReader
    from aspose.words_foss.rw.html.reader.htmlcontrolasformfieldreader import HtmlControlAsFormFieldReader
    from aspose.words_foss.model.loading.htmlcontroltype import HtmlControlType
    from aspose.words_foss.rw.html.parser.htmldocument import HtmlDocument
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.reader.htmlfixedwidthspanreader import HtmlFixedWidthSpanReader
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    BreakType = _lazy_import(globals(), 'BreakType', 'aspose.words_foss.model.document.breaktype', 'BreakType')
    CssClassFactory = _lazy_import(globals(), 'CssClassFactory', 'aspose.words_foss.rw.html.css.cssclassfactory', 'CssClassFactory')
    CssFontFaceProvider = _lazy_import(globals(), 'CssFontFaceProvider', 'aspose.words_foss.rw.html.css.cssfontfaceprovider', 'CssFontFaceProvider')
    CssUserAgentFormatting = _lazy_import(globals(), 'CssUserAgentFormatting', 'aspose.words_foss.rw.html.css.cssuseragentformatting', 'CssUserAgentFormatting')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    DocumentFormatter = _lazy_import(globals(), 'DocumentFormatter', 'aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter', 'DocumentFormatter')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    HtmlControlAsSdtReader = _lazy_import(globals(), 'HtmlControlAsSdtReader', 'aspose.words_foss.rw.html.reader.htmlcontrolassdtreader', 'HtmlControlAsSdtReader')
    HtmlControlAsFormFieldReader = _lazy_import(globals(), 'HtmlControlAsFormFieldReader', 'aspose.words_foss.rw.html.reader.htmlcontrolasformfieldreader', 'HtmlControlAsFormFieldReader')
    HtmlControlType = _lazy_import(globals(), 'HtmlControlType', 'aspose.words_foss.model.loading.htmlcontroltype', 'HtmlControlType')
    HtmlFixedWidthSpanReader = _lazy_import(globals(), 'HtmlFixedWidthSpanReader', 'aspose.words_foss.rw.html.reader.htmlfixedwidthspanreader', 'HtmlFixedWidthSpanReader')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')


def _double_to_int(value: float) -> int:
    # C# (int) cast of a double: truncates toward zero, saturates, NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


class HtmlReader_partial_part_1:

    def get_background_image_bytes(self) -> list[int]:
        image_uri = self._HtmlReader__style_resolver.element_declarations.get_uri("background-image")
        if stringutil.has_chars(image_uri):
            return self._HtmlReader__resource_loader.load_image(self._HtmlReader__base_uri, image_uri, False)
        return None

    def handle_footnote_endnote_horizontal_rule(self, node: HtmlElementNode) -> bool:
        node_declarations = self._HtmlReader__style_resolver.element_declarations
        # This style is used for any footnote or endnote horizontal rule.
        if not (mathutil.are_equal(node_declarations.get_percentage("width"), 33)
                and mathutil.are_equal(node_declarations.get_length("height"), 0.75)
                and node_declarations.get_identifier("text-align") == "left"):
            return False

        footnote_type = -1
        number_style = -1
        start_number = -1

        # Try to read footnote/endnote roundtrip information saved in new -aw-* format.
        footnote_type_value = node_declarations.get_number(htmlconstants.FootnoteType)
        if not mathutil.is_min_value(footnote_type_value):
            footnote_type = _double_to_int(footnote_type_value)
            number_style_value = node_declarations.get_number(htmlconstants.FootnoteNumberStyle)
            if not mathutil.is_min_value(number_style_value):
                number_style = _double_to_int(number_style_value)
                start_number_value = node_declarations.get_number(htmlconstants.FootnoteStartNumber)
                if not mathutil.is_min_value(start_number_value):
                    start_number = _double_to_int(start_number_value)

        # Try to read footnote/endnote roundtrip information saved in old data-* format.
        if footnote_type == -1 and number_style == -1 and start_number == -1:
            footnote_type = node.attributes.get_attribute_value(htmlconstants.FootnoteTypeAttribute, -1)
            if footnote_type != -1:
                number_style = node.attributes.get_attribute_value(htmlconstants.FootnoteNumberStyleAttribute, -1)
                if number_style != -1:
                    start_number = node.attributes.get_attribute_value(htmlconstants.FootnoteStartNumberAttribute, -1)

        if footnote_type != -1 and number_style != -1 and start_number != -1:
            if footnote_type == int(FootnoteType.Footnote):
                self._HtmlReader__builder.document.footnote_options.number_style = NumberStyle(number_style)
                self._HtmlReader__builder.document.footnote_options.start_number = start_number
            elif footnote_type == int(FootnoteType.Endnote):
                self._HtmlReader__builder.document.endnote_options.number_style = NumberStyle(number_style)
                self._HtmlReader__builder.document.endnote_options.start_number = start_number
            # Unknown values are ignored.
        return True

    def insert_page_break_after(self) -> None:
        page_break_after = self._HtmlReader__style_resolver.element_declarations["page-break-after"]
        if page_break_after is None:
            return

        # "page-break-after: avoid" is already handled in CssPageBreakAfterPropertyDef.ToParagraphFormat.
        if page_break_after.value.equals(CssValue.auto()):
            self._HtmlReader__builder.insert_break_core(BreakType.SectionBreakContinuous, False)
        if page_break_after.value.equals(CssValue.always()):
            # Page break is postponed until there is an opening tag or text after the break.
            self._HtmlReader__postponed_page_break_after_always = True
        elif page_break_after.value.equals(CssValue.left()):
            self._HtmlReader__builder.insert_break_core(BreakType.SectionBreakEvenPage, False)
        elif page_break_after.value.equals(CssValue.right()):
            self._HtmlReader__builder.insert_break_core(BreakType.SectionBreakOddPage, False)

    def insert_postponed_page_break_after_if_needed(self) -> None:
        if self._HtmlReader__postponed_page_break_after_always:
            self._HtmlReader__builder.insert_break_core(BreakType.SectionBreakNewPage, False)
            self._HtmlReader__postponed_page_break_after_always = False

    def is_border_explicitly_hidden(self, borderStylePropertyName: str) -> bool:
        border_style_declaration = self._HtmlReader__style_resolver.element_declarations[borderStylePropertyName]
        return (border_style_declaration is not None) and (
            border_style_declaration.value.equals(CssValue.none())
            or border_style_declaration.value.equals(CssValue.hidden()))

    def is_element_ignored_on_roundtrip(self) -> bool:
        ignore = self._HtmlReader__style_resolver.element_declarations.get_identifier(
            htmlconstants.IgnoreOnRoundtrip)
        return ignore == htmlconstants.IgnoreOnRoundtripTrue

    def process_css_rules(self, htmlDocument: HtmlDocument) -> None:
        from aspose.words_foss.rw.html.reader.htmlparagrapharranger import HtmlParagraphArranger

        omitted_user_agent_formatting = CssUserAgentFormatting.None_

        # If font formatting of imported text should be based on target font formatting, default font CSS styles
        # should not be applied to the text. The same applies to paragraph formatting.
        if self._HtmlReader__use_document_builder_formatting:
            omitted_user_agent_formatting |= CssUserAgentFormatting.Font
            omitted_user_agent_formatting |= CssUserAgentFormatting.Paragraph

        # By default the color in quirks mode for body tag should be black.
        if self._HtmlReader__use_document_builder_formatting:
            default_quirks_body_color = None
        else:
            default_quirks_body_color = DrColor.Black

        class_factory = CssClassFactory(
            cssutil.html_document_mode_to_css_mode(htmlDocument.mode),
            omitted_user_agent_formatting,
            default_quirks_body_color,
            self._HtmlReader__settings.ApplyFormattingAsMsWord)

        css_reader = class_factory.create_css_reader(self._HtmlReader__base_uri, self._HtmlReader__resource_loader)
        css_reader.read_all_rules(htmlDocument.root)
        self._HtmlReader__css_rules = css_reader.style_rules

        # Paragraph style may affect character formatting, so builder paragraph style is used when needed.
        if self._HtmlReader__use_document_builder_formatting:
            default_paragraph_istd = self._HtmlReader__builder.paragraph_format.style.istd
        else:
            default_paragraph_istd = styleindex.Normal

        if self._HtmlReader__use_document_builder_formatting:
            default_font_istd = self._HtmlReader__builder.font.style.istd
        else:
            default_font_istd = styleindex.DefaultParagraphFont

        self._HtmlReader__css_resolver = class_factory.create_css_resolver(css_reader.style_rules)

        html_element = htmlDocument.root.find_single_element_by_name("html")
        if html_element is not None:
            html_element_inline_css_style = html_element.attributes.get_attribute_value("style", "")
        else:
            html_element_inline_css_style = ""

        if html_element is not None:
            body_element = html_element.find_single_element_by_name("body")
            if body_element is not None:
                body_element_inline_css_style = body_element.attributes.get_attribute_value("style", "")
            else:
                body_element_inline_css_style = ""

            self._HtmlReader__css_style_tracker = class_factory.create_style_tracker(
                css_reader.style_rules,
                css_reader.page_rules,
                html_element_inline_css_style,
                body_element_inline_css_style,
                self._HtmlReader__css_resolver,
                self._HtmlReader__settings.ApplyFormattingAsMsWord,
                self._HtmlReader__settings.UseHtmlBlocks)

            # CSS @font-face rules are imported into document's font info collection, which affects the whole document.
            if self._HtmlReader__apply_document_wide_formatting and self._HtmlReader__settings.SupportFontFaceRules:
                font_face_provider = CssFontFaceProvider(
                    css_reader.font_face_rules,
                    self._HtmlReader__base_uri,
                    self._HtmlReader__resource_loader,
                    self._HtmlReader__builder.document)
            else:
                font_face_provider = None

            if self._HtmlReader__settings.ApplyFormattingAsMsWord:
                self._HtmlReader__style_resolver = DocumentFormatter(
                    self._HtmlReader__builder.document,
                    self._HtmlReader__css_style_tracker,
                    True)
            else:
                self._HtmlReader__style_resolver = DocumentFormatter(
                    self._HtmlReader__builder.document,
                    default_paragraph_istd,
                    default_font_istd,
                    omitted_user_agent_formatting,
                    self._HtmlReader__css_style_tracker,
                    self._HtmlReader__settings.UseHtmlBlocks,
                    font_face_provider)

        if self._HtmlReader__settings.PreferredControlType == HtmlControlType.StructuredDocumentTag:
            self._HtmlReader__html_control_reader = HtmlControlAsSdtReader(
                self._HtmlReader__builder, self._HtmlReader__style_resolver)
        else:
            self._HtmlReader__html_control_reader = HtmlControlAsFormFieldReader(
                self._HtmlReader__builder, self._HtmlReader__style_resolver)

        self._HtmlReader__element_categorizer = class_factory.create_html_element_categorizer()

        # WORDSNET-6238 Changes to built-in document styles are not allowed when we insert an HTML fragment
        # into a document, which serves as a template.
        if self._HtmlReader__apply_document_wide_formatting:
            self._HtmlReader__style_resolver.update_document_wide_formatting()
            self._HtmlReader__style_resolver.update_default_section_properties(
                self._HtmlReader__builder.current_section)

        # The paragraph arranger is allowed to reuse the current list item only if we're inserting a HTML fragment.
        can_reuse_list_item = not self._HtmlReader__apply_document_wide_formatting

        self._HtmlReader__paragraph_arranger = HtmlParagraphArranger(
            self,
            self._HtmlReader__bidi_text_arranger,
            self._HtmlReader__builder,
            self._HtmlReader__style_resolver,
            self._HtmlReader__common_border_resolver,
            self._HtmlReader__base_para_pr,
            self._HtmlReader__list_reader_manager,
            self._HtmlReader__html_block_reader,
            can_reuse_list_item)

        self._HtmlReader__fixed_width_span_reader = HtmlFixedWidthSpanReader(
            self._HtmlReader__load_format,
            self._HtmlReader__style_resolver,
            self._HtmlReader__bidi_text_arranger,
            self._HtmlReader__builder.document.font_provider)

    @staticmethod
    def update_sdt_run_pr_bidi_locale(sdtRunPr: RunPr, referenceRunPr: RunPr) -> None:
        if not referenceRunPr.bidi.to_bool():
            return

        # Always set bidi if the reference run is bidi.
        sdtRunPr.bidi = AttrBoolEx.True_

        if referenceRunPr.locale_id_bi == int(Language.HebrewIsrael):
            sdtRunPr.locale_id_bi = referenceRunPr.locale_id_bi

    def warn(self, warningType: WarningType, description: str) -> None:
        if self._HtmlReader__builder.document.warning_callback is not None:
            self._HtmlReader__builder.document.warning_callback.warning(
                WarningInfo(warningType, WarningSource.Html, description))
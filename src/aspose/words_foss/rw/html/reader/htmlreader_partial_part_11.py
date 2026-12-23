from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.text.run import Run
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.common import fileformatcore
    from aspose.words_foss.model.document.breaktype import BreakType
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.html.reader.handlenodeaction import HandleNodeAction
    from aspose.words_foss.rw.html.reader.htmlbiditextarranger import HtmlBidiTextArranger
    from aspose.words_foss.rw.html.reader.htmlfontfallbackutil import HtmlFontFallbackUtil
    from aspose.words_foss.rw.html.reader.htmloptionelementinfo import HtmlOptionElementInfo
    from aspose.words_foss.rw.htmlcommon.htmlutil import remove_whitespaces
    from aspose.words_foss.rw.htmlcommon.htmlutil import validate_uri
    from aspose.words_foss.model.text.linebreakclear import LineBreakClear
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    fileformatcore = _lazy_import(globals(), 'fileformatcore', 'aspose.foundation.common', 'fileformatcore')
    BreakType = _lazy_import(globals(), 'BreakType', 'aspose.words_foss.model.document.breaktype', 'BreakType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    HandleNodeAction = _lazy_import(globals(), 'HandleNodeAction', 'aspose.words_foss.rw.html.reader.handlenodeaction', 'HandleNodeAction')
    HtmlBidiTextArranger = _lazy_import(globals(), 'HtmlBidiTextArranger', 'aspose.words_foss.rw.html.reader.htmlbiditextarranger', 'HtmlBidiTextArranger')
    HtmlFontFallbackUtil = _lazy_import(globals(), 'HtmlFontFallbackUtil', 'aspose.words_foss.rw.html.reader.htmlfontfallbackutil', 'HtmlFontFallbackUtil')
    HtmlOptionElementInfo = _lazy_import(globals(), 'HtmlOptionElementInfo', 'aspose.words_foss.rw.html.reader.htmloptionelementinfo', 'HtmlOptionElementInfo')
    remove_whitespaces = _lazy_import(globals(), 'remove_whitespaces', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'remove_whitespaces')
    validate_uri = _lazy_import(globals(), 'validate_uri', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'validate_uri')
    LineBreakClear = _lazy_import(globals(), 'LineBreakClear', 'aspose.words_foss.model.text.linebreakclear', 'LineBreakClear')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode


class HtmlReader_partial_part_11:
    def apply_line_break_clear(self, lineBreakRun: Run) -> None:
        line_break_clear = self._HtmlReader__style_resolver.get_line_break_clear()
        if line_break_clear != LineBreakClear.None_:
            lineBreakRun.run_pr.line_break_clear = line_break_clear

    def handle_break(self, node: HtmlElementNode) -> None:

        # It is a fast fix for processing of single and double <br> elements at the end of blocks.
        # In MS Word, the first break is ignored and the second break increases paragraph spacing.
        if self._HtmlReader__settings.ApplyFormattingAsMsWord and self.handle_breaks_at_block_end(node):
            return

        declarations = self._HtmlReader__style_resolver.element_declarations
        page_break_before = declarations.get_identifier("page-break-before").lower()
        mso_break_type = declarations.get_identifier("mso-break-type").lower()
        mso_column_break_before = declarations.get_identifier("mso-column-break-before").lower()

        if mso_break_type == "section-break":
            # It's a section break. Currently only new page and continuous are supported.
            if page_break_before == "always":
                break_type = BreakType.SectionBreakNewPage
            elif page_break_before == "left":
                break_type = BreakType.SectionBreakEvenPage
            elif page_break_before == "right":
                break_type = BreakType.SectionBreakOddPage
            else:
                # It's either auto or avoid, let's see mso-column-break-before.
                if mso_column_break_before == "always":
                    break_type = BreakType.SectionBreakNewColumn
                else:
                    break_type = BreakType.SectionBreakContinuous
        else:
            # It's either page break or line break or column break.
            if page_break_before == "always":
                break_type = BreakType.PageBreak
            else:
                if mso_column_break_before == "always":
                    break_type = BreakType.ColumnBreak
                else:
                    break_type = BreakType.LineBreak

        if break_type == BreakType.LineBreak:
            # WORDSNET-2562 In HTML, <br> elements not always insert a line break. For example, the last <br>
            # in a block is ignored by browsers.
            if self.is_line_break_appropriate(node):
                # Line break is an inline entity, it belongs to a paragraph. So we need to start it.
                self._HtmlReader__paragraph_arranger.start_para_if_needed()

                # WORDSNET-15597 Enable CompatibilityOptions.DoNotExpandShiftReturn option
                # allows the justified text that contains 'br' after import in MSW to look like in the browser.
                # If html is inserted with help DocumentBuilder.InsertHtml() we shouldn't change this option.
                if (self._HtmlReader__apply_document_wide_formatting
                        and self._HtmlReader__builder.paragraph_format.alignment == ParagraphAlignment.Justify):
                    self._HtmlReader__builder.document.compatibility_options.do_not_expand_shift_return = True

                # The new break is inserted into a separate run and we need to apply its formatting appropriately.
                self.apply_font_formatting(True)

                # We're manually creating the line break run, because it will get additional formatting that should not
                # propagate onto next runs or onto the paragraph break character.
                line_break_run = Run(
                    self._HtmlReader__builder.document,
                    controlchar.LineBreak,
                    self._HtmlReader__builder.get_run_pr_copy())

                # WORDSNET-10824 Provide break's clear behavior.
                self.apply_line_break_clear(line_break_run)

                self._HtmlReader__builder.insert_node(line_break_run)
            elif self.is_only_block_neighbours(node):
                # Line break is an inline entity, it belongs to a paragraph. So we need to start it.
                self._HtmlReader__paragraph_arranger.start_para_if_needed()
                self._HtmlReader__html_block_reader.mark_paragraph_as_empty_in_html(
                    self._HtmlReader__builder.current_paragraph)
                if self._HtmlReader__style_resolver.get_line_break_clear() != LineBreakClear.None_:
                    # The new break is inserted into a separate run and we need to apply its formatting appropriately.
                    self.apply_font_formatting(True)

                    # We're manually creating the line break run, because it will get additional formatting that
                    # should not propagate onto next runs or onto the paragraph break character.
                    line_break_run = Run(
                        self._HtmlReader__builder.document,
                        controlchar.LineBreak,
                        self._HtmlReader__builder.get_run_pr_copy())

                    # WORDSNET-10824 Provide break's clear behavior.
                    self.apply_line_break_clear(line_break_run)

                    # WORDSNET-10825 We must provide break's clear behavior but do not add additional vertical space.
                    # Here is a simple workaround. We add break with minimum allowed font size.
                    # Visually this is almost unnoticeable.
                    # FOSS: WordUtil.MinFontSize (= 0.5pt, MS Word minimum allowed font size) was removed.
                    min_font_size_half_points = convertutilcore.point_to_half_point(0.5)
                    line_break_run.run_pr.size = min_font_size_half_points
                    line_break_run.run_pr.size_bi = min_font_size_half_points

                    self._HtmlReader__builder.insert_node(line_break_run)
                else:
                    self._HtmlReader__paragraph_arranger.insert_paragraph_immediately()
            elif (self.is_null_or_insignificant_whitespace(node.next_sibling)
                  and self.is_null_or_insignificant_whitespace(node.previous_sibling)):
                # If a block-level element (paragraph) contains nothing but one <br>, browsers handle the <br> element
                # not as a line break but rather as a placeholder that prevents the block from collapsing. For example,
                # "<p><br></p>" creates a uncollapsed empty paragraph in browsers.
                self._HtmlReader__paragraph_arranger.mark_current_paragraph_as_empty_in_html()
                self._HtmlReader__html_block_reader.mark_paragraph_as_empty_in_html(
                    self._HtmlReader__builder.current_paragraph)
        elif break_type == BreakType.PageBreak or break_type == BreakType.ColumnBreak:
            # WORDSNET-9492 If a break is outside any paragraph, it will be inserted to
            # the paragraph which follows it.
            self._HtmlReader__paragraph_arranger.start_para_if_needed()

            # The new break is inserted into a separate run and we need to apply its formatting appropriately.
            self.apply_font_formatting(True)

            self._HtmlReader__builder.insert_break_core(break_type, False)
        elif break_type == BreakType.SectionBreakNewPage:
            # WORDSNET-17504 Keeps settings for the previous paragraph and the paragraph itself to restore it
            # after break inserting.
            para_pr = self._HtmlReader__builder.get_para_pr_copy()
            paragraph = self._HtmlReader__builder.current_paragraph

            # If a break is outside any paragraph, it will be inserted to
            # the paragraph which follows it.
            self._HtmlReader__paragraph_arranger.start_para_if_needed()
            self._HtmlReader__builder.insert_break_core(break_type, False)

            paragraph.para_pr = para_pr
        else:
            # Any node can follow the break. There is no need to start another paragraph. Just reset.
            self._HtmlReader__paragraph_arranger.is_para_start_needed = False
            self._HtmlReader__builder.insert_break_core(break_type, False)

        self._HtmlReader__html_block_reader.update_current_paragraph(False)

    def handle_embed(self, node: HtmlElementNode) -> None:
        resource_uri = validate_uri(node.attributes.get_attribute_value("src", ""))
        if self.is_image_in_supported_format(resource_uri):
            self.process_image(resource_uri, node)

    def handle_iframe(self, node: HtmlElementNode) -> None:
        resource_uri = validate_uri(node.attributes.get_attribute_value("src", ""))
        if self.is_image_in_supported_format(resource_uri):
            self.process_image(resource_uri, node)

    def handle_image(self, node: HtmlElementNode) -> None:
        image_uri = validate_uri(node.attributes.get_attribute_value("src", ""))

        # In the mobi format we don't have src but we have recindex instead.
        if image_uri is None or image_uri == "":
            image_uri = node.attributes.get_attribute_value("recindex", "")

        self.process_image(image_uri, node)

    def handle_input(self, node: HtmlElementNode) -> None:
        self._HtmlReader__paragraph_arranger.start_para_if_needed()
        type_ = node.attributes.get_attribute_value("type", "text").lower()
        if type_ == "image":
            self.handle_image(node)
        else:
            self._HtmlReader__html_control_reader.handle_input(node, type_)

    def handle_meta(self, node: HtmlElementNode) -> None:
        name = node.attributes.get_attribute_value("name", "")
        content = node.attributes.get_attribute_value("content", "")

        if stringutil.equals_ignore_case(name, "description"):
            self._HtmlReader__builder.document.built_in_document_properties["Subject"].from_string(content)
        elif stringutil.equals_ignore_case(name, "keywords"):
            self._HtmlReader__builder.document.built_in_document_properties["Keywords"].from_string(content)

    def handle_object(self, node: HtmlElementNode) -> HandleNodeAction:
        resource_uri = validate_uri(node.attributes.get_attribute_value("data", ""))
        if self.is_image_in_supported_format(resource_uri):
            # WORDSNET-16978 Fallback content of an image <object> element is now processed only if the image
            # is unavailable and cannot be loaded.
            image_bytes = self._HtmlReader__resource_loader.load_image(
                self._HtmlReader__base_uri, resource_uri, False)
            if image_bytes is not None:
                self.process_image(image_bytes, resource_uri, node)
                return HandleNodeAction.HandledSkipChildren

        # The data can't be imported. Import the fallback content instead.
        return HandleNodeAction.HandledTraverseChildren

    def handle_option(self, node: HtmlElementNode, isStart: bool) -> None:

        if not isStart:
            return

        # We can't add item with "disable" option in Form Field "FORMDROPDOWN" and SDT,
        # because item has not same option.
        # In HTML this item is displayed but it could not be selected
        if node.attributes["disabled"] is not None:
            return

        # IE, Opera display text of "label" in dropdown item if attribute exists
        # Firefox, Chrome always display inner text.
        # http://www.w3.org/TR/1999/REC-html401-19991224/interact/forms.html#adef-label-OPTION
        label = node.attributes.get_attribute_value("label", "")
        if stringutil.has_chars(label):
            inner_text = label
        else:
            inner_text = remove_whitespaces(node.get_inner_text(), True)

        is_selected = node.attributes["selected"] is not None
        value = node.attributes.get_attribute_value("value", "")

        # This collection will be used for import of 'select' element.
        self._HtmlReader__option_elements.append(HtmlOptionElementInfo(inner_text, value, is_selected))

    def handle_select(self, node: HtmlElementNode, isStart: bool) -> None:

        if isStart:
            self._HtmlReader__paragraph_arranger.start_para_if_needed()
        else:
            self._HtmlReader__html_control_reader.handle_select(node, self._HtmlReader__option_elements)
            self._HtmlReader__option_elements.clear()

    def init(self, builder: DocumentBuilder, applyDocumentWideFormatting: bool, useDocumentBuilderFormatting: bool, textIsVisuallyOrdered: bool) -> None:
        from aspose.words_foss.rw.html.reader.htmlvmlshapereader import HtmlVmlShapeReader

        # HTML reader instances can be used only once to read a single HTML document. The following check prevents invalid
        # usage of the class.
        if self._HtmlReader__builder is not None:
            raise InvalidOperationException("Attempt to re-use a HTML reader instance.")

        self._HtmlReader__builder = builder
        self._HtmlReader__base_uri = builder.document.base_uri
        if self._HtmlReader__base_uri is None:
            self._HtmlReader__base_uri = ""

        self._HtmlReader__apply_document_wide_formatting = applyDocumentWideFormatting
        self._HtmlReader__use_document_builder_formatting = useDocumentBuilderFormatting

        if useDocumentBuilderFormatting:
            self._HtmlReader__base_run_pr = builder.get_run_pr_copy()
        else:
            self._HtmlReader__base_run_pr = RunPr()

        if useDocumentBuilderFormatting:
            self._HtmlReader__base_para_pr = builder.get_para_pr_copy()
        else:
            self._HtmlReader__base_para_pr = ParaPr()

        if useDocumentBuilderFormatting:
            self._HtmlReader__base_paragraph_left_indent = builder.paragraph_format.left_indent
        else:
            self._HtmlReader__base_paragraph_left_indent = 0.0

        self._HtmlReader__text_is_in_visual_order = textIsVisuallyOrdered
        self._HtmlReader__bidi_text_arranger = HtmlBidiTextArranger(
            self._HtmlReader__builder, textIsVisuallyOrdered, False)

        self._HtmlReader__vml_shape_reader = HtmlVmlShapeReader(builder, self._HtmlReader__resource_loader)
        self._HtmlReader__html_font_fallback_util = HtmlFontFallbackUtil(builder.document.font_provider)

    def is_image_in_supported_format(self, resourceUri: str) -> bool:
        file_format = fileformatcore.from_ext(uriutil.get_extension(self._HtmlReader__base_uri, resourceUri))
        if file_format == FileFormat.Unknown:
            return False

        content_type = fileformatcore.to_content_type(file_format)
        return content_type.startswith("image/")
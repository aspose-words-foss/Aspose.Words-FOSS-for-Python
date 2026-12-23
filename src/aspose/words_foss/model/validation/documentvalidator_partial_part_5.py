from __future__ import annotations
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.validation.complexscriptrunupdater import ComplexScriptRunUpdater
    from aspose.words_foss.model.validation.documentvalidatoractions import DocumentValidatorActions
    from aspose.words_foss.model.text.dropcapposition import DropCapPosition
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.sections.sectpr import SectPr
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    ComplexScriptRunUpdater = _lazy_import(globals(), 'ComplexScriptRunUpdater', 'aspose.words_foss.model.validation.complexscriptrunupdater', 'ComplexScriptRunUpdater')
    DocumentValidatorActions = _lazy_import(globals(), 'DocumentValidatorActions', 'aspose.words_foss.model.validation.documentvalidatoractions', 'DocumentValidatorActions')
    DropCapPosition = _lazy_import(globals(), 'DropCapPosition', 'aspose.words_foss.model.text.dropcapposition', 'DropCapPosition')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    SectPr = _lazy_import(globals(), 'SectPr', 'aspose.words_foss.model.sections.sectpr', 'SectPr')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DocumentValidator_partial_part_5:

    @staticmethod
    def is_broken_surrogate_pair(run: Run) -> bool:
        text = run.text
        # Check if run ends with high surrogate.
        if len(text) == 0 or not (0xD800 <= ord(text[len(text) - 1]) <= 0xDBFF):
            return False

        next_run = run.next_sibling
        if not isinstance(next_run, Run):
            return False

        # Check if next run start with low surrogate.
        next_text = next_run.text
        return len(next_text) > 0 and (0xDC00 <= ord(next_text[0]) <= 0xDFFF)

    @staticmethod
    def remove_line_numbering_defaults(section: Section) -> None:
        from aspose.words_foss.model.validation.documentvalidator import DocumentValidator

        for key in DocumentValidator._DocumentValidator__line_numbering_attrs:
            if section.sect_pr.fetch_attr(key) == SectPr.fetch_default_attr(key):
                section.sect_pr.remove(key)

    @staticmethod
    def validate_drop_cap_position(paragraph: Paragraph) -> None:
        para_pr = paragraph.para_pr
        if para_pr.contains_key(paraattr.DropCapPosition) and \
                para_pr.drop_cap_position == DropCapPosition.None_:
            next_para = paragraph.next_sibling_of_type(NodeType.Paragraph)

            if next_para is not None:
                while paragraph.has_child_nodes:
                    next_node = paragraph.first_child
                    # We have to restore run formatting, that is why copy RunPr from
                    # the first run of the next paragraph.
                    if next_node is not None and next_node.node_type == NodeType.Run:
                        first_run = next_para.first_run
                        next_node.run_pr = (first_run.run_pr if first_run is not None
                                            else next_para.paragraph_break_run_pr)

                    next_para.prepend_child(next_node)
                paragraph.remove()

    @staticmethod
    def validate_frame_pr(paragraph: Paragraph) -> None:
        para_pr = paragraph.para_pr

        # andrnosk: WORDSNET-7626 This code violates what is written in specification ECMA 376 (2.3.1.11),
        # but it seems MS Word behaves in this way.
        #
        # AM. We do it because FrameLeft + FrameHorizontalAlignment
        # should be merged into one complex attribute to avoid inheritance problems.
        # The same for FrameTop + FrameVerticalAlignment.
        if para_pr.frame_left > 0:
            para_pr.frame_horizontal_alignment = HorizontalAlignment.None_

        if para_pr.frame_top > 0:
            para_pr.frame_vertical_alignment = VerticalAlignment.None_

    def visit_paragraph_start(self, paragraph: Paragraph) -> VisitorAction:
        from aspose.words_foss.model.validation.documentvalidator import DocumentValidator

        save_info = self._DocumentValidator__save_info

        # Check whether paragraph list is a legacy list and update document list labels once if needed.
        if not self._DocumentValidator__list_labels_updated and self.is_save_action(
                DocumentValidatorActions.ConvertLegacyListFormatting):
            if paragraph.is_list_item:
                level = paragraph.list_level
                # If LegacySpace is specified we need to know the length of the label text to calculate
                # correct leftOfText distance.
                # To calculate the length of the label of text we need to get its formatting
                # that is why we need to call UpdateListLabels method.
                if level.legacy and level.legacy_space != 0:
                    save_info.Document.update_list_labels()
                    self._DocumentValidator__list_labels_updated = True

        # WORDSNET-17459 The paragraph graphic extensions for ODT are located in extra namespace 'xmlns:loext'.
        # We should add this, if there are any paragraphs with such feature.
        save_info.has_paragraph_graphics_extension |= \
            paragraph.paragraph_break_run_pr.contains(fontattr.EffectFill)

        self.process_para_id(paragraph)

        DocumentValidator.remove_nil_shading(paragraph.para_pr, paraattr.Shading)

        if paragraph.is_list_item_original or paragraph.is_list_item_final:
            self._DocumentValidator__list_validator.visit_paragraph_start(paragraph)

        self._DocumentValidator__unit_converter.visit_paragraph_start(paragraph)

        # WORDSNET-7015 Word removes floating attributes for paragraphs inside text boxes.
        # WORDSNET-12216 It does so even if the paragraph is inside a table.
        # Frames simply cannot be inside text boxes.
        is_nested_inside_shape = paragraph.get_ancestor(NodeType.Shape) is not None
        if is_nested_inside_shape:
            paragraph.para_pr.remove_floating_attrs()

        # Don't write HtmlBlockCollection if there are no paragraphs which are referenced to it.
        # AM. The primary reason is to reduce Gold files affected.
        if not save_info.HasHtmlBlockReferences:
            if paragraph.para_pr.contains(paraattr.HtmlBlockId):
                save_info.HasHtmlBlockReferences = True

        self.validate_frame_pr(paragraph)

        for key in ParaPr.BorderAttrs:
            DocumentValidator.validate_border(paragraph.para_pr[key])

        # WORDSNET-20040 Don't merge paragraphs in header/footer.
        if not self._DocumentValidator__story_type_stack.is_in_header_or_footer:
            self.validate_drop_cap_position(paragraph)

        DocumentValidator.validate_tab_stop(paragraph)

        if paragraph.para_pr.collapsed and save_info.is_pre_iso_transitional_word_format():
            self.warn_of_unsupported_by_format(
                WarningType.MinorFormattingLoss,
                warningstrings.NotSupportedCollapsed)

        self._DocumentValidator__rsid_table.add(paragraph.para_pr[paraattr.RsidP])
        self._DocumentValidator__rsid_table.add(paragraph.paragraph_break_run_pr[fontattr.RsidR])
        self._DocumentValidator__rsid_table.add(paragraph.paragraph_break_run_pr[fontattr.RsidRPr])

        progress_processor = self._DocumentValidator__progress_processor
        if progress_processor is not None:
            progress_processor.step()

        return VisitorAction.Continue

    def visit_run(self, run: Run) -> VisitorAction:
        self.nil_border_hack(run)

        # WORDSNET-27050 Handle broken surrogate pair.
        if self.is_broken_surrogate_pair(run):
            next_run = run.next_sibling
            run.text = run.text + next_run.text[0]
            next_run.text = next_run.text[1:]

        if run.run_pr.contains(fontattr.Ruby):
            self._DocumentValidator__ruby_converter.convert(run)
        else:
            # Runs with empty text cause rendering to throw exception. This is a quick fix. I think good enough.
            if run.text == "":
                run.remove()

        if self._DocumentValidator__save_info.SaveOptions.update_ambiguous_text_font:
            ComplexScriptRunUpdater.do_process(run)

        self._DocumentValidator__footnote_validator.visit_run(
            run, self._DocumentValidator__story_type_stack)

        self._DocumentValidator__rsid_table.add(run.run_pr.rsid_r)
        self._DocumentValidator__rsid_table.add(run.run_pr.rsid_r_pr)

        return VisitorAction.Continue

    def visit_section_start(self, section: Section) -> VisitorAction:
        from aspose.words_foss.model.validation.documentvalidator import DocumentValidator

        # A section needs a body with one paragraph to be valid.
        section.ensure_minimum()

        # RK I am not so sure that we need to enforce compliance from 29500 to other file formats.
        # Maybe we just need to make sure all other formats can correctly handle the new values.
        self._DocumentValidator__iso_29500_compliance_enforcer.enforce_section_compliance(section)

        if section.sect_pr.footnote_columns > 0 and \
                self._DocumentValidator__save_info.is_pre_iso_transitional_word_format():
            self.warn_of_unsupported_by_format(
                WarningType.MinorFormattingLoss,
                warningstrings.NotSupportedFootnoteColumns)

        self.remove_line_numbering_defaults(section)

        for key in SectPr.BorderAttrs:
            DocumentValidator.validate_border(section.sect_pr[key])

        return VisitorAction.Continue
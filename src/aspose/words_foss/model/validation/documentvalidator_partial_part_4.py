from __future__ import annotations
from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.footnotes.footnote import Footnote
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.row import Row
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.model.text.commentrangestart import CommentRangeStart
    from aspose.words_foss.model.properties.documentsecurity import DocumentSecurity
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.document.protectiontype import ProtectionType
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    DocumentSecurity = _lazy_import(globals(), 'DocumentSecurity', 'aspose.words_foss.model.properties.documentsecurity', 'DocumentSecurity')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    ProtectionType = _lazy_import(globals(), 'ProtectionType', 'aspose.words_foss.model.document.protectiontype', 'ProtectionType')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class DocumentValidator_partial_part_4:
    def process_durable_id(self, comment: Comment) -> None:
        if comment.durable_id == 0:
            return

        used_comment_durable_ids = self._DocumentValidator__save_info.UsedCommentDurableIds
        if used_comment_durable_ids.contains(comment.durable_id):
            comment.durable_id = 0  # Reset duplicates.
        else:
            used_comment_durable_ids.add(comment.durable_id)

    def process_para_id(self, para: Paragraph) -> None:
        if para.para_id == 0:
            return

        # Get list for current story type.
        used_para_id = self._DocumentValidator__save_info.UsedParaIdArray[
            int(self._DocumentValidator__story_type_stack.current)
        ]

        if used_para_id.contains(para.para_id):
            # Reset duplicates.
            para.para_id = 0
        else:
            used_para_id.add(para.para_id)

    def process_row_para_id(self, row: Row) -> None:
        if row.para_id == 0:
            return

        used_row_para_ids = self._DocumentValidator__save_info.UsedRowParaIds
        if used_row_para_ids.contains(row.para_id):
            # Generate new value.
            start = ((row.para_id + 1 + 2147483648) & 4294967295) - 2147483648
            for i in range(start, 2147483647):
                if not used_row_para_ids.contains(i):
                    row.para_id = i
                    break

        used_row_para_ids.add(row.para_id)

    def update_document_security_property(self) -> None:
        save_info = self._DocumentValidator__save_info
        security = DocumentSecurity.None_

        if save_info.Document.doc_pr.WriteProtection.read_only_recommended:
            security |= DocumentSecurity.ReadOnlyRecommended

        if save_info.Document.doc_pr.WriteProtection.is_write_protected:
            security |= DocumentSecurity.ReadOnlyEnforced

        # This seems to be what MS Word is doing.
        protection_type = save_info.Document.protection_type
        if protection_type in (ProtectionType.AllowOnlyComments, ProtectionType.ReadOnly):
            security |= DocumentSecurity.ReadOnlyExceptAnnotations
        elif protection_type in (
            ProtectionType.AllowOnlyFormFields,
            ProtectionType.AllowOnlyRevisions,
            ProtectionType.NoProtection,
        ):
            pass  # Do nothing.
        else:
            raise InvalidOperationException("Unknown protection type.")

        save_info.Document.built_in_document_properties.security = security

    @staticmethod
    def validate_border(border: Border) -> None:
        if border is not None:
            # WORDSNET-11509 System.ArgumentOutOfRangeException is thrown while saving Docx to Pdf.
            # DistanceFromText has 5 bits, we get only 5 bits
            # WORDSNET-25489 Update directly in RawDistanceFromText instead of DistanceFromText
            # to not affect Border.IsInherited flag.
            distance = border.distance_from_text
            if distance != distance:
                distance_int = 0
            else:
                distance_int = int(max(-2147483648, min(2147483647, distance)))
            border.raw_distance_from_text = distance_int & Border.MaxDistanceFromText
            if border.line_width > Border.MaxLineWidth:
                border.set_line_width_safe(Border.MaxLineWidth)

    @staticmethod
    def validate_tab_stop(paragraph: Paragraph) -> None:
        from aspose.words_foss.model.validation.documentvalidator import DocumentValidator

        if paragraph.parent_section is None:
            return

        tab_stops = paragraph.para_pr.tab_stops

        # WORDSNET-11458 Document.Save generates huge size html for Odt
        # Prepare position of TabStop. Position value is 16bit.
        if tab_stops is not None:
            for i in range(tab_stops.count):
                tab_stop = tab_stops[i]
                value = tab_stop.position_twips & DocumentValidator._DocumentValidator__max_tab_stop_position
                tab_stop.position_twips = ((value + 32768) & 65535) - 32768

    def visit_body_end(self, body: Body) -> VisitorAction:
        self._DocumentValidator__story_type_stack.pop(body.story_type)
        return VisitorAction.Continue

    def visit_body_start(self, body: Body) -> VisitorAction:
        self._DocumentValidator__story_type_stack.push(body.story_type)
        self._DocumentValidator__unit_converter.visit_body_start(body)
        return VisitorAction.Continue

    def visit_cell_start(self, cell: Cell) -> VisitorAction:
        from aspose.words_foss.model.validation.documentvalidator import DocumentValidator

        DocumentValidator.remove_nil_shading(cell.cell_pr, cellattr.Shading)

        return self._DocumentValidator__table_validator.visit_cell_start(cell)

    def visit_comment_end(self, comment: Comment) -> VisitorAction:
        self._DocumentValidator__story_type_stack.pop(comment.story_type)
        return VisitorAction.Continue

    def visit_comment_range_end(self, commentRangeEnd: CommentRangeEnd) -> VisitorAction:
        if self.remove_if_not_in_main_story(commentRangeEnd):
            return VisitorAction.SkipThisNode

        return self._DocumentValidator__annotation_validator.visit_comment_range_end(commentRangeEnd)

    def visit_comment_range_start(self, commentRangeStart: CommentRangeStart) -> VisitorAction:
        if self.remove_if_not_in_main_story(commentRangeStart):
            return VisitorAction.SkipThisNode

        return self._DocumentValidator__annotation_validator.visit_comment_range_start(commentRangeStart)

    def visit_comment_start(self, comment: Comment) -> VisitorAction:
        if self.remove_if_not_in_main_story(comment):
            return VisitorAction.SkipThisNode

        self._DocumentValidator__annotation_validator.visit_comment(comment)
        self._DocumentValidator__story_type_stack.push(comment.story_type)

        save_info = self._DocumentValidator__save_info

        if comment.done or (comment.parent_id != Comment.NoParent):
            OoxmlComplianceInfo.mark_as_has_docx_extensions(save_info.Document)

        if comment.durable_id != 0:
            OoxmlComplianceInfo.mark_as_has_docx_extensions_of(
                save_info.Document, MsWordVersionCore.Word2016
            )

        if (
            comment.is_date_time_utc_defined
            or comment.has_reactions
            or comment.is_intelligent_placeholder
            or (save_info.Document.compatibility_options.msw_version >= MsWordVersionCore.Word2019)
        ):
            OoxmlComplianceInfo.mark_as_has_docx_extensions_of(
                save_info.Document, MsWordVersionCore.Word2019
            )

        self.process_durable_id(comment)

        return VisitorAction.Continue

    def visit_footnote_end(self, footnote: Footnote) -> VisitorAction:
        self._DocumentValidator__story_type_stack.pop(footnote.story_type)

        self._DocumentValidator__footnote_validator.visit_footnote(footnote)

        return VisitorAction.Continue

    def visit_footnote_start(self, footnote: Footnote) -> VisitorAction:
        # Similar to comments, footnote is an inline node and we have to check what story the footnote is in.
        if self._DocumentValidator__story_type_stack.current != StoryType.MainText:
            raise InvalidOperationException("Footnotes are only allowed inside the main text of the document.")

        save_info = self._DocumentValidator__save_info

        # Whether the document has footnotes/endnotes is needed later for WordML export.
        if footnote.footnote_type == FootnoteType.Footnote:
            save_info.HasFootnotes = True
        else:
            save_info.HasEndnotes = True

        footnote.ensure_minimum()
        self._DocumentValidator__story_type_stack.push(footnote.story_type)

        return VisitorAction.Continue

    def visit_header_footer_end(self, headerFooter: HeaderFooter) -> VisitorAction:
        self._DocumentValidator__story_type_stack.pop(headerFooter.story_type)
        return VisitorAction.Continue

    def visit_header_footer_start(self, headerFooter: HeaderFooter) -> VisitorAction:
        self._DocumentValidator__story_type_stack.push(headerFooter.story_type)
        self._DocumentValidator__unit_converter.visit_header_footer_start(headerFooter)
        return VisitorAction.Continue

    def visit_row_end(self, row: Row) -> VisitorAction:
        return self._DocumentValidator__table_validator.visit_row_end(row)

    def visit_row_start(self, row: Row) -> VisitorAction:
        row.ensure_table_style_is_valid()

        self.process_row_para_id(row)

        return self._DocumentValidator__table_validator.visit_row_start(row)
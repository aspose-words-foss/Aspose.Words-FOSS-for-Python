from __future__ import annotations
from typing import overload

from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.sections.sectionstart import SectionStart
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.document import wordutil
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.sections.pagesetup import PageSetup
    from aspose.words_foss.model.document.paragraphbreakcharreplacement import ParagraphBreakCharReplacement
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    ParagraphBreakCharReplacement = _lazy_import(globals(), 'ParagraphBreakCharReplacement', 'aspose.words_foss.model.document.paragraphbreakcharreplacement', 'ParagraphBreakCharReplacement')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')


class DocumentBuilder_partial_part_9:
    @property
    def current_section(self) -> Section:
        return self.current_story.parent_node

    def insert_paragraph(self) -> Paragraph:
        # WORDSNET-24033 Disallow inserting if the cursor is inside an inline-level SDT.
        cursor = self.cursor
        if (cursor is not None
                and cursor.node_level == NodeLevel.Inline
                and (self.is_at_end_of_structured_document_tag
                     or isinstance(cursor.parent_node, StructuredDocumentTag))):
            raise InvalidOperationException("Cannot insert a node of this type at this location.")

        self.ensure_current_run_is_split_by_char_offset()

        # Revision tracking is suspended while the new nodes are built; the
        # paragraph break is marked as inserted afterwards.
        last_current = self.current_paragraph

        with SuspendTrackRevisionsDocument(self.document):
            new_para = Paragraph(self._DocumentBuilder__doc, self.get_para_pr_copy(), self.get_run_pr_copy())

            if last_current is None and self.is_at_end_of_structured_document_tag:
                # Expand SDT formatting to newly created paragraph.
                current_sdt = self.current_structured_document_tag
                if current_sdt is not None and current_sdt.level == MarkupLevel.Block:
                    last_sdt_para = current_sdt.last_child
                    if not isinstance(last_sdt_para, Paragraph):
                        last_sdt_para = None
                    if last_sdt_para is not None:
                        last_sdt_para.para_pr.expand_to(new_para.para_pr)

                self.current_structured_document_tag.append_child(new_para)
            else:
                if self.at_last_paragraph_of_last_sdt:
                    self.current_structured_document_tag.insert_next(new_para)
                else:
                    self.current_paragraph.insert_next(new_para)

            if self.is_at_end_of_paragraph or last_current is None:
                self.move_to(new_para)
            else:
                new_para.insert_after(self.cursor, None, new_para.last_child)

        if self.document.is_track_revisions_enabled:
            from aspose.words_foss.model.revisions import revisiontrackingutil
            revisiontrackingutil.add_insert_revision(
                last_current if last_current is not None else new_para,
                self.document.edit_session)

        return self.current_paragraph

    def insert_section(self, sectionStart: SectionStart) -> None:
        self.check_can_serious_break(True)
        self.insert_section_core(sectionStart)

    def insert_section_core(self, sectionStart: SectionStart) -> None:
        self.insert_paragraph()

        # Word marks the section break as inserted; the DOM has only the Section node,
        # so revision tracking is suspended while the section is built.
        with SuspendTrackRevisionsDocument(self.document):
            new_sect_pr = attrcollectionextension.clone(self.current_section.sect_pr)

            new_section = Section(self._DocumentBuilder__doc, new_sect_pr)
            new_section.page_setup.section_start = sectionStart
            new_section.append_child(Body(self._DocumentBuilder__doc))

            self.current_section.insert_next(new_section)

            # Only the main text is moved; headers and footers are not copied.
            new_section.body.insert_after(self.current_paragraph, None, new_section.body.last_child)

    @overload
    def move_to_field(self, field: 'Field', isAfter: bool, /) -> None: ...
    @overload
    def move_to_field(self, field: 'Field', isAfter: bool, isDeleteField: bool, /) -> bool: ...
    def move_to_field(self, field: 'Field', isAfter: bool, isDeleteField: bool = ..., /) -> None | bool:
        two_args = isDeleteField is ...
        if two_args:
            isDeleteField = False

        # WORDSNET-1489 Merge fields lose formatting.
        format_provider = field.format.get_field_result_format_provider()
        format_source = format_provider.get_source_node()

        if isDeleteField:
            new_cursor = field.remove()
            if new_cursor is None:
                return False
        elif isAfter:
            # If the field is at the end of the paragraph, move to the paragraph node itself.
            new_cursor = field.end.next_sibling
            if new_cursor is None:
                new_cursor = field.end.parent_paragraph
        else:
            new_cursor = field.start

        self.move_to(new_cursor)
        if format_source is not None:
            self.set_font(format_source.run_pr, True)

        return None if two_args else True

    def move_to_header_footer(self, headerFooterType: HeaderFooterType) -> None:
        self.move_to(
            self.current_section,
            wordutil.header_footer_type_to_story_type(headerFooterType),
            0,
            0)

    @overload
    def move_to_merge_field(self, fieldName: str, /) -> bool: ...
    @overload
    def move_to_merge_field(self, fieldName: str, isAfter: bool, isDeleteField: bool, /) -> bool: ...
    def move_to_merge_field(self, fieldName: str, isAfter: bool = ..., isDeleteField: bool = ..., /) -> bool:
        if isAfter is ...:
            isAfter = True
            isDeleteField = True

        if fieldName is None:
            raise ArgumentNullException("fieldName")

        from aspose.words_foss.model.fields.fields.mailmerge.mergefieldfinder import MergeFieldFinder

        # WORDSNET-10934 Cursor may reference to removed node.
        if self.cursor.is_removed:
            merge_field = MergeFieldFinder.find_merge_field(self._DocumentBuilder__doc, fieldName)
        else:
            merge_field = MergeFieldFinder.find_merge_field_from_node(self.cursor, fieldName)

        if merge_field is None:
            return False

        return self.move_to_field(merge_field, isAfter, isDeleteField)

    @property
    def page_setup(self) -> PageSetup:
        return self.current_section.page_setup

    @property
    def paragraph_break_char_replacement(self) -> ParagraphBreakCharReplacement:
        return self._DocumentBuilder__paragraph_break_char_replacement

    @paragraph_break_char_replacement.setter
    def paragraph_break_char_replacement(self, value: ParagraphBreakCharReplacement) -> None:
        self._DocumentBuilder__paragraph_break_char_replacement = value

    def reset_to_default_attrs(self) -> None:
        # WORDSNET-5727 reset to default attributes. Clearing attributes results in ugly rendering.
        self.table_pr.clear()
        TablePr.create_ms_word_looking().expand_to(self.table_pr)

    def write_core(self, text: str, isWriteln: bool) -> None:
        if text is None:
            raise ArgumentNullException("text")

        if self.is_at_end_of_structured_document_tag:
            level = self.cursor.level
            if level == MarkupLevel.Block:
                self.insert_paragraph()
                isWriteln = False
            elif level == MarkupLevel.Inline:
                pass
            else:
                raise InvalidOperationException("Cannot insert text at this cursor position.")

        # Convert CrLf and Lf into Crs.
        normalized_text = wordutil.normalize_to_word(text)

        # If text had any Crs insert paragraphs as appropriate.
        para_start = 0
        while para_start <= len(normalized_text):
            para_end = normalized_text.find(controlchar.ParagraphBreakChar, para_start)
            if para_end != -1:
                length = para_end - para_start
                if length > 0:
                    self.insert_bidi_aware_run(normalized_text[para_start:para_end])

                # WORDSNET-27645 Ensure that whole multi-line text inserted into one location.
                self.ensure_at_structured_document_tag_end()

                replacement = self._DocumentBuilder__paragraph_break_char_replacement
                if replacement == ParagraphBreakCharReplacement.Paragraph:
                    self.insert_paragraph()
                elif replacement == ParagraphBreakCharReplacement.ParagraphBreakChar:
                    self.insert_run(controlchar.ParagraphBreak)
                else:
                    raise ArgumentOutOfRangeException()

                para_start = para_end + 1
            else:
                # No more paragraph breaks are found.
                length = len(normalized_text) - para_start
                if length > 0:
                    self.insert_bidi_aware_run(normalized_text[para_start:])

                if isWriteln:
                    self.insert_paragraph()

                break


from inspect import getattr_static as _static

DocumentBuilder_partial_part_9.move_to_field = _api.keywords(_static(DocumentBuilder_partial_part_9, 'move_to_field'), False, [['field', 'isAfter'], ['field', 'isAfter', 'isDeleteField']])
DocumentBuilder_partial_part_9.move_to_header_footer = _api.keywords(_static(DocumentBuilder_partial_part_9, 'move_to_header_footer'), False, [['headerFooterType']])
DocumentBuilder_partial_part_9.move_to_merge_field = _api.keywords(_static(DocumentBuilder_partial_part_9, 'move_to_merge_field'), False, [['fieldName'], ['fieldName', 'isAfter', 'isDeleteField']])

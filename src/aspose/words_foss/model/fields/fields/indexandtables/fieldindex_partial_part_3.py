from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.model.fields.fieldcode.fieldcodeindex import FieldCodeIndex
    from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
    from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexvalidateresult import FieldIndexValidateResult
    from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexwritecontext import FieldIndexWriteContext
    from aspose.words_foss.model.fields.fields.numbering.fieldseqdataprovider import FieldSeqDataProvider
    from aspose.words_foss.model.fields.fieldtexthelper import FieldTextHelper
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing import FieldUpdateActionDoNothing
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.fields.indexandtables.index.indexentry import IndexEntry
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.sections.sectpr import SectPr
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    FieldCodeIndex = _lazy_import(globals(), 'FieldCodeIndex', 'aspose.words_foss.model.fields.fieldcode.fieldcodeindex', 'FieldCodeIndex')
    FieldIndexAndTablesUtil = _lazy_import(globals(), 'FieldIndexAndTablesUtil', 'aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil', 'FieldIndexAndTablesUtil')
    FieldIndexValidateResult = _lazy_import(globals(), 'FieldIndexValidateResult', 'aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexvalidateresult', 'FieldIndexValidateResult')
    FieldIndexWriteContext = _lazy_import(globals(), 'FieldIndexWriteContext', 'aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexwritecontext', 'FieldIndexWriteContext')
    FieldSeqDataProvider = _lazy_import(globals(), 'FieldSeqDataProvider', 'aspose.words_foss.model.fields.fields.numbering.fieldseqdataprovider', 'FieldSeqDataProvider')
    FieldTextHelper = _lazy_import(globals(), 'FieldTextHelper', 'aspose.words_foss.model.fields.fieldtexthelper', 'FieldTextHelper')
    FieldUpdateActionDoNothing = _lazy_import(globals(), 'FieldUpdateActionDoNothing', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing', 'FieldUpdateActionDoNothing')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    IndexEntry = _lazy_import(globals(), 'IndexEntry', 'aspose.words_foss.model.fields.fields.indexandtables.index.indexentry', 'IndexEntry')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    SectPr = _lazy_import(globals(), 'SectPr', 'aspose.words_foss.model.sections.sectpr', 'SectPr')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier


class FieldIndex_partial_part_3:
    def is_error(self, updater: FieldUpdater) -> bool:
        validate_result = self.validate(updater)
        return validate_result.is_error

    def update_core(self) -> FieldUpdateAction:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindex import FieldIndex

        # Ensure that field code is valid.
        validate_result = self.validate(self.updater)
        if validate_result.is_error:
            return FieldUpdateActionInsertErrorMessage(self, validate_result.error_message)

        self.updater.reflow_layout()

        field_code = validate_result.field_code

        field_seq_data_provider = (
            self.updater.data_providers.ensure(FieldSeqDataProvider(self.updater))
            if field_code.has_sequence_name
            else None
        )

        # Build an index entry/subentry tree based on the whole document or its part contained within the specified
        # bookmark if any.
        if field_code.has_bookmark_name:
            bookmark = validate_result.bookmark

            # Do not use Bookmark.GetNodeRange() since MS Word processes table column bookmarks as common ones here.
            bookmark_range = NodeRange(bookmark.bookmark_start, False, bookmark.bookmark_end, False)
            root_entry = IndexEntry.get_root_entry(field_code, field_seq_data_provider, bookmark_range)
        else:
            root_entry = IndexEntry.get_root_entry(field_code, field_seq_data_provider, self.document)

        if not root_entry.has_subentries:
            return FieldUpdateActionInsertErrorMessage(self, "No index entries found.")

        # An INDEX field result is quite complex, so let's build it right away.
        with self.update_context.remove_old_result_safe():
            builder = FieldIndexAndTablesUtil.get_document_builder(self)
            FieldIndexAndTablesUtil.convert_outer_inline_sdt_to_block(self)

            initial_columns_sect_pr = None

            if field_code.has_number_of_columns:
                # Remember the columns settings for the current section and insert a section break with the
                # provided number of columns. MS Word behavior.
                index_columns_sect_pr = SectPr()
                index_columns_sect_pr.columns_count = field_code.number_of_columns
                index_columns_sect_pr.columns_spacing = 720  # MS Word uses this value here.

                initial_columns_sect_pr = FieldIndex.insert_section(builder, index_columns_sect_pr)

            # Write the entry/subentry tree.
            self._FieldIndex__write_context = FieldIndexWriteContext(field_code, builder)
            self.write_subentries(None, root_entry, IndexEntry.MinSubentryLevel)
            self._FieldIndex__write_context = None

            if field_code.has_number_of_columns:
                # Insert a section break with the old columns settings.
                builder.move_to(self.end)
                FieldIndex.insert_section(builder, initial_columns_sect_pr)

        # Everything is done, simply return empty action.
        return FieldUpdateActionDoNothing(self)

    def validate(self, updater: FieldUpdater) -> FieldIndexValidateResult:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindex import FieldIndex

        error_message = None
        field_code = None
        bookmark = None

        if not FieldIndex.has_body_as_story_ancestor(self.start):
            # An INDEX field can not be contained outside a document body (even in shapes within a body).
            error_message = "Error! Index not allowed in footnote, endnote, header, footer, or comment."
        else:
            # Cache FieldIndex properties as they are used multiple times during the update.
            field_code = FieldCodeIndex(self)

            if field_code.has_letter_range and not field_code.is_letter_range_valid:
                error_message = "Error! Not a valid range of characters."
            elif field_code.has_bookmark_name:
                # Check whether a bookmark with the specified name exists in a document body.
                bookmark = updater.get_cached_bookmark(field_code.bookmark_name)
                if (bookmark is not None) and not FieldIndex.has_body_as_story_ancestor(bookmark.bookmark_start):
                    bookmark = None

                if bookmark is None:
                    error_message = Bookmark.ErrorBookmarkNotDefined

        return FieldIndexValidateResult(error_message, field_code, bookmark)

    def write_page_number_replacements(self, refNode: Node, subentry: IndexEntry, styleIdentifier: StyleIdentifier) -> None:
        if not subentry.has_page_number_replacements:
            return

        for page_number_info in subentry.page_number_infos:
            if page_number_info.ref_field_code.has_page_number_replacement:
                self.write_page_number_replacement(refNode, page_number_info.ref_field_code, styleIdentifier)

    def write_page_numbers(self, refNode: Node, subentry: IndexEntry, styleIdentifier: StyleIdentifier) -> None:
        if not subentry.has_page_number_infos:
            return

        self._FieldIndex__write_context.start_write_page_numbers()

        last_first_page_number = -1
        last_first_sequence_value = -1

        for page_number_info in subentry.page_number_infos:
            # Page number replacements should be written after all of the direct page numbers.
            if page_number_info.ref_field_code.has_page_number_replacement:
                continue

            first_sequence_value = 0
            last_sequence_value = 0

            # Get a sequence value(s) for the page number if any sequence is used to build page numbers.
            if self._FieldIndex__write_context.field_code.has_sequence_name:
                if page_number_info.has_page_range:
                    first_sequence_value = page_number_info.first_sequence_number
                    last_sequence_value = page_number_info.last_sequence_number
                else:
                    first_sequence_value = page_number_info.first_sequence_number

            # MS Word merges sequential identical single page numbers. Let's call this a merged sequence.
            if (page_number_info.first_page_number != last_first_page_number) or (first_sequence_value != last_first_sequence_value):
                # A merged sequence is broken, so write it if any.
                self.write_single_page_number(last_first_sequence_value)

                last_first_page_number = page_number_info.first_page_number
                last_first_sequence_value = first_sequence_value

            if page_number_info.ref_field_code.has_page_range_bookmark_name and not page_number_info.has_single_page_range:
                if page_number_info.has_page_range:
                    # Write a valid page number range considering possible merged sequence presence.
                    self.write_page_number_range(page_number_info, first_sequence_value, last_sequence_value)
                else:
                    # A merged sequence is broken, so write it if any.
                    self.write_single_page_number(first_sequence_value)

                    # Write an invalid page number range.
                    self.write_page_range_bookmark_error(page_number_info, first_sequence_value)
            elif not self._FieldIndex__write_context.has_current_single_page_number_info:
                # Remember the first item of a merged sequence.
                self._FieldIndex__write_context.current_single_page_number_info = page_number_info

        # Write the last merged sequence if any.
        self.write_single_page_number(last_first_sequence_value)

        # And now it's time to write page number replacements.
        self.write_page_number_replacements(refNode, subentry, styleIdentifier)

    def write_subentries(self, dummyRefNode: Node, entry: IndexEntry, subentryLevel: int) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindex import FieldIndex

        if not entry.has_subentries:
            return

        is_min_subentry_level = subentryLevel == IndexEntry.MinSubentryLevel
        need_write_heading = is_min_subentry_level and self._FieldIndex__write_context.field_code.has_heading
        style_identifier = FieldIndex.get_style_identifier(subentryLevel)
        last_start_char = "\x00"

        index = 0
        while index < entry.subentry_count:
            subentry_text = entry.get_subentry_text(index)
            start_char_index = stringutil.index_of_non_whitespace(subentry_text)

            # Do not write an empty subentry. But write its subentries though. MS Word behavior.
            if start_char_index == -1:
                # Ensure that a subentry of the min level is not empty.

                self.write_subentries(dummyRefNode, entry.get_subentry(index), subentryLevel + 1)
            else:
                if need_write_heading:
                    start_char = CultureInfo.invariant_culture.text_info.to_upper(subentry_text[start_char_index])

                    # Write a heading only if the start character is changed.
                    if last_start_char != start_char:
                        self.write_heading(start_char)
                        last_start_char = start_char

                self.write_subentry(dummyRefNode, entry, subentryLevel, index, style_identifier)

            index += 1

    def write_subentry(self, dummyRefNode: Node, entry: IndexEntry, subentryLevel: int, subentryIndex: int, styleIdentifier: StyleIdentifier) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindex import FieldIndex

        # Initialize a dummy (i.e. temporary) reference node together with containing paragraph if it was not
        # initialized yet.
        if dummyRefNode is None:
            FieldIndexAndTablesUtil.set_up_entry_paragraph(self, self._FieldIndex__write_context.document_builder, styleIdentifier)
            FieldIndexAndTablesUtil.ensure_entry_paragraph_tab_stop(self._FieldIndex__write_context.document_builder, None)

            dummyRefNode = FieldIndexAndTablesUtil.create_and_insert_dummy_ref_node(self._FieldIndex__write_context.document_builder)
            self._FieldIndex__write_context.document_builder.move_to(dummyRefNode)

        subentry = entry.get_subentry(subentryIndex)

        if self._FieldIndex__write_context.field_code.run_subentries_on_same_line:
            # Precede a subentry with a non-min level by non-overridable separator.
            if (subentryIndex == 0) and (subentryLevel == IndexEntry.MinSubentryLevel + 1) and not entry.has_page_number_infos:
                FieldTextHelper.write_text_bidi_aware(self, self._FieldIndex__write_context.document_builder, ": ")
            elif subentryLevel != IndexEntry.MinSubentryLevel:
                FieldTextHelper.write_text_bidi_aware(self, self._FieldIndex__write_context.document_builder, "; ")

        preceding_node = dummyRefNode.previous_sibling

        self.copy_subentry_nodes(subentry.node_range, dummyRefNode, styleIdentifier)

        start_node = preceding_node.next_sibling if preceding_node is not None else dummyRefNode.parent_node.first_child
        end_node = dummyRefNode.previous_sibling

        # Subentry nodes should be trimmed. MS Word behavior.
        FieldIndex.trim_subentry_nodes(start_node, end_node, True)
        FieldIndex.trim_subentry_nodes(end_node, start_node, False)

        self.write_page_numbers(dummyRefNode, subentry, styleIdentifier)

        # Remove a dummy reference node if subentries are written on separate paragraphs (i.e. \r switch is not used)
        # and set it to null, it not to be used for subentries of this subentry.
        if not self._FieldIndex__write_context.field_code.run_subentries_on_same_line:
            dummyRefNode.remove()
            dummyRefNode = None

        self.write_subentries(dummyRefNode, subentry, subentryLevel + 1)

        # If subentries are written on the same paragraph (i.e. \r switch is used) we should remove a dummy reference
        # node only at the min level i.e. when all of the subentries are written.
        if (subentryLevel == IndexEntry.MinSubentryLevel) and self._FieldIndex__write_context.field_code.run_subentries_on_same_line:
            dummyRefNode.remove()
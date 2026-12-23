from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.fields.numbering.fieldseqdataprovider import FieldSeqDataProvider
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.nodes.manipulation.noderemover import NodeRemover
    from aspose.words_foss.model.nodes.manipulation.nodejoinmode import NodeJoinMode
    from aspose.words_foss.model.fields.fields.indexandtables.toc.tochyperlinkentryattributemodifier import TocHyperlinkEntryAttributeModifier
    from aspose.words_foss.model.fields.fields.indexandtables.toc.tocnormalentryattributemodifier import TocNormalEntryAttributeModifier
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FieldIndexAndTablesUtil = _lazy_import(globals(), 'FieldIndexAndTablesUtil', 'aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil', 'FieldIndexAndTablesUtil')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    NodeRemover = _lazy_import(globals(), 'NodeRemover', 'aspose.words_foss.model.nodes.manipulation.noderemover', 'NodeRemover')
    NodeJoinMode = _lazy_import(globals(), 'NodeJoinMode', 'aspose.words_foss.model.nodes.manipulation.nodejoinmode', 'NodeJoinMode')
    TocHyperlinkEntryAttributeModifier = _lazy_import(globals(), 'TocHyperlinkEntryAttributeModifier', 'aspose.words_foss.model.fields.fields.indexandtables.toc.tochyperlinkentryattributemodifier', 'TocHyperlinkEntryAttributeModifier')
    TocNormalEntryAttributeModifier = _lazy_import(globals(), 'TocNormalEntryAttributeModifier', 'aspose.words_foss.model.fields.fields.indexandtables.toc.tocnormalentryattributemodifier', 'TocNormalEntryAttributeModifier')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentry import ITocEntry
    from aspose.words_foss.model.nodes.node import Node


class FieldToc_partial_part_3:
    def build_entry_page_number(self, builder: DocumentBuilder, entry: ITocEntry, sourceEntryBookmarkName: str, options: FieldToc.ParsedFieldToc) -> None:
        # WORDSNET-20691 MS Word applies tabstop regardless of presence of page number.
        FieldIndexAndTablesUtil.ensure_entry_paragraph_tab_stop(builder, self.start.parent_paragraph)

        omit_page_number = (
            self.is_page_number_omitting_level_range_specified
            and options.page_number_omitting_level_range.is_in_range(entry.level)
        ) or entry.omit_page_number

        # Build this unless we are instructed to omit page number.
        if omit_page_number:
            return

        if stringutil.has_chars(self.entry_separator):
            # Word only takes the first character of the custom separator.
            separator = self.entry_separator[0]
        else:
            separator = controlchar.Tab
        builder.write(separator)

        if self.prefixed_sequence_identifier:
            self.build_entry_page_number_prefix(builder, entry, sourceEntryBookmarkName)

            if stringutil.has_chars(self.sequence_separator):
                sequence_separator = self.sequence_separator[0]
            else:
                sequence_separator = "-"
            builder.write(sequence_separator)

        self.build_entry_page_number_postfix(builder, entry, sourceEntryBookmarkName)

        self.updater.freeze_toc_entry_bookmark(sourceEntryBookmarkName)

    @staticmethod
    def build_entry_page_number_postfix(builder: DocumentBuilder, entry: ITocEntry, sourceEntryBookmarkName: str) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        if entry.has_bookmark:
            # Insert a PAGEREF field whose result is just a placeholder ("?") for the page number.
            builder.insert_field(
                " PAGEREF {0} \\h ".format(sourceEntryBookmarkName),
                FieldToc._FieldToc__page_number_placeholder)
        else:
            builder.write(str(entry.get_page_number()))

    def build_entry_page_number_prefix(self, builder: DocumentBuilder, entry: ITocEntry, sourceEntryBookmarkName: str) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        if entry.has_bookmark:
            builder.insert_field(
                " SEQ {0} {1} \\* ARABIC ".format(self.prefixed_sequence_identifier, sourceEntryBookmarkName),
                FieldToc._FieldToc__page_number_placeholder)

            provider = self.updater.data_providers.get_of_type(FieldSeqDataProvider)
            if provider is not None:
                provider.add_sequence_bookmark(sourceEntryBookmarkName)
        else:
            builder.write(str(entry.get_sequence_value(self.prefixed_sequence_identifier)))

    @property
    def custom_styles(self) -> str:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.get_switch_argument_as_string(FieldToc._FieldToc__custom_styles_switch)

    @custom_styles.setter
    def custom_styles(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        self.field_code_cache.set_switch(FieldToc._FieldToc__custom_styles_switch, value)

    @property
    def entry_identifier(self) -> str:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.get_switch_argument_as_string(FieldToc._FieldToc__entry_identifier_switch)

    @entry_identifier.setter
    def entry_identifier(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        self.field_code_cache.set_switch(FieldToc._FieldToc__entry_identifier_switch, value)

    @property
    def entry_level_range(self) -> str:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.get_switch_argument_as_string(FieldToc._FieldToc__entry_level_range_switch)

    @entry_level_range.setter
    def entry_level_range(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        self.field_code_cache.set_switch(FieldToc._FieldToc__entry_level_range_switch, value)

    @property
    def entry_separator(self) -> str:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.get_switch_argument_as_string(FieldToc._FieldToc__entry_separator_switch)

    @entry_separator.setter
    def entry_separator(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        self.field_code_cache.set_switch(FieldToc._FieldToc__entry_separator_switch, value)

    def get_attribute_modifier(self, entry: ITocEntry) -> INodeModifier:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        # WORDSNET-23594 Strip duplicate direct formatting from TOC entries
        # WORDSNET-26975 Wrong colors in TOC.
        toc_style_id = FieldToc.get_style_identifier_for_level(entry.level, False)

        if self.insert_hyperlinks and entry.has_bookmark:
            return TocHyperlinkEntryAttributeModifier(toc_style_id, self.document.styles)
        return TocNormalEntryAttributeModifier(toc_style_id, self.document.styles, not entry.is_linked_style_toc_entry)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        if switchName in (
            FieldToc._FieldToc__insert_hyperlinks_switch,
            FieldToc._FieldToc__use_paragraph_outline_level_switch,
            FieldToc._FieldToc__preserve_tabs_switch,
            FieldToc._FieldToc__preserve_line_breaks_switch,
            FieldToc._FieldToc__hide_in_web_layout_switch,
        ):
            return FieldSwitchType.Flag
        if switchName in (
            FieldToc._FieldToc__captionless_table_of_figures_label_switch,
            FieldToc._FieldToc__bookmark_name_switch,
            FieldToc._FieldToc__table_of_figures_label_switch,
            FieldToc._FieldToc__sequence_separator_switch,
            FieldToc._FieldToc__entry_identifier_switch,
            FieldToc._FieldToc__entry_level_range_switch,
            FieldToc._FieldToc__page_number_omitting_level_range_switch,
            FieldToc._FieldToc__heading_level_range_switch,
            FieldToc._FieldToc__entry_separator_switch,
            FieldToc._FieldToc__prefixed_sequence_identifier_switch,
            FieldToc._FieldToc__custom_styles_switch,
        ):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def heading_level_range(self) -> str:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.get_switch_argument_as_string(FieldToc._FieldToc__heading_level_range_switch)

    @heading_level_range.setter
    def heading_level_range(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        self.field_code_cache.set_switch(FieldToc._FieldToc__heading_level_range_switch, value)

    @property
    def hide_in_web_layout(self) -> bool:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.has_switch(FieldToc._FieldToc__hide_in_web_layout_switch)

    @hide_in_web_layout.setter
    def hide_in_web_layout(self, value: bool) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        self.field_code_cache.set_switch(FieldToc._FieldToc__hide_in_web_layout_switch, value)

    def insert_extra_paragraph(self, builder: DocumentBuilder) -> None:
        next_or_parent = self.end.next_sibling
        if next_or_parent is None:
            next_or_parent = self.end.parent_node
        builder.move_to(next_or_parent)

        # WORDSNET-17217 Workaround. The DocumentBuilder.InsertParagraph loses ParagraphBreakRunPr.
        current_para_break_pr = attrcollectionextension.clone(
            builder.current_paragraph.paragraph_break_run_pr)

        builder.ensure_at_structured_document_tag_end()

        builder.writeln()
        builder.current_paragraph.paragraph_break_run_pr = current_para_break_pr

        para = builder.current_paragraph
        builder.move_to(builder.current_paragraph.previous_non_annotation_sibling)
        builder.paragraph_format.clear_formatting()
        builder.current_paragraph.paragraph_break_font.clear_formatting()
        para.clone_list_label_string_and_value_if_needed(builder.current_paragraph)

        self._FieldToc__is_extra_para_was_added = True

    def insert_hyperlink(self, entry: ITocEntry, refNode: Node, builder: DocumentBuilder, sourceEntryBookmarkName: str) -> Node:
        if self.insert_hyperlinks and entry.has_bookmark:
            builder.move_to(refNode)
            field = builder.insert_field(' HYPERLINK \\l "{0}" '.format(sourceEntryBookmarkName), "")
            return field.end

        return refNode

    @property
    def insert_hyperlinks(self) -> bool:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.has_switch(FieldToc._FieldToc__insert_hyperlinks_switch)

    @insert_hyperlinks.setter
    def insert_hyperlinks(self, value: bool) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        self.field_code_cache.set_switch(FieldToc._FieldToc__insert_hyperlinks_switch, value)

    @property
    def is_page_number_omitting_level_range_specified(self) -> bool:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.has_switch(FieldToc._FieldToc__page_number_omitting_level_range_switch)

    @property
    def page_number_omitting_level_range(self) -> str:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.get_switch_argument_as_string(FieldToc._FieldToc__page_number_omitting_level_range_switch)

    @page_number_omitting_level_range.setter
    def page_number_omitting_level_range(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        self.field_code_cache.set_switch(FieldToc._FieldToc__page_number_omitting_level_range_switch, value)

    @property
    def prefixed_sequence_identifier(self) -> str:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.get_switch_argument_as_string(FieldToc._FieldToc__prefixed_sequence_identifier_switch)

    @prefixed_sequence_identifier.setter
    def prefixed_sequence_identifier(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        self.field_code_cache.set_switch(FieldToc._FieldToc__prefixed_sequence_identifier_switch, value)

    @property
    def preserve_line_breaks(self) -> bool:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.has_switch(FieldToc._FieldToc__preserve_line_breaks_switch)

    @preserve_line_breaks.setter
    def preserve_line_breaks(self, value: bool) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        self.field_code_cache.set_switch(FieldToc._FieldToc__preserve_line_breaks_switch, value)

    @property
    def preserve_tabs(self) -> bool:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.has_switch(FieldToc._FieldToc__preserve_tabs_switch)

    @preserve_tabs.setter
    def preserve_tabs(self, value: bool) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        self.field_code_cache.set_switch(FieldToc._FieldToc__preserve_tabs_switch, value)

    def remove_extra_paragraph(self) -> None:
        end_paragraph = self.end.parent_paragraph
        if end_paragraph.next_sibling is None:
            return

        to_remove = end_paragraph.next_non_annotation_sibling

        if to_remove.has_child_nodes:
            NodeRemover.remove(to_remove, True, to_remove.first_child, False, NodeJoinMode.JoinToNextSibling)
        else:
            end_paragraph.para_pr = to_remove.para_pr
            end_paragraph.paragraph_break_run_pr = to_remove.paragraph_break_run_pr
            to_remove.remove()

    @property
    def sequence_separator(self) -> str:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return self.field_code_cache.get_switch_argument_as_string(FieldToc._FieldToc__sequence_separator_switch)

    @sequence_separator.setter
    def sequence_separator(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        self.field_code_cache.set_switch(FieldToc._FieldToc__sequence_separator_switch, value)
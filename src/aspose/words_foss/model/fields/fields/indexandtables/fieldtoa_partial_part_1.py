from __future__ import annotations
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.nodes.navigation.compositemodifier import CompositeModifier
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.externaldocumentmodifier import ExternalDocumentModifier
    from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
    from aspose.words_foss.model.fields.fields.numbering.fieldseqdataprovider import FieldSeqDataProvider
    from aspose.words_foss.model.fields.fieldcode.fieldtokendecodernodemodifier import FieldTokenDecoderNodeModifier
    from aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions import FieldTokenDecoderOptions
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing import FieldUpdateActionDoNothing
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
    from aspose.words_foss.model.fields.fields.indexandtables.toa.toaentry import ToaEntry
    from aspose.words_foss.model.fields.fields.indexandtables.toa.toaentryattributemodifier import ToaEntryAttributeModifier
    from aspose.words_foss.model.fields.fields.indexandtables.toa.toaentryextractor import ToaEntryExtractor
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CompositeModifier = _lazy_import(globals(), 'CompositeModifier', 'aspose.words_foss.model.nodes.navigation.compositemodifier', 'CompositeModifier')
    ExternalDocumentModifier = _lazy_import(globals(), 'ExternalDocumentModifier', 'aspose.words_foss.model.fields.externaldocumentmodifier', 'ExternalDocumentModifier')
    FieldIndexAndTablesUtil = _lazy_import(globals(), 'FieldIndexAndTablesUtil', 'aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil', 'FieldIndexAndTablesUtil')
    FieldSeqDataProvider = _lazy_import(globals(), 'FieldSeqDataProvider', 'aspose.words_foss.model.fields.fields.numbering.fieldseqdataprovider', 'FieldSeqDataProvider')
    FieldTokenDecoderNodeModifier = _lazy_import(globals(), 'FieldTokenDecoderNodeModifier', 'aspose.words_foss.model.fields.fieldcode.fieldtokendecodernodemodifier', 'FieldTokenDecoderNodeModifier')
    FieldTokenDecoderOptions = _lazy_import(globals(), 'FieldTokenDecoderOptions', 'aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions', 'FieldTokenDecoderOptions')
    FieldUpdateActionDoNothing = _lazy_import(globals(), 'FieldUpdateActionDoNothing', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing', 'FieldUpdateActionDoNothing')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    NodeCopier = _lazy_import(globals(), 'NodeCopier', 'aspose.words_foss.model.nodes.manipulation.nodecopier', 'NodeCopier')
    ToaEntryAttributeModifier = _lazy_import(globals(), 'ToaEntryAttributeModifier', 'aspose.words_foss.model.fields.fields.indexandtables.toa.toaentryattributemodifier', 'ToaEntryAttributeModifier')
    ToaEntryExtractor = _lazy_import(globals(), 'ToaEntryExtractor', 'aspose.words_foss.model.fields.fields.indexandtables.toa.toaentryextractor', 'ToaEntryExtractor')


class FieldToa_partial_part_1:
    def build_entries(self, entries: list[ToaEntry], builder: DocumentBuilder) -> None:
        use_passim = self.use_passim

        entry_separator = self.normalize_separator(self.entry_separator, controlchar.Tab)
        page_number_list_separator = self.normalize_separator(self.page_number_list_separator, ", ")
        sequence_separator = self.normalize_separator(self.sequence_separator, "-")
        page_range_separator = self.normalize_separator(self.page_range_separator, "\u2013")

        toa_entry_attribute_modifier = ToaEntryAttributeModifier(
            self.document.styles, self.remove_entry_formatting
        )

        for entry in entries:
            self.build_entry(
                builder,
                entry,
                toa_entry_attribute_modifier,
                use_passim,
                entry_separator,
                page_number_list_separator,
                sequence_separator,
                page_range_separator,
            )

    def build_entry(self, builder: DocumentBuilder, entry: ToaEntry, toaEntryAttributeModifier: INodeModifier, usePassim: bool, entrySeparator: str, pageNumberListSeparator: str, sequenceSeparator: str, pageRangeSeparator: str) -> None:
        FieldIndexAndTablesUtil.set_up_entry_paragraph(self, builder, StyleIdentifier.TableOfAuthorities)
        FieldIndexAndTablesUtil.ensure_entry_paragraph_tab_stop(builder, None)

        modifier = CompositeModifier()

        entry_document = entry.range.document
        if entry_document is not self.document:
            modifier.add_modifier(
                ExternalDocumentModifier(entry_document, self.document, ImportFormatMode.UseDestinationStyles)
            )

        modifier.add_modifier(FieldTokenDecoderNodeModifier(entry.range, FieldTokenDecoderOptions.All))
        modifier.add_modifier(toaEntryAttributeModifier)

        dummy_ref_node = FieldIndexAndTablesUtil.create_and_insert_dummy_ref_node(builder)
        NodeCopier.copy_without_fields(entry.range, dummy_ref_node, modifier, None, True)

        builder.write(entrySeparator)

        runs = entry.build_pages_runs(
            builder.document, usePassim, pageNumberListSeparator, sequenceSeparator, pageRangeSeparator
        )
        for run in runs:
            builder.insert_node(run)

        dummy_ref_node.remove()

    def build_heading(self, category: int, builder: DocumentBuilder) -> None:
        if not self.use_heading:
            return

        heading = self.fetch_document().field_options.effective_toa_categories[category]

        FieldIndexAndTablesUtil.set_up_entry_paragraph(self, builder, StyleIdentifier.ToaHeading)
        FieldIndexAndTablesUtil.ensure_entry_paragraph_tab_stop(builder, None)

        builder.write(heading)

    @staticmethod
    def normalize_separator(switchValue: str, defaultValue: str) -> str:
        max_separator_length = 15

        return (
            defaultValue
            if switchValue is None
            else stringutil.truncate(switchValue, max_separator_length)
        )

    def update_core(self) -> FieldUpdateAction:
        bookmark = None
        if self.has_bookmark_name_switch:
            bookmark_name = self.bookmark_name
            if bookmark_name is None:
                return FieldUpdateActionInsertErrorMessage(self, self._FieldToa__no_bookmark_name_given_error)

            bookmark = self.fetch_bookmark(bookmark_name)
            if bookmark is None:
                return FieldUpdateActionInsertErrorMessage(self, self._FieldToa__bookmark_not_defined_error)

        entry_category = self.entry_category
        category_number = formatterpal.try_parse_int(entry_category)
        if category_number <= 0:
            return FieldUpdateActionInsertErrorMessage(self, self._FieldToa__category_number_not_found_error)

        sequence_name = self.sequence_name
        seq_data_provider = (
            self.updater.data_providers.ensure(FieldSeqDataProvider(self.updater))
            if sequence_name is not None
            else None
        )

        entries = ToaEntryExtractor.extract_toa_entries(
            self.fetch_document(), entry_category, bookmark, sequence_name, seq_data_provider
        )
        if len(entries) == 0:
            return FieldUpdateActionInsertErrorMessage(
                self, self._FieldToa__no_table_of_authorities_entries_found_error
            )

        with self.update_context.remove_old_result_safe():
            builder = FieldIndexAndTablesUtil.get_document_builder(self)
            FieldIndexAndTablesUtil.convert_outer_inline_sdt_to_block(self)

            self.build_heading(category_number, builder)
            self.build_entries(entries, builder)

        return FieldUpdateActionDoNothing(self)
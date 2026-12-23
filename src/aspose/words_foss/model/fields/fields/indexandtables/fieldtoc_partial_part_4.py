from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.nodes.navigation.compositemodifier import CompositeModifier
    from aspose.words_foss.model.nodes.manipulation.compositenodecopierlistener import CompositeNodeCopierListener
    from aspose.words_foss.model.nodes.manipulation.compositenodereplacer import CompositeNodeReplacer
    from aspose.words_foss.model.fields.update.externalaction.externalactionupdatelistlabels import ExternalActionUpdateListLabels
    from aspose.words_foss.model.fields.externaldocumentmodifier import ExternalDocumentModifier
    from aspose.words_foss.model.fields.fieldfakeresultappender import FieldFakeResultAppender
    from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
    from aspose.words_foss.model.nodes.manipulation.fieldremoverretaincertainfieldsfilter import FieldRemoverRetainCertainFieldsFilter
    from aspose.words_foss.model.fields.fields.indexandtables.fieldtc import FieldTC
    from aspose.words_foss.model.fields.fieldcode.fieldtokendecodernodemodifier import FieldTokenDecoderNodeModifier
    from aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions import FieldTokenDecoderOptions
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing import FieldUpdateActionDoNothing
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange import LevelRange
    from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
    from aspose.words_foss.model.fields.fields.indexandtables.toc.refdoctocentry import RefDocTocEntry
    from aspose.words_foss.model.fields.fields.indexandtables.toc.tocentryextractor import TocEntryExtractor
    from aspose.words_foss.model.fields.fields.indexandtables.toc.tocentrynodemodifier import TocEntryNodeModifier
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    CompositeModifier = _lazy_import(globals(), 'CompositeModifier', 'aspose.words_foss.model.nodes.navigation.compositemodifier', 'CompositeModifier')
    CompositeNodeCopierListener = _lazy_import(globals(), 'CompositeNodeCopierListener', 'aspose.words_foss.model.nodes.manipulation.compositenodecopierlistener', 'CompositeNodeCopierListener')
    CompositeNodeReplacer = _lazy_import(globals(), 'CompositeNodeReplacer', 'aspose.words_foss.model.nodes.manipulation.compositenodereplacer', 'CompositeNodeReplacer')
    ExternalActionUpdateListLabels = _lazy_import(globals(), 'ExternalActionUpdateListLabels', 'aspose.words_foss.model.fields.update.externalaction.externalactionupdatelistlabels', 'ExternalActionUpdateListLabels')
    ExternalDocumentModifier = _lazy_import(globals(), 'ExternalDocumentModifier', 'aspose.words_foss.model.fields.externaldocumentmodifier', 'ExternalDocumentModifier')
    FieldFakeResultAppender = _lazy_import(globals(), 'FieldFakeResultAppender', 'aspose.words_foss.model.fields.fieldfakeresultappender', 'FieldFakeResultAppender')
    FieldIndexAndTablesUtil = _lazy_import(globals(), 'FieldIndexAndTablesUtil', 'aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil', 'FieldIndexAndTablesUtil')
    FieldRemoverRetainCertainFieldsFilter = _lazy_import(globals(), 'FieldRemoverRetainCertainFieldsFilter', 'aspose.words_foss.model.nodes.manipulation.fieldremoverretaincertainfieldsfilter', 'FieldRemoverRetainCertainFieldsFilter')
    FieldTC = _lazy_import(globals(), 'FieldTC', 'aspose.words_foss.model.fields.fields.indexandtables.fieldtc', 'FieldTC')
    FieldTokenDecoderNodeModifier = _lazy_import(globals(), 'FieldTokenDecoderNodeModifier', 'aspose.words_foss.model.fields.fieldcode.fieldtokendecodernodemodifier', 'FieldTokenDecoderNodeModifier')
    FieldTokenDecoderOptions = _lazy_import(globals(), 'FieldTokenDecoderOptions', 'aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions', 'FieldTokenDecoderOptions')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FieldUpdateActionDoNothing = _lazy_import(globals(), 'FieldUpdateActionDoNothing', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing', 'FieldUpdateActionDoNothing')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    LevelRange = _lazy_import(globals(), 'LevelRange', 'aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange', 'LevelRange')
    NodeCopier = _lazy_import(globals(), 'NodeCopier', 'aspose.words_foss.model.nodes.manipulation.nodecopier', 'NodeCopier')
    RefDocTocEntry = _lazy_import(globals(), 'RefDocTocEntry', 'aspose.words_foss.model.fields.fields.indexandtables.toc.refdoctocentry', 'RefDocTocEntry')
    TocEntryExtractor = _lazy_import(globals(), 'TocEntryExtractor', 'aspose.words_foss.model.fields.fields.indexandtables.toc.tocentryextractor', 'TocEntryExtractor')
    TocEntryNodeModifier = _lazy_import(globals(), 'TocEntryNodeModifier', 'aspose.words_foss.model.fields.fields.indexandtables.toc.tocentrynodemodifier', 'TocEntryNodeModifier')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentry import ITocEntry
    from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentryextractoroptions import ITocEntryExtractorOptions
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange


class FieldToc_partial_part_4:
    def build_toc_entries(self, builder: DocumentBuilder, entries: list[ITocEntry], options: FieldToc.ParsedFieldToc) -> bool:
        # SPEED 17460 Do not use BookmarkCollection in a loop! Collect bookmark names first.
        bookmark_names = self.get_document_bookmark_names()
        bookmark_names.sort()

        result = False
        for entry in entries:
            result = self.build_toc_entry(builder, bookmark_names, entry, options) or result

        return result

    @overload
    def build_toc_entry(self, builder: DocumentBuilder, bookmarkNames: list[str], entry: ITocEntry, options: FieldToc.ParsedFieldToc, /) -> bool: ...

    @overload
    def build_toc_entry(self, entry: ITocEntry, bookmarkRange: NodeRange, refNode: Node, options: ITocEntryExtractorOptions, /) -> None: ...

    def build_toc_entry(self, builder: DocumentBuilder | ITocEntry, bookmarkNames: list[str] | NodeRange, entry: ITocEntry | Node, options: FieldToc.ParsedFieldToc | ITocEntryExtractorOptions, /) -> bool | None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        if isinstance(bookmarkNames, list):
            # Mark entry contents with a hidden bookmark to make PAGEREF fields that are a part of the TOC's result
            # reference them properly.
            bookmark_name = self.get_unique_toc_bookmark_name(bookmarkNames)

            bookmark_range = entry.insert_bookmark(bookmark_name)

            # Failed to insert bookmark (for example, no valid child nodes in the paragraph)?
            if bookmark_range is None:
                return False

            FieldIndexAndTablesUtil.convert_outer_inline_sdt_to_block(self)

            style_identifier = FieldToc.get_style_identifier_for_level(entry.level, options.is_table_of_figures)

            # WORDSNET-18533 Remember and restore field end paragraph break font
            break_run_pr = attrcollectionextension.clone(self.end.parent_paragraph.paragraph_break_run_pr)

            # Set the current paragraph's properties.
            FieldIndexAndTablesUtil.set_up_entry_paragraph(self, builder, style_identifier)
            FieldIndexAndTablesUtil.set_font_for_tab_stop_or_paragraph_break(self.fetch_document(), builder.current_paragraph)

            self.end.parent_paragraph.paragraph_break_run_pr = break_run_pr

            builder.clear_font()

            dummy_ref_node = FieldIndexAndTablesUtil.create_and_insert_dummy_ref_node(builder)
            ref_node = self.insert_hyperlink(entry, dummy_ref_node, builder, bookmark_name)

            self.build_toc_entry(entry, bookmark_range, ref_node, options)

            builder.move_to(ref_node)
            builder.clear_font()

            self.build_entry_page_number(builder, entry, bookmark_name, options)

            dummy_ref_node.remove()

            return True

        toc_entry = builder
        bookmark_range = bookmarkNames
        ref_node = entry

        composite_modifier = CompositeModifier()

        field_tc = None
        ref_doc_toc_entry = toc_entry if isinstance(toc_entry, RefDocTocEntry) else None
        if ref_doc_toc_entry is not None:
            composite_modifier.add_modifier(ExternalDocumentModifier(ref_doc_toc_entry.document, self.document, ImportFormatMode.UseDestinationStyles))
            ref_toc_entry = ref_doc_toc_entry.ref_toc_entry
            field_tc = ref_toc_entry if isinstance(ref_toc_entry, FieldTC) else None

        # WORDSNET-23793 Only un-escape TC argument.
        if field_tc is None:
            field_tc = toc_entry if isinstance(toc_entry, FieldTC) else None
        if field_tc is not None:
            composite_modifier.add_modifier(FieldTokenDecoderNodeModifier(field_tc.text_range, FieldTokenDecoderOptions.All))

        toc_entry_node_modifier = TocEntryNodeModifier(
            self.preserve_tabs,
            self.preserve_line_breaks,
            toc_entry.level,
            options.is_table_of_figures)
        composite_modifier.add_modifier(toc_entry_node_modifier)

        attribute_modifier = self.get_attribute_modifier(toc_entry)
        composite_modifier.add_modifier(attribute_modifier)

        label_range = toc_entry.get_label_range()
        if label_range is not None:
            NodeCopier.copy(label_range, ref_node, composite_modifier)

        composite_listener = CompositeNodeCopierListener()
        composite_listener.add(FieldFakeResultAppender(self, FieldToc.FieldFakeResultNodeModifierAdapter(attribute_modifier)))
        composite_listener.add(CompositeNodeReplacer(NodeType.StructuredDocumentTag, NodeType.SmartTag))
        composite_listener.add(FieldToc.OfficeMathReplacer())

        retain_advance_fields_filter = FieldRemoverRetainCertainFieldsFilter(FieldType.FieldAdvance)

        NodeCopier.copy_without_fields(bookmark_range, ref_node, composite_modifier, composite_listener, retain_advance_fields_filter)

        toc_entry_node_modifier.finalize_entry()

    def parse_options(self) -> ITocEntryExtractorOptions:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        return FieldToc.ParsedFieldToc.try_parse(self)

    def update_core(self) -> FieldUpdateAction:
        self.remove_old_result_bookmarks()

        # The TOC field result is way too complex, so build it right away.
        self.update_context.remove_old_result_safe()

        result = self.update_parsed()
        if result is not None:
            return result

        self.update_context.join_old_result_nodes()

        # WORDSNET-7485 If temporal paragraph was inserted it need to remove it.
        if self._FieldToc__is_extra_para_was_added:
            self.remove_extra_paragraph()

        # Nothing else to do with the field.
        return FieldUpdateActionDoNothing(self)

    def update_parsed(self) -> FieldUpdateAction:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        options = FieldToc.ParsedFieldToc.try_parse(self)
        if options is None:
            return FieldUpdateActionInsertErrorMessage(self, LevelRange.ParsingErrorMessage)

        builder = FieldIndexAndTablesUtil.get_document_builder(self)
        is_extra_para_already_added = not FieldIndexAndTablesUtil.is_first_non_zero_length_child(self)

        # WORDSNET-7485 Parent paragraph of the End node might be simultaneously a TOC entry.
        # In this case ParagraphTocEntry instance which will be built with such paragraph
        # will contain invalid mParagraph reference because of inserting of new paragraphs.
        # We insert temporal paragraph to separate End node and TOC entry.
        if (
            not is_extra_para_already_added
            and self.start.parent_paragraph is not self.end.parent_paragraph
            and TocEntryExtractor.is_paragraph_toc_entry(self.end.parent_paragraph, options)
        ):
            self.insert_extra_paragraph(builder)

        entries = TocEntryExtractor.extract_toc_entries(self.fetch_document(), options)

        if len(entries) == 0:
            return FieldUpdateActionInsertErrorMessage(self, self.get_no_entries_error_message(options))

        # List labels should be actual before field value is constructed.
        self.updater.request_external_action(ExternalActionUpdateListLabels(self.fetch_document()))

        # FOSS

        if not self.build_toc_entries(builder, entries, options):
            return FieldUpdateActionInsertErrorMessage(self, self.get_no_entries_error_message(options))

        return None
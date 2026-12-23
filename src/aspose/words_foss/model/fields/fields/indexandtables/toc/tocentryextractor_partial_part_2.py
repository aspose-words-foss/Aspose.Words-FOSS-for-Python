from __future__ import annotations

from typing import TYPE_CHECKING, overload

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.fields.fields.indexandtables.fieldrd import FieldRD
    from aspose.words_foss.model.fields.fields.indexandtables.fieldtc import FieldTC
    from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentry import ITocEntry
    from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentryextractoroptions import ITocEntryExtractorOptions
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.text.run import Run
    from aspose.words_foss.model.document.visitoraction import VisitorAction


class TocEntryExtractor_partial_part_2:
    def add_paragraph_toc_entries(self, paragraph: Paragraph) -> None:
        if self.is_empty_section_break_paragraph(paragraph):
            return

        # WORDSNET-4929 we should not add items, if there are inside field code
        if self.is_inside_field_code and not paragraph.is_list_item_final:
            return

        # WORDSNET-5091 It seems that Word requires outline level specified explicitly
        # if a TOC entry switch is present.
        options = self._TocEntryExtractor__toc_entry_extractor_options
        is_explicit_level_range_required = (
            options.is_entry_level_range_specified or options.include_toc_entry_fields
        )
        if (
            is_explicit_level_range_required
            and not options.is_heading_level_range_specified
            and not options.are_custom_styles_specified
        ):
            return

        if self.add_toc_entry_from_custom_style(paragraph):
            return

        if self.add_toc_entry_from_outline_level(paragraph):
            return

        if self.add_toc_entries_from_heading_style(paragraph):
            return

        self.add_toc_entries_from_linked_style(paragraph)

    def add_toc_entries_from_linked_style(self, paragraph: Paragraph) -> None:
        from aspose.words_foss.model.fields.fieldtype import FieldType
        from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
        from aspose.words_foss.model.nodes.nodetype import NodeType
        from aspose.words_foss.model.fields.fields.indexandtables.toc.tocentryextractor import TocEntryExtractor

        # WORDSNET-17102 If first runs of a paragraph have HeadingN as a linked style,
        # then they are considered as a TOC entry.

        resolve_heading_style = self.can_use_heading_style()
        resolve_custom_style = self.can_use_custom_style()

        if not resolve_heading_style and not resolve_custom_style:
            return

        if paragraph.get_ancestor(NodeType.StructuredDocumentTag) is not None:
            return

        is_locked = False
        is_bookmark_range_started = self._TocEntryExtractor__is_bookmark_range_started

        node_range = NodeRange(paragraph, paragraph)
        for current_node in node_range:
            node_type = current_node.node_type
            if node_type == NodeType.FieldStart:
                if current_node.field_type == FieldType.FieldTOC:
                    is_locked = True
            elif node_type == NodeType.FieldEnd:
                if current_node.field_type == FieldType.FieldTOC:
                    is_locked = False

            if is_locked:
                continue

            if node_type == NodeType.Run:
                if is_bookmark_range_started and TocEntryExtractor.is_toc_entry_start_candidate(
                    current_node
                ):
                    self.add_toc_entry_from_linked_style(
                        current_node,
                        paragraph,
                        resolve_heading_style,
                        resolve_custom_style,
                    )
                    return
            elif node_type == NodeType.BookmarkStart:
                if not is_bookmark_range_started:
                    is_bookmark_range_started = self.is_bookmark_range_start(current_node) and (
                        TocEntryExtractor.is_bookmark_starts_in_the_beginning_of_paragraph(
                            paragraph, current_node
                        )
                    )
            elif node_type == NodeType.BookmarkEnd:
                # Stop looking for the new entries after range end.
                if self.is_bookmark_range_end(current_node):
                    return
            # Do nothing for the other node types.

    def add_toc_entry_from_linked_style(
        self,
        run: Run,
        paragraph: Paragraph,
        resolveHeadingStyle: bool,
        resolveCustomStyle: bool,
    ) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange import LevelRange
        from aspose.words_foss.model.fields.fields.indexandtables.toc.paragraphtocentryinfo import ParagraphTocEntryInfo

        level = self.get_paragraph_level_from_linked_style(
            run, paragraph, resolveHeadingStyle, resolveCustomStyle
        )
        if not LevelRange.is_level_valid(level):
            return

        last_run_of_toc_entry = self.get_last_run_of_toc_entry(
            run,
            level,
            paragraph,
            resolveHeadingStyle,
            resolveCustomStyle,
        )

        toc_entry_info = ParagraphTocEntryInfo(level, run, last_run_of_toc_entry, True)
        self.add_toc_entry_for_paragraph(run.parent_paragraph, toc_entry_info)

    @overload
    @staticmethod
    def extract_toc_entries(document: Document, fieldToc: ITocEntryExtractorOptions, /) -> list[ITocEntry]: ...

    @overload
    @staticmethod
    def extract_toc_entries(document: Document, extractFromTables: bool, /) -> list[ITocEntry]: ...

    @overload
    @staticmethod
    def extract_toc_entries(self, document: Document, /) -> None: ...

    # One function for the static overloads and the instance one. Called as
    # x.extract_toc_entries(...), `document` is the extractor itself and the Document
    # comes in as `fieldToc`; called as TocEntryExtractor.extract_toc_entries(arg, ...),
    # `document` is the Document.
    def extract_toc_entries(document: Document, fieldToc: ITocEntryExtractorOptions | bool = ..., /) -> list[ITocEntry] | None:
        from aspose.words_foss.model.fields.fields.indexandtables.toc.tocentryextractor import TocEntryExtractor

        if isinstance(document, TocEntryExtractor):
            # The instance overload.
            extractor = document
            # TOC entries cannot reside in header/footer stories.
            for section in fieldToc.sections:
                if not section.body.accept(extractor):
                    # Break if bookmark range is finished.
                    break
            return None

        if isinstance(fieldToc, bool):
            from aspose.words_foss.model.fields.fields.indexandtables.toc.tocentryextractoroptions import TocEntryExtractorOptions

            extract_from_tables = fieldToc
            options = TocEntryExtractorOptions()
            options.skip_tables = not extract_from_tables
            extractor = TocEntryExtractor(options)
            document.update_list_labels()
            extractor.extract_toc_entries(document)
            return extractor._TocEntryExtractor__toc_entries

        extractor = TocEntryExtractor(fieldToc)
        extractor.extract_toc_entries(document)
        return extractor._TocEntryExtractor__toc_entries

    def get_last_run_of_toc_entry(
        self,
        firstRunOfTocEntry: Run,
        level: int,
        paragraph: Paragraph,
        resolveHeadingStyle: bool,
        resolveCustomStyle: bool,
    ) -> Node:
        from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
        from aspose.words_foss.model.nodes.nodetype import NodeType

        if firstRunOfTocEntry is None:
            return None

        last_run_of_toc_entry = firstRunOfTocEntry

        # Look for the last consecutive run with the given style.
        node_range = NodeRange(firstRunOfTocEntry, False, paragraph, True)
        for possible_toc_entry_node in node_range:
            node_type = possible_toc_entry_node.node_type
            if node_type == NodeType.Run:
                possible_toc_entry_run = possible_toc_entry_node
                linked_style_level = self.get_paragraph_level_from_linked_style(
                    possible_toc_entry_run,
                    paragraph,
                    resolveHeadingStyle,
                    resolveCustomStyle,
                )
                if level == linked_style_level:
                    last_run_of_toc_entry = possible_toc_entry_run
                else:
                    # Bail out, TOC entry end is found.
                    break
            elif node_type == NodeType.CommentRangeEnd:
                # Comment range end breaks the TOC entry.
                break
            # For other node types, just skip them.

        return last_run_of_toc_entry

    @staticmethod
    def is_empty_section_break_paragraph(paragraph: Paragraph) -> bool:
        return paragraph.is_section_break_paragraph and (paragraph.runs.count == 0)

    @staticmethod
    def is_paragraph_toc_entry(paragraph: Paragraph, options: ITocEntryExtractorOptions) -> bool:
        from aspose.words_foss.model.fields.fields.indexandtables.toc.tocentryextractor import TocEntryExtractor

        extractor = TocEntryExtractor(options)
        extractor.add_paragraph_toc_entries(paragraph)
        return len(extractor._TocEntryExtractor__toc_entries) > 0

    @staticmethod
    def match_entry_types(x: int, y: int) -> bool:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil

        if x == y:
            return True

        x_is_missing = x == FieldIndexAndTablesUtil.MissingEntryType
        x_is_null = x == FieldIndexAndTablesUtil.NullEntryType
        y_is_missing = y == FieldIndexAndTablesUtil.MissingEntryType
        y_is_null = y == FieldIndexAndTablesUtil.NullEntryType

        if x_is_missing and y_is_null:
            return True

        if x_is_null and y_is_missing:
            return True

        special_entry_type = ord("C")

        x_is_special = x == special_entry_type
        y_is_special = y == special_entry_type

        if x_is_special and (y_is_missing or y_is_null):
            return True

        if y_is_special and (x_is_missing or x_is_null):
            return True

        return False

    def on_field_extracted(self) -> None:
        from aspose.words_foss.model.fields.fieldtype import FieldType

        # WORDSNET-7616, 18083: We have to check that TC/SEQ field belongs to range of TOC's bookmark
        options = self._TocEntryExtractor__toc_entry_extractor_options
        if options.is_bookmark_range_specified and not self._TocEntryExtractor__is_bookmark_range_started:
            return

        current_field_type = self.current_field_type
        if current_field_type == FieldType.FieldTOCEntry:
            self.process_field_tc(self.current_field)
        elif current_field_type == FieldType.FieldSequence:
            self.process_field_seq(self.current_field)
        elif current_field_type == FieldType.FieldRefDoc:
            self.process_field_rd(self.current_field)

    def process_field_rd(self, field: FieldRD) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
        from aspose.words_foss.model.fields.fields.indexandtables.toc.refdoctocentry import RefDocTocEntry
        from aspose.words_foss.model.fields.fields.indexandtables.toc.refdoctocentryextractoroptions import RefDocTocEntryExtractorOptions
        from aspose.words_foss.model.fields.fields.indexandtables.toc.tocentryextractor import TocEntryExtractor

        options = self._TocEntryExtractor__toc_entry_extractor_options
        if not options.include_ref_doc_fields:
            return

        reference_document = FieldIndexAndTablesUtil.open_ref_document(field)
        if reference_document is None:
            return

        entries = TocEntryExtractor.extract_toc_entries(
            reference_document,
            RefDocTocEntryExtractorOptions(options),
        )

        if len(entries) == 0:
            return

        reference_document.update_list_labels()
        provider = TocEntryExtractor.LazyFieldSeqValueEvaluator(reference_document)
        for entry in entries:
            self._TocEntryExtractor__toc_entries.append(
                RefDocTocEntry(entry, reference_document, provider)
            )

    def process_field_tc(self, field: FieldTC) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtc import FieldTC

        options = self._TocEntryExtractor__toc_entry_extractor_options
        if not options.include_toc_entry_fields and not options.is_entry_level_range_specified:
            return

        # TC's level is out of the range specified by the TOC?
        if not options.toc_entry_level_range.is_in_range(field.level):
            return

        # Type identifier present but does not match the one specified by the TOC?
        entry_type = FieldIndexAndTablesUtil.get_toc_entry_type(
            field.field_code_cache, FieldTC.TypeIdentifierSwitch
        )
        if not self.match_entry_types(options.entry_type, entry_type):
            return

        self._TocEntryExtractor__toc_entries.append(field)

    def visit_paragraph_start(self, paragraph: Paragraph) -> VisitorAction:
        from aspose.words_foss.model.document.visitoraction import VisitorAction

        self.add_paragraph_toc_entries(paragraph)
        return VisitorAction.Continue
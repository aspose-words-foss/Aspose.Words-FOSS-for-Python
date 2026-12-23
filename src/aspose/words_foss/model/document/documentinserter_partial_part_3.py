from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.sections.sectionstart import SectionStart
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import sectattr
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.importformatoptions import ImportFormatOptions
    from aspose.words_foss.model.importing.nodeimporter import NodeImporter
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.nodeutil import has_ancestor
    from aspose.words_foss.model.nodes.nodeutil import is_cross_structure_annotation
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.sections.storytype import StoryType
else:
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ImportFormatOptions = _lazy_import(globals(), 'ImportFormatOptions', 'aspose.words_foss.model.document.importformatoptions', 'ImportFormatOptions')
    NodeImporter = _lazy_import(globals(), 'NodeImporter', 'aspose.words_foss.model.importing.nodeimporter', 'NodeImporter')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    has_ancestor = _lazy_import(globals(), 'has_ancestor', 'aspose.words_foss.model.nodes.nodeutil', 'has_ancestor')
    is_cross_structure_annotation = _lazy_import(globals(), 'is_cross_structure_annotation', 'aspose.words_foss.model.nodes.nodeutil', 'is_cross_structure_annotation')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.sections.story import Story


class DocumentInserter_partial_part_3:
    # Part 3 of DocumentInserter. The state of the main class is reached through self.
    # The static field and the constructor of DocumentInserter are imported inside the
    # functions that use them, because the main module imports this one.

    def append_document(self, srcDoc: Document, importFormatMode: ImportFormatMode, options: ImportFormatOptions) -> None:
        # (options != null) ? options : new ImportFormatOptions()
        import_format_options = options if options is not None else ImportFormatOptions()
        is_smart_style_behavior = import_format_options.smart_style_behavior

        # Some tests fail if SmartStyleBehavior is disabled, so always append with it enabled
        # (see analysis of WORDSNET-19275).
        import_format_options.smart_style_behavior = True
        self._DocumentInserter__node_importer = NodeImporter(
            srcDoc, self.dst_doc, importFormatMode, import_format_options)

        self._DocumentInserter__para_before = self.last_dst_paragraph

        # FOSS

        for src_section in self.src_doc.sections:
            imported_section = self._DocumentInserter__node_importer.import_node(
                src_section, True, self._DocumentInserter__info_collector)

            # WORDSNET-28243 Word removes section type of the first appended section.
            # WORDSNET-28336 Implemented a new option that allows to control either to remove section type, or not.
            if src_section.is_first_section and import_format_options.append_document_with_new_page:
                if imported_section.sect_pr.section_start != SectionStart.NewPage:
                    imported_section.sect_pr.remove(sectattr.SectionStart)

            self.pre_insert_formatting()
            self.dst_doc.append_child(imported_section)

        self.post_insert_formatting()

        # Restore SmartStyleBehavior.
        if options is not None:
            options.smart_style_behavior = is_smart_style_behavior

        # WORDSNET-25587 Added importing citations.
        self._DocumentInserter__node_importer.import_citation_sources()

    def can_insert_document(self, document: Document) -> bool:
        if document.sections.count == 1:
            return True

        node_type = self.current_paragraph.parent_node.node_type

        return (node_type != NodeType.Cell
                and node_type != NodeType.Shape
                and node_type != NodeType.HeaderFooter
                and node_type != NodeType.Footnote
                and node_type != NodeType.Comment)

    # One def serves both overloads, so it is a plain function and not a @staticmethod:
    # x.insert_document(srcDoc, mode, options) binds x to builder, and
    # DocumentInserter.insert_document(builder, srcDoc, mode, options) is the static form.
    @overload
    def insert_document(builder: DocumentBuilder, srcDoc: Document, importFormatMode: ImportFormatMode, options: ImportFormatOptions, /) -> Node: ...
    @overload
    def insert_document(self, srcDoc: Document, importFormatMode: ImportFormatMode, options: ImportFormatOptions, /) -> Node: ...
    def insert_document(builder: DocumentBuilder | Document, srcDoc: Document | ImportFormatMode, importFormatMode: ImportFormatMode | ImportFormatOptions, options: ImportFormatOptions = ..., /) -> Node:
        if isinstance(builder, DocumentInserter_partial_part_3):
            # Instance form: builder is the DocumentInserter.
            inserter = builder

            if not inserter.can_insert_document(srcDoc):
                raise InvalidOperationException("You cannot insert document with this content into this location.")

            inserter._DocumentInserter__node_importer = NodeImporter(
                srcDoc, inserter.dst_doc, importFormatMode, options)

            # Word inserts document into inline level SDT in a very special way.
            current_node = inserter.current_node
            if current_node is not None and current_node.parent_node.node_level == NodeLevel.Inline:
                return inserter.insert_into_inline_level_sdt()
            return inserter.insert_into_block_level_node()

        # Static form: builder is the DocumentBuilder.
        from aspose.words_foss.model.document.documentinserter import DocumentInserter

        document_inserter = DocumentInserter(builder)
        return document_inserter.insert_document(srcDoc, importFormatMode, options)

    def insert_into_block_level_node(self) -> Node:
        dst_section = self.current_paragraph.parent_section
        info_collector = self._DocumentInserter__info_collector

        # WORDSNET-14073 Word has special logic when inserting into the last empty section.
        # Note, we must calculate it here while destination document is not yet modified.
        is_dst_section_empty_and_last = dst_section.is_last_section and self.is_empty(dst_section)

        parent_sdt = self.current_paragraph.get_ancestor(NodeType.StructuredDocumentTag)
        has_plain_sdt_ancestor = (parent_sdt is not None
                                  and has_ancestor(parent_sdt, NodeType.StructuredDocumentTag)
                                  and parent_sdt.sdt_type == SdtType.PlainText)

        # Split current destination paragraph to insert source document between split parts.
        self._DocumentInserter__para_after = self.current_paragraph
        self._DocumentInserter__para_before = self.split_current_paragraph()

        for node in self.src_doc.sections:
            imported_section = self._DocumentInserter__node_importer.import_node(
                node, True, info_collector)
            self.pre_insert_formatting()

            # When inserting into the nested SDT, Word ignores section breaks and inserts all the content
            # the way as if it is entirely resides in a single section (see Test13652NestedSdt()).
            if info_collector.is_last_section or has_plain_sdt_ancestor:
                # The last inserting section should be merged with destination section, so that there will
                # be only one single merged section produced from those two sections.
                if (is_dst_section_empty_and_last
                        and self._DocumentInserter__para_after.parent_story.story_type == StoryType.MainText):
                    # Insert LAST source section into a Body of LAST EMPTY destination section.
                    self.replace_with_imported_section(imported_section, dst_section)
                else:
                    # Leave destination section and merge content of imported section into it.
                    self._DocumentInserter__para_after.insert_previous(imported_section.body.first_child, None)
            else:
                # If the source document has multiple sections, all source sections except the
                # very last one are inserted 'as is'.
                self.dst_doc.insert_before(imported_section, dst_section)

                # If this is the first inserting section, merge content before the split destination
                # paragraph into the inserted section (up to inclusive 'paraBefore').
                if info_collector.is_first_section:
                    # WORDSNET-13652 If we insert document with multiple sections into SDT,
                    # then we need to convert destination SDT to ranged one.
                    if parent_sdt is not None:
                        StructuredDocumentTag.convert_outer_sdts_to_ranges(parent_sdt)

                    # WORDSNET-23180 Word preserves SectionBreak of the destination section when importing first section.
                    if imported_section.page_setup.section_start != dst_section.page_setup.section_start:
                        imported_section.sect_pr.section_start = dst_section.sect_pr.section_start

                    para_before = self._DocumentInserter__para_before
                    imported_section.body.insert_before(
                        para_before.parent_node.first_child,
                        para_before.next_node,
                        imported_section.body.first_child)

        first_imported_node = self._DocumentInserter__para_before.next_non_annotation_sibling
        self.post_insert_formatting()

        # WORDSNET-25587 Added importing citations.
        self._DocumentInserter__node_importer.import_citation_sources()

        return first_imported_node

    @overload
    @staticmethod
    def is_empty(section: Section, /) -> bool: ...
    @overload
    @staticmethod
    def is_empty(story: Story, /) -> bool: ...
    @staticmethod
    def is_empty(section: Section | Story, /) -> bool:
        if isinstance(section, Section):
            if not DocumentInserter_partial_part_3.is_empty(section.body):
                return False

            # Word ignores Headers and Footers of the last section of a multi-section documents.
            if section.is_last_section and not section.is_first_section:
                return True

            for node in section.headers_footers:
                if not DocumentInserter_partial_part_3.is_empty(node):
                    return False

            return True

        story = section
        node = story.first_child
        while node is not None:
            if node.node_type == NodeType.Paragraph:
                para = node
                if not para.is_empty_or_contains_only_cross_annotation:
                    return False

                if story.story_type == StoryType.MainText:
                    return para.is_end_of_section
                return para.is_end_of_header_footer

            if not is_cross_structure_annotation(node):
                return False

            node = node.next_node

        return True

    def replace_with_imported_section(self, importedSection: Section, dstSection: Section) -> None:
        from aspose.words_foss.model.document.documentinserter import DocumentInserter

        self.dst_doc.append_child(importedSection)

        # Some formatting should be preserved from the destination section.
        for key in DocumentInserter._DocumentInserter__non_replacing_attrs:
            # WORDSNET-23180 We shall not change SectionBreak if there is only one section.
            if key == sectattr.SectionStart and self.src_doc.sections.count > 1:
                continue
            dstSection.sect_pr.move_to(importedSection.sect_pr, key)

        # Preserve paraAfter and paraBefore around inserted content (they are actually the paragraph
        # that we are split to insert source content).
        importedSection.body.append_child(self._DocumentInserter__para_after)
        if self._DocumentInserter__info_collector.is_first_section:
            importedSection.body.prepend_child(self._DocumentInserter__para_before)

        dstSection.remove()
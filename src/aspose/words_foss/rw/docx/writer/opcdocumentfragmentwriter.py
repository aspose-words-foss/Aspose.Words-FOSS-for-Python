from __future__ import annotations

from typing import overload

from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.idocumentfragmentwriter import IDocumentFragmentWriter
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmarkcache import BookmarkCache
    from aspose.words_foss.model.document.cleanupoptions import CleanupOptions
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import StreamReader
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.importing.nodeimporter import NodeImporter
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
    from aspose.words_foss.model.validation.runprvalidator import RunPrValidator
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart
    from aspose.words_foss.model.markup.sdt.xmlmappingcontext import XmlMappingContext
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting import sectattr
else:
    BookmarkCache = _lazy_import(globals(), 'BookmarkCache', 'aspose.words_foss.model.bookmarks.bookmarkcache', 'BookmarkCache')
    CleanupOptions = _lazy_import(globals(), 'CleanupOptions', 'aspose.words_foss.model.document.cleanupoptions', 'CleanupOptions')
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    NodeImporter = _lazy_import(globals(), 'NodeImporter', 'aspose.words_foss.model.importing.nodeimporter', 'NodeImporter')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    OoxmlSaveOptions = _lazy_import(globals(), 'OoxmlSaveOptions', 'aspose.words_foss.model.saving.ooxmlsaveoptions', 'OoxmlSaveOptions')
    RunPrValidator = _lazy_import(globals(), 'RunPrValidator', 'aspose.words_foss.model.validation.runprvalidator', 'RunPrValidator')
    XmlMappingContext = _lazy_import(globals(), 'XmlMappingContext', 'aspose.words_foss.model.markup.sdt.xmlmappingcontext', 'XmlMappingContext')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')


class OpcDocumentFragmentWriter(IDocumentFragmentWriter):
    __test_mode: bool = False

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, writeMinimalDocument: bool, /) -> None: ...
    @overload
    def __init__(self, saveOptions: OoxmlSaveOptions, /) -> None: ...
    def __init__(self, writeMinimalDocument: bool | OoxmlSaveOptions = ..., /) -> None:
        if isinstance(writeMinimalDocument, OoxmlSaveOptions):
            save_options = writeMinimalDocument
            write_minimal_document = False
        else:
            save_options = OoxmlSaveOptions(SaveFormat.FlatOpc)
            if writeMinimalDocument is ...:
                write_minimal_document = False
            else:
                write_minimal_document = bool(writeMinimalDocument)
        self.__save_options: OoxmlSaveOptions = save_options
        self.__write_minimal_document: bool = write_minimal_document
        if OpcDocumentFragmentWriter.__test_mode:
            self.__save_options.set_test_mode()

    @staticmethod
    def copy_body_children(from_: Node, to: Node, importer: NodeImporter, dstSect: Section) -> None:
        node_to_import = from_
        while node_to_import is not None and node_to_import is not to:
            imported_node = importer.import_node(node_to_import, True)
            dstSect.body.append_child(imported_node)
            node_to_import = node_to_import.next_sibling

    @staticmethod
    def copy_section(srcSect: Section, importer: NodeImporter, rangeStart: StructuredDocumentTagRangeStart) -> None:
        dst_doc = importer.context.dst_doc
        is_first_section = rangeStart.parent_node.parent_section is srcSect
        is_last_section = rangeStart.range_end.parent_node.parent_section is srcSect

        if is_last_section:
            imported_sect = dst_doc.last_section
        else:
            imported_sect = importer.import_node(srcSect, not is_first_section)
            dst_doc.insert_before(imported_sect, dst_doc.last_section)

        if not is_last_section and not is_first_section:
            return

        # Copy headers/footers.
        for header_footer in srcSect.get_child_nodes(NodeType.HeaderFooter, False):
            imported_header_footer = importer.import_node(header_footer, True)
            imported_sect.append_child(imported_header_footer)

        # Copy body content.
        imported_node = importer.import_node(srcSect.body, False)
        imported_sect.append_child(imported_node)

        OpcDocumentFragmentWriter.copy_body_children(
            rangeStart.next_sibling if is_first_section else srcSect.body.first_child,
            rangeStart.range_end,
            importer,
            imported_sect,
        )

    def document_to_string(self, doc: Document) -> str:
        with MemoryStream() as ms:
            with StreamReader(ms) as sr:
                doc.save(ms, self.__save_options)

                ms.position = 0
                return sr.read_to_end()

    @staticmethod
    def fix_missing_bookmarks_starts(node: Node, dstDoc: Document, importer: NodeImporter) -> None:
        # Skip for a while cases for row and cell level SDTs. For example, currently logic does not insert bookmarks
        # from cell level. See Test23887CellLevel for details.
        if not node.is_composite or (node.node_level != NodeLevel.Block and node.node_level != NodeLevel.Inline):
            return

        dst_bookmark_cache = None
        src_bookmark_cache = None

        try:
            dst_bookmark_cache = BookmarkCache(dstDoc)
            src_bookmark_cache = BookmarkCache(node.document)
            # Looks like the Word flushes "starts" to the begging of the first paragraph.
            dst_bookmark_parent = dstDoc.get_child(NodeType.Paragraph, 0, True)
            if dst_bookmark_parent is None:
                return

            for end in node.get_child_nodes(NodeType.BookmarkEnd, True):
                src_bookmark = src_bookmark_cache[end.name]
                if src_bookmark is None:  # i.e. "start" not found in the source.
                    continue

                dst_bookmark = dst_bookmark_cache[src_bookmark.name]
                if dst_bookmark is not None:  # i.e. current bookmark has "start" and "end".
                    continue

                # "end" should be imported from the source and there is not a "start" in the destination.
                # At the same time the source contains "start". So, import and append "start" to the
                # destination as the Word does.
                dst_start = importer.import_node(src_bookmark.bookmark_start, False)
                dst_bookmark_parent.prepend_child(dst_start)

                # I.e. start + end here must exist.
                dst_bookmark = dst_bookmark_cache[dst_start.name]

                # Looks like the Word resets this bookmark property.
                dst_bookmark.bookmark_end.displaced_by = DisplacedByType.Unspecified
                dst_bookmark.bookmark_start.displaced_by = DisplacedByType.Unspecified
        finally:
            # Release resources and unsubscribe from events.
            if dst_bookmark_cache is not None:
                dst_bookmark_cache.clear()

            if src_bookmark_cache is not None:
                src_bookmark_cache.clear()

    def import_node_content(self, node: Node, dstDoc: Document) -> None:
        src_doc = node.document
        src_doc = src_doc if isinstance(src_doc, Document) else None
        importer = NodeImporter(src_doc, dstDoc, ImportFormatMode.UseDestinationStyles)

        node_type = node.node_type
        if node_type == NodeType.StructuredDocumentTag:
            self.import_sdt(node, importer)
        elif node_type == NodeType.StructuredDocumentTagRangeStart:
            self.import_sdt_range(node, importer)
        # Skip other nodes for a while and return just empty document.

        # WORDSNET-23887 The Word inserts start of bookmarks to the result when bookmarks in the destination are inconsistent.
        self.fix_missing_bookmarks_starts(node, dstDoc, importer)

    def import_sdt(self, sdt: StructuredDocumentTag, importer: NodeImporter) -> None:
        if not sdt.has_child_nodes:
            return

        dst_doc = importer.context.dst_doc
        dst_doc = dst_doc if isinstance(dst_doc, Document) else None

        dst_sdt = importer.import_node(sdt, True)
        src_sect = sdt.get_ancestor(NodeType.Section)
        if src_sect is not None:
            dst_sect = importer.import_node(src_sect, False)
            dst_doc.sections.add(dst_sect)

        builder = DocumentBuilder(dst_doc)
        builder.move_to_document_end()

        level = dst_sdt.level
        if level == MarkupLevel.Block:
            self.insert_block_level_sdt(builder, dst_sdt)
        elif level == MarkupLevel.Inline:
            self.insert_inline_level_sdt(builder, dst_sdt)
        elif level == MarkupLevel.Cell:
            self.insert_cell_level_sdt(builder, importer, sdt, dst_sdt)
        elif level == MarkupLevel.Row:
            self.insert_row_level_sdt(builder, importer, sdt, dst_sdt)
        else:
            raise InvalidOperationException("Unexpected SDT level.")

    def import_sdt_range(self, rangeStart: StructuredDocumentTagRangeStart, importer: NodeImporter) -> None:

        if rangeStart.parent_node is None:
            raise InvalidOperationException("Structured document tag range start is not descendant of a document.")

        range_end = rangeStart.range_end
        if range_end is None:
            raise InvalidOperationException("Structured document tag range end was not found in the document.")

        dst_doc = importer.context.dst_doc
        dst_doc = dst_doc if isinstance(dst_doc, Document) else None

        end_section = range_end.parent_node.parent_section if range_end.parent_node is not None else None
        start_section = rangeStart.parent_node.parent_section if rangeStart.parent_node is not None else None

        cur_sect = start_section
        while cur_sect is not end_section.next_sibling and cur_sect is not None:
            if cur_sect is start_section:
                dst_doc.ensure_minimum()
                dst_doc.first_section.body.remove()

            self.copy_section(cur_sect, importer, rangeStart)
            cur_sect = cur_sect.next_sibling

    def insert_block_level_sdt(self, builder: DocumentBuilder, dstSdt: StructuredDocumentTag) -> None:
        builder.current_story.append_child(dstSdt)
        builder.current_paragraph.remove()

        is_update_xml_mapping = (
            self.__save_options.update_xml_mapping
            and dstSdt.xml_mapping.checksum_not_equal(XmlMappingContext())
        )

        dstSdt.remove_self_only(is_update_xml_mapping)

    @staticmethod
    def insert_cell_level_sdt(builder: DocumentBuilder, importer: NodeImporter, sourceSdt: StructuredDocumentTag, dstSdt: StructuredDocumentTag) -> None:
        # Skip SDT updating for this level. Looks like cell level SDT can not be mapped to the XML.
        # Skip updating of nested SDT's for a while.

        # Word moves cell content to the story when SDT contains only one cell.
        first_cell = dstSdt.get_child(NodeType.Cell, 0, True)
        if first_cell is first_cell.parent_node.last_child:
            # WORDSNET-23220 Iterate through nodes in reverse order.
            cell_child = first_cell.last_child
            while cell_child is not None:
                builder.current_story.prepend_child(cell_child)
                cell_child = first_cell.last_child

            builder.current_paragraph.remove()
        else:
            # Import parent row and table.
            src_row = sourceSdt.parent_node
            dst_row = importer.import_node(sourceSdt.parent_node, False)

            dst_tbl = importer.import_node(src_row.parent_table, False)
            dst_tbl.append_child(dst_row)

            # Import SDT cells and append these cells to the destination table.
            child_cell = dstSdt.last_child
            while child_cell is not None:
                dst_row.prepend_child(child_cell)
                child_cell = dstSdt.last_child

            builder.current_story.prepend_child(dst_tbl)

    def insert_inline_level_sdt(self, builder: DocumentBuilder, dstSdt: StructuredDocumentTag) -> None:
        builder.insert_node(dstSdt)

        is_update_xml_mapping = (
            self.__save_options.update_xml_mapping
            and dstSdt.xml_mapping.checksum_not_equal(XmlMappingContext())
        )

        dstSdt.remove_self_only(is_update_xml_mapping)

    @staticmethod
    def insert_row_level_sdt(builder: DocumentBuilder, importer: NodeImporter, sourceSdt: StructuredDocumentTag, dstSdt: StructuredDocumentTag) -> None:
        # Skip SDT updating for this level. Looks like row level SDT can not be mapped to the XML.
        src_tbl = sourceSdt.get_ancestor(NodeType.Table)
        dst_tbl = importer.import_node(src_tbl, False)

        child_row = dstSdt.last_child
        while child_row is not None:
            dst_tbl.prepend_child(child_row)
            child_row = dstSdt.last_child

        # Already there is paragraph in the end of the document. Insert content before the paragraph.
        builder.current_story.prepend_child(dst_tbl)

    @staticmethod
    def remove_rsids(doc: Document) -> None:
        for section in doc.sections:
            for para in section.body.paragraphs:
                for run in para.runs:
                    run.run_pr.remove(fontattr.RsidR)
                    run.run_pr.remove(fontattr.RsidRPr)

                para.para_pr.remove(paraattr.RsidP)

                para.paragraph_break_run_pr.remove(fontattr.RsidR)
                para.paragraph_break_run_pr.remove(fontattr.RsidRPr)

            section.sect_pr.remove(sectattr.Rsid)

    def save_to_string(self, node: Node) -> str:

        src_doc = node.document
        src_doc = src_doc if isinstance(src_doc, Document) else None
        # Skip nodes from glossary for a while.
        # It is necessary to take in attention 3 documents in some way and prepare the result.
        insert_content = src_doc is not None

        # Attempt use the main document for nodes in glossary causes heavy cloning operation in some
        # cases, for example "TestJira7611.docx". For the "TestJira7611.docx" iterations through all SDT
        # in the glossary may take few hours. And some attempts failed with out of memory exception.
        # So, decided to use just a blank document for a while.
        dst_doc = src_doc.document.clone(False) if insert_content else Document()

        if insert_content:
            self.import_node_content(node, dst_doc)

        dst_doc.warning_callback = None
        dst_doc.built_in_document_properties.clear()
        # WORDSNET-23347 At this point all SDTs are updated
        # and we can remove corresponding CustomXmlParts to mimic Word.
        dst_doc.custom_xml_parts.clear()

        if self.__write_minimal_document:
            cleanup_options = CleanupOptions()
            cleanup_options.unused_builtin_styles = True
            dst_doc.cleanup(cleanup_options)
            dst_doc.doc_pr.Rsids.clear()
            # WORDSNET-28539 Remove the document protection in WriteMinimalDocument mode.
            dst_doc.doc_pr.DocumentProtection.unprotect()
            dst_doc.set_theme_internal(None)

            run_pr_collector = RunPrValidator()
            used_fonts = HashSetGeneric[str]()
            run_pr_collector.execute(dst_doc, used_fonts)
            dst_doc.font_infos.update_to_used_fonts(used_fonts)

            dst_doc.variables.clear()
            dst_doc.join_runs_with_same_formatting()
            self.remove_rsids(dst_doc)

            self.__save_options.set_built_in_theme_if_null = False
            self.__save_options.write_latent_styles = False

        # WORDSNET-27447 Remove macros when save WordOpenXML content.
        dst_doc.remove_macros()

        return self.document_to_string(dst_doc)

    @staticmethod
    def set_test_mode() -> None:
        OpcDocumentFragmentWriter.__test_mode = True
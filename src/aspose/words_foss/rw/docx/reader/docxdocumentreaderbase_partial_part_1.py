from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.fields.externaldocumentmodifier import ExternalDocumentModifier
    from aspose.words_foss.model.sections.headerfootercollection import HeaderFooterCollection
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
    from aspose.words_foss.model.nodes.manipulation.nodecopieroptions import NodeCopierOptions
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.text.parapr import ParaPr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    ExternalDocumentModifier = _lazy_import(globals(), 'ExternalDocumentModifier', 'aspose.words_foss.model.fields.externaldocumentmodifier', 'ExternalDocumentModifier')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    NodeCopier = _lazy_import(globals(), 'NodeCopier', 'aspose.words_foss.model.nodes.manipulation.nodecopier', 'NodeCopier')
    NodeCopierOptions = _lazy_import(globals(), 'NodeCopierOptions', 'aspose.words_foss.model.nodes.manipulation.nodecopieroptions', 'NodeCopierOptions')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')


class DocxDocumentReaderBase_partial_part_1:
    """Part 1 of DocxDocumentReaderBase: a mixin that DocxDocumentReaderBase inherits."""

    @staticmethod
    def append_prepend_headers_footers(headersFooters: HeaderFooterCollection, dstSection: Section, nodeImporter: 'NodeImporter', addToEnd: bool) -> None:
        for header_footer in headersFooters:
            source_header_footer = nodeImporter.import_node(header_footer, True)

            # Get specific HeaderFooter of current section.
            destination_header_footer = dstSection.headers_footers[header_footer.header_footer_type]

            # If header/footer of specific type exists in current section of destination document,
            # then just append/prepend the content of source header/footer to it. Else add whole source header/footer.
            if destination_header_footer is not None:
                if addToEnd:
                    # Append empty paragraph - mimic MS Word behavior.
                    destination_header_footer.append_paragraph("")
                    nodeImporter.import_and_append_children(header_footer, destination_header_footer)
                else:
                    # Prepend empty paragraph - mimic MS Word behavior.
                    destination_header_footer.prepend_child(Paragraph(destination_header_footer.document))

                    while source_header_footer.has_child_nodes:
                        destination_header_footer.prepend_child(source_header_footer.last_child)
            else:
                dstSection.headers_footers.add(source_header_footer)

    @staticmethod
    def copy_alt_chunk_content(altChunkDocument: Document, referenceContainer: CompositeNode, importFormatMode: ImportFormatMode) -> None:
        # WORDSNET-28630 Ensure minimum altChunk document.
        altChunkDocument.ensure_minimum()

        # WORDSNET-16262 Validate current content of the last section body before insertion to avoid exception.
        last_sect_body = altChunkDocument.last_section.body
        last_sect_body.ensure_minimum()

        source_range = NodeRange(altChunkDocument.first_section.body.first_child, last_sect_body.last_child)

        modifier = ExternalDocumentModifier(altChunkDocument, referenceContainer.document, importFormatMode)
        NodeCopier.copy(source_range, referenceContainer, modifier, None, NodeCopierOptions.None_)

    @staticmethod
    def copy_inline_alt_chunk_content(altChunkDocument: Document, referenceContainer: CompositeNode, referenceNode: Node) -> None:
        previous_sibling = referenceContainer.previous_non_annotation_sibling

        # Try to get paragraph which contains altChunk.
        paragraph_with_alt_chunk = previous_sibling if isinstance(previous_sibling, Paragraph) else None

        # Try to get SDT which contains altChunk.
        sdt_with_alt_chunk = previous_sibling if isinstance(previous_sibling, StructuredDocumentTag) else None

        # Mimic MS Word behavior, use destination styles upon copying inline AltChunkContent.
        DocxDocumentReaderBase_partial_part_1.copy_alt_chunk_content(altChunkDocument, referenceContainer, ImportFormatMode.UseDestinationStyles)

        if paragraph_with_alt_chunk is not None:
            # Get first paragraph inserted from altChunk.
            first_alt_chunk_paragraph = paragraph_with_alt_chunk.next_non_annotation_sibling
            if not isinstance(first_alt_chunk_paragraph, Paragraph):
                first_alt_chunk_paragraph = None

            # WORDSNET-18893 Preserve frame attrs from paragraph with altChunk.
            if first_alt_chunk_paragraph is not None:
                DocxDocumentReaderBase_partial_part_1.mirror_frame_attrs(paragraph_with_alt_chunk, first_alt_chunk_paragraph)

            # We have to clear this paragraph formatting, because it will be inherited from
            # the first AltChunk paragraph.
            paragraph_with_alt_chunk.paragraph_format.clear_formatting()

            if first_alt_chunk_paragraph is not None:
                # WORDSNET-10134 Preserve ParaPr from the first AltChunk paragraph.
                paragraph_with_alt_chunk.para_pr = attrcollectionextension.clone(first_alt_chunk_paragraph.para_pr)
                paragraph_with_alt_chunk.paragraph_break_run_pr = attrcollectionextension.clone(first_alt_chunk_paragraph.paragraph_break_run_pr)

                while first_alt_chunk_paragraph.has_child_nodes:
                    paragraph_with_alt_chunk.insert_after(first_alt_chunk_paragraph.last_child, referenceNode)

                # Move annotations between the paragraphs into the left one.
                paragraph_with_alt_chunk.insert_after(paragraph_with_alt_chunk.next_sibling, first_alt_chunk_paragraph, referenceNode)

                first_alt_chunk_paragraph.remove()

        if sdt_with_alt_chunk is not None:
            # Get first paragraph inserted from altChunk.
            sdt_paragraph = sdt_with_alt_chunk.parent_node.next_non_annotation_sibling
            if not isinstance(sdt_paragraph, Paragraph):
                sdt_paragraph = None

            if sdt_paragraph is not None:
                while sdt_paragraph.has_child_nodes:
                    sdt_with_alt_chunk.insert_after(sdt_paragraph.last_child, referenceNode)

                # Move annotations between the paragraphs into the left one.
                sdt_with_alt_chunk.insert_after(sdt_with_alt_chunk.parent_node.next_sibling, sdt_paragraph, referenceNode)

                # WORDSNET-19346 Copy the style of the first altChunk para to the parent sdt para.
                sdt_parent_para = sdt_with_alt_chunk.parent_node
                if not isinstance(sdt_parent_para, Paragraph):
                    sdt_parent_para = None

                # WORDSNET-24805 Resiliency, do not assign wrong type style.
                if sdt_parent_para is not None and sdt_paragraph.paragraph_style.type_ == StyleType.Paragraph:
                    sdt_parent_para.paragraph_format.style = sdt_paragraph.paragraph_style

                sdt_paragraph.remove()

    def map_para_id(self, paraId: int, para: Paragraph) -> None:

        is_in_comment = para.get_ancestor(NodeType.Comment) is not None

        if is_in_comment:
            paraId = self.para_to_comment_mapper.map_para_id_and_resolve_duplicate_if_needed(paraId)

        para.para_id = paraId

        if is_in_comment:
            self.para_to_comment_mapper.map_para_id_and_paragraph(paraId, para)

    @staticmethod
    def mirror_frame_attrs(srcPara: Paragraph, dstPara: Paragraph) -> None:
        srcPara.para_pr.mirror_to(dstPara.para_pr, *ParaPr.FloatingAttrs)
        if srcPara.para_pr.contains_any_key(*ParaPr.FloatingAttrs):
            srcPara.para_pr.mirror_to(dstPara.para_pr, *ParaPr.BorderAttrs)

    @staticmethod
    def post_process_headers_footers(altChunkDocument: Document, referenceContainer: CompositeNode, importFormatMode: ImportFormatMode) -> None:
        from aspose.words_foss.model.importing.nodeimporter import NodeImporter

        last_inserted_section = referenceContainer.get_ancestor(NodeType.Section)
        src_to_dst_importer = NodeImporter(altChunkDocument, referenceContainer.document, importFormatMode)
        DocxDocumentReaderBase_partial_part_1.append_prepend_headers_footers(altChunkDocument.last_section.headers_footers, last_inserted_section, src_to_dst_importer, True)

    @staticmethod
    def resolve_headers_footers(altChunkDocument: Document, referenceContainer: CompositeNode, importFormatMode: ImportFormatMode) -> None:
        from aspose.words_foss.model.importing.nodeimporter import NodeImporter

        src_to_dst_importer = NodeImporter(altChunkDocument, referenceContainer.document, importFormatMode)

        dst_section = referenceContainer.get_ancestor(NodeType.Section)

        # Copy header/footer from the first section of source document to destination document if headers/footers exist.
        if altChunkDocument.first_section.headers_footers.count > 0:
            DocxDocumentReaderBase_partial_part_1.append_prepend_headers_footers(altChunkDocument.first_section.headers_footers, dst_section, src_to_dst_importer, True)

        # If AltChunk document contains more then one section and there is section after the current section
        # in destination document, we need to copy headers/footers from the next section
        # of destination document to all (except first) sections of source document. (Mimic MS Word behavior)
        if altChunkDocument.sections.count > 1 and dst_section.next_sibling is not None:
            dst_to_src_importer = NodeImporter(referenceContainer.document, altChunkDocument, importFormatMode)

            # Section that follows the destination section.
            next_section = dst_section.next_sibling

            for section in altChunkDocument.sections:
                if section.is_first_section or section.is_last_child:
                    continue

                DocxDocumentReaderBase_partial_part_1.append_prepend_headers_footers(next_section.headers_footers, section, dst_to_src_importer, False)
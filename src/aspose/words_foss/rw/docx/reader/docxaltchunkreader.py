from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.rw.docx.docxaltchunk import DocxAltChunk
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentctormode import DocumentCtorMode
    from aspose.words_foss.rw.factories.fileformatdetector import FileFormatDetector
    from aspose.words_foss.model.loading.htmlloadoptions import HtmlLoadOptions
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.tables.tablestyleoptions import TableStyleOptions
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.formatting import tableattr
else:
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    DocxAltChunk = _lazy_import(globals(), 'DocxAltChunk', 'aspose.words_foss.rw.docx.docxaltchunk', 'DocxAltChunk')
    DocumentCtorMode = _lazy_import(globals(), 'DocumentCtorMode', 'aspose.words_foss.model.document.documentctormode', 'DocumentCtorMode')
    FileFormatDetector = _lazy_import(globals(), 'FileFormatDetector', 'aspose.words_foss.rw.factories.fileformatdetector', 'FileFormatDetector')
    HtmlLoadOptions = _lazy_import(globals(), 'HtmlLoadOptions', 'aspose.words_foss.model.loading.htmlloadoptions', 'HtmlLoadOptions')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    TableStyleOptions = _lazy_import(globals(), 'TableStyleOptions', 'aspose.words_foss.model.tables.tablestyleoptions', 'TableStyleOptions')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')


def add_alt_chunk(reader: DocxDocumentReaderBase, altChunkId: str, importFormatMode: ImportFormatMode) -> None:
    target = reader.get_relationship_target(altChunkId)

    image_part = reader.get_part_by_name(target)
    if image_part is None:
        return

    alt_chunk_data = image_part.get_as_memory_stream().to_array()

    # Detect load format of altChunk content. If load format unknown just ignore.
    detector = FileFormatDetector()
    info = detector.detect(MemoryStream(alt_chunk_data))
    if info.load_format == LoadFormat.Unknown:
        return

    # Reset loading callback which used for the main document.
    # Don't want to affect main document progress while "AltChunk" loading.
    lo = reader.load_options.clone()
    lo.progress_callback = None

    # Get AltChunk document.
    alt_chunk_document = load_alt_chunk_document(alt_chunk_data, info.load_format, reader, lo, importFormatMode)

    if alt_chunk_document.original_load_format == LoadFormat.Rtf:
        # WORDSNET-28163 Handle RTF altchunk tables.
        # AM. Don't really know if it is a good place for this code, maybe we need to add internal load options
        # to handle this case directly in RTF reader.
        altchunk_version = alt_chunk_document.compatibility_options.msw_version
        target_version = reader.document.fetch_document().compatibility_options.msw_version

        if (altchunk_version == MsWordVersionCore.Unspecified) and (target_version >= MsWordVersionCore.Word2013):
            handle_rtf_tables(alt_chunk_document)

    container_node_type = NodeType.Paragraph

    reference_node = reader.cur_container.last_child

    # WORDSNET-13130 Page break position is changed after re-saving Docx.
    # Flash a run with a page break into the first paragraph of altChunk document. If the first node in body
    # is not a paragraph, create a new paragraph with a page break and insert it into main document.
    flush_run(alt_chunk_document, reader)

    # If CurContainer is Paragraph, altChunk is inserted on inline level and must be processed in special way.
    is_inline = reader.cur_container.node_type == NodeType.Paragraph

    # WORDSNET-11945 If CurContainer is StructuredDocumentTag placed on an inline level,
    # i.e. inside a paragraph. This means that it can host only inline content inside.
    if reader.cur_container.node_type == NodeType.StructuredDocumentTag:
        container_node_type = NodeType.StructuredDocumentTag

        structured_document_tag = reader.cur_container
        is_inline = structured_document_tag.parent_node.node_type == NodeType.Paragraph

    cur_container = reader.cur_container

    # If it is inline altChunk, we should close current paragraph/SDT and reopen it after altChunk referenceContainer.
    if is_inline:
        reader.pop_container(container_node_type)

    # Create, add and push paragraph or SDT container to insert an altChunk content before it.
    if container_node_type == NodeType.StructuredDocumentTag:
        reference_container = StructuredDocumentTag(reader.document, MarkupLevel.Inline)
    else:
        reference_container = Paragraph(reader.document)

    reader.add_and_push_container(reference_container)
    # WORDSNET-16659 Flush SDT to the "altchunk" reference node to preserve SDT content.
    # Note: Reference node will be removed after markup will be resolved.
    if reference_container.node_type == NodeType.Paragraph:
        reader.flush_pending_markup(reference_container)
        # WORDSNET-17050 Update node, which represents end of the SDT markup.
        reader.xml_reader.possible_sdt_end = reference_container

    # Reopen container if altChunk is on inline level.
    if is_inline:
        reader.pop_container(container_node_type)
        reader.add_and_push_container(cur_container.clone(False))

    # Pop altChunk referenceParagraph if altChunk is on block level.
    if not is_inline:
        reader.pop_container(container_node_type)

    alt_chunk = DocxAltChunk(reference_container, reference_node, alt_chunk_document, importFormatMode, is_inline)

    # Add AltChunk object to AltChunk collection.
    reader.add_alt_chunk(alt_chunk)


def copy_html_blocks(source: DocumentBase, destination: DocumentBase) -> None:
    destination.html_block_collection.add(source.html_block_collection)


def flush_run(altChunkDoc: Document, reader: NrxDocumentReaderBase) -> None:
    if reader.xml_reader.run_text_builder.length == 0:
        return

    f_child = altChunkDoc.first_section.body.first_non_annotation_child
    alt_chunk_par = f_child if f_child.node_type == NodeType.Paragraph else None

    if alt_chunk_par is not None:
        # Flush a run with a page break into the first paragraph of altChunk document.
        run_text = reader.xml_reader.run_text_builder.to_string()
        run = Run(altChunkDoc, run_text, RunPr())
        alt_chunk_par.prepend_child(run)

        # Reset run text builder.
        reader.xml_reader.run_text_builder.length = 0
    else:
        # Create a new paragraph with a page break and insert it into main document.
        reader.flush_run(reader.document)


def handle_rtf_tables(doc: Document) -> None:
    for section in doc.sections:
        for story in section:
            for table in story.tables:
                table.set_attr_on_all_rows(tableattr.StyleOptions, TableStyleOptions.Default2003)
                table.set_attr_on_all_rows(tableattr.LeftIndent, -5)


def load_alt_chunk_document(altChunkData: list[int], altChunkFormat: LoadFormat, docxReader: DocxDocumentReaderBase, targetLoadOptions: LoadOptions, importFormatMode: ImportFormatMode) -> Document:
    document_stream = MemoryStream(altChunkData)
    target_document = docxReader.document

    # Import of HTML-based altChunks require special processing in order to make sure the result looks close
    # to what is produced by MS Word.
    if altChunkFormat == LoadFormat.Html or altChunkFormat == LoadFormat.Mhtml:
        alt_chunk_document = Document(DocumentCtorMode.EmptyDocumentNode)

        # WORDSNET-23604 Update initial value of the list definition identifier to preserve numbering from the altChunk.
        alt_chunks = docxReader.alt_chunks
        if len(alt_chunks) > 0:
            # WORDSNET-23844 Try to find a previous non-empty list definitions collection from altChunks.
            list_defs = None
            for i in range(len(alt_chunks) - 1, -1, -1):
                list_defs = alt_chunks[i].alt_chunk_document.lists.list_defs
                if len(list_defs) > 0:
                    break

            list_defs.sort()
            max_list_def_id = list_defs[len(list_defs) - 1].list_def_id if len(list_defs) > 0 else 0
            alt_chunk_document.lists.set_max_list_def_id(max_list_def_id)

        # WORDSNET-23496 Copy all HTML blocks to a new altChunk document to
        # take into account IDs of already created HTML blocks.
        copy_html_blocks(target_document, alt_chunk_document)
        for alt_chunk in alt_chunks:
            copy_html_blocks(alt_chunk.alt_chunk_document, alt_chunk_document)

        if importFormatMode == ImportFormatMode.UseDestinationStyles:
            # Make sure the altChunk document has the same base formatting as the target document.
            # This step is important for correct splitting of imported formatting into style and direct parts.
            target_document.styles.default_para_pr.copy_to(alt_chunk_document.styles.default_para_pr)
            target_document.styles.default_run_pr.copy_to(alt_chunk_document.styles.default_run_pr)

        # The HTML reader should stick to MS Word behavior when importing HTML altChunks.
        html_load_options = HtmlLoadOptions(targetLoadOptions)
        html_load_options.apply_formatting_as_ms_word = True

        # WORDSNET-20364 Copy the MS Word version to the document imported from HTML or use the MS Word version
        # from load options if the original document's MS Word version is unspecified.
        main_doc = (target_document
                    if target_document.node_type == NodeType.Document
                    else target_document.main_document)
        if main_doc.compatibility_options.msw_version != MsWordVersionCore.Unspecified:
            alt_chunk_document.compatibility_options.msw_version = main_doc.compatibility_options.msw_version
        else:
            alt_chunk_document.compatibility_options.optimize_for(targetLoadOptions.msw_version)

        alt_chunk_document.load(document_stream, html_load_options)
        return alt_chunk_document

    load_options = LoadOptions(targetLoadOptions)

    # All other formats don't require any special processing.
    return Document(document_stream, load_options, False)


def read(reader: NrxDocumentReaderBase) -> None:

    alt_chunk_id = ""
    import_format_mode = ImportFormatMode.UseDestinationStyles

    xml_reader = reader.xml_reader

    while xml_reader.move_to_next_attribute():
        name = xml_reader.local_name
        if name == "id":
            alt_chunk_id = xml_reader.value
        else:
            xml_reader.warn(WarningType.UnexpectedContent, WarningSource.Docx, name)

    while xml_reader.read_child("altChunk"):
        name = xml_reader.local_name
        if name == "altChunk":
            # WORDSNET-11573 Nested altChunk element.
            read(reader)
            return
        elif name == "altChunkPr":
            import_format_mode = read_alt_chunk_pr(xml_reader, import_format_mode)
        else:
            xml_reader.ignore_element()

    add_alt_chunk(reader, alt_chunk_id, import_format_mode)


def read_alt_chunk_pr(xmlReader: NrxXmlReader, importFormatMode: ImportFormatMode) -> ImportFormatMode:
    while xmlReader.read_child("altChunkPr"):
        name = xmlReader.local_name
        # Read matchSrc - Keep Source Formatting on Import (17.17.2.3)
        if name == "matchSrc":
            importFormatMode = (ImportFormatMode.KeepSourceFormatting
                                if xmlReader.read_bool_val()
                                else ImportFormatMode.UseDestinationStyles)
        else:
            xmlReader.warn(WarningType.UnexpectedContent, WarningSource.Docx, name)
    return importFormatMode
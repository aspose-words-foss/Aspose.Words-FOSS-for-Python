from __future__ import annotations
from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.section import Section
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.progress.loadingprogressprocessor import LoadingProgressProcessor
    from aspose.words_foss.rw.nrx.reader.nrxrunreaderbase import NrxRunReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    LoadingProgressProcessor = _lazy_import(globals(), 'LoadingProgressProcessor', 'aspose.words_foss.model.progress.loadingprogressprocessor', 'LoadingProgressProcessor')
    NrxRunReaderBase = _lazy_import(globals(), 'NrxRunReaderBase', 'aspose.words_foss.rw.nrx.reader.nrxrunreaderbase', 'NrxRunReaderBase')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DocxDocumentReaderBase_partial_part_2:
    def end_section(self) -> None:
        if self.cur_container.node_type == NodeType.Body:
            self.pop_container(NodeType.Body)
            # If section properties were accumulated, but were not flushed into LastSectPr yet,
            # then we just use them as properties for last section.
            section = self.cur_container
            section.sect_pr = self.GlobalSectPr if self.GlobalSectPr.count > 0 else self.last_sect_pr
            self.pop_container(NodeType.Section)

    def flush_run(self, doc: DocumentBase) -> None:
        par = Paragraph(doc)
        self.add_and_push_container(par)
        NrxRunReaderBase.flush_run(self, RunPr())
        self.pop_container(NodeType.Paragraph)

    def insert_alt_chunks(self) -> None:
        from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase

        if len(self._DocxDocumentReaderBase__alt_chunk_collection) > 0:
            # WORDSNET-18541 Word creates missed in main document reserved styles from the scratch even if they are
            # importing with KeepSourceStyles mode.
            self.document.styles.ensure_minimum()

            i = 0
            while i < len(self._DocxDocumentReaderBase__alt_chunk_collection):
                alt_chunk = self._DocxDocumentReaderBase__alt_chunk_collection[i]
                alt_chunk_document = alt_chunk.alt_chunk_document
                reference_container = alt_chunk.reference_container
                reference_node = alt_chunk.reference_node
                import_format_mode = alt_chunk.import_format_mode
                is_inline = alt_chunk.is_inline

                is_first_child_in_body = False
                ref_parent = reference_container.parent_node
                if ref_parent is not None and ref_parent.node_type == NodeType.Body:
                    is_first_child_in_body = ref_parent.first_child is reference_container

                # WORDSNET-16555 Word takes in attention headers/footers of "AltChunk" document, which placed
                # as first child in the section body. Related tests: TestJira7382, TestJira11451.
                # WORDSNET-20804 Word also always processes headers/footers of multi-section AltChunk documents.
                if is_first_child_in_body or alt_chunk_document.sections.count > 1:
                    DocxDocumentReaderBase.resolve_headers_footers(
                        alt_chunk_document, reference_container, import_format_mode)

                if is_inline:
                    DocxDocumentReaderBase.copy_inline_alt_chunk_content(
                        alt_chunk_document, reference_container, reference_node)
                else:
                    DocxDocumentReaderBase.copy_alt_chunk_content(
                        alt_chunk_document, reference_container, import_format_mode)

                if is_first_child_in_body and alt_chunk_document.sections.count > 1:
                    DocxDocumentReaderBase.post_process_headers_footers(
                        alt_chunk_document, reference_container, import_format_mode)

                # WORDSNET-23496 Copy all HTML blocks from altChunk documents to the model.
                # Some HTML blocks may be duplicated in different altChunks. HTML block collection resolves duplicates.
                self.document.html_block_collection.add(alt_chunk_document.html_block_collection)

                # Remove unneeded container.
                reference_container.remove()

                self.warn(WarningType.DataLoss, WarningSource.Docx, "The altChunk is replaced with its content.")
                i += 1

            self._DocxDocumentReaderBase__alt_chunk_collection.clear()

    def read_body(self, doc: DocumentBase) -> None:
        from aspose.words_foss.rw.docx.reader import docxreaderfactory

        progress_processor = LoadingProgressProcessor(doc, self.load_options)

        self.start_section(doc)

        tag_name = self.xml_reader.local_name
        while self.xml_reader.read_child(tag_name):
            # WORDSNET-14472 Adding a Callback event that notifies the progress of loading document.
            progress_processor.execute(self.xml_reader.underlying_stream)

            if self.xml_reader.local_name == "sectPr":
                # When sectPr occurs in body it contains properties for the last section of the document.
                # We just apply those properties to the current section and assume it is last.
                #
                # WORDSNET-8383 Final sectPr is not last element of body but Word reads them.
                # Preserve and apply final section properties at document reading ends.
                self.read_global_sect_pr(True)
            else:
                docxreaderfactory.story_reader().read_child(self)

        # WORDSNET-10436 <w:br> element might be read at the end of the body, so need to add new paragraph to write it.
        if self.xml_reader.run_text_builder.length > 0:
            self.flush_run(self.document)

    def read_drawing(self, runPr: RunPr) -> ShapeBase:
        from aspose.words_foss.rw.dml.reader.dmldrawingreader import DmlDrawingReader

        dml_reader = DmlDrawingReader()
        return dml_reader.read_drawing(self)

    def read_textbox_content(self, shape: ShapeBase) -> bool:
        from aspose.words_foss.rw.docx.reader import docxreaderfactory

        while self._DocxDocumentReaderBase__xml_reader.read_child("textbox"):
            if self._DocxDocumentReaderBase__xml_reader.local_name == "txbxContent":  # w:txbxContent
                self.StoryRevisionStack.push_story()
                docxreaderfactory.story_reader().read(self, shape)
                self.StoryRevisionStack.pop_story()
            else:
                self._DocxDocumentReaderBase__xml_reader.ignore_element()

        return False

    def start_section(self, doc: DocumentBase) -> None:
        if self.cur_container.node_type != NodeType.Body:
            self.add_and_push_container(Section(doc))
            self.add_and_push_container(Body(doc))

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self._DocxDocumentReaderBase__xml_reader
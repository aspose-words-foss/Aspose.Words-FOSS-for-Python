from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.rw.nrx.reader.nrxstoryreaderbase import NrxStoryReaderBase
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader import docxaltchunkreader
    from aspose.words_foss.rw.docx.reader import docxbookmarkreader
    from aspose.words_foss.rw.docx.reader import docxcommentsreader
    from aspose.words_foss.rw.nrx.reader import nrxeditablerangesreader
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.rw.docx.reader.docxparareader import DocxParaReader
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxrunreaderbase import NrxRunReaderBase
    from aspose.words_foss.model.text.runpr import RunPr
else:
    docxaltchunkreader = _lazy_import(globals(), 'docxaltchunkreader', 'aspose.words_foss.rw.docx.reader', 'docxaltchunkreader')
    docxbookmarkreader = _lazy_import(globals(), 'docxbookmarkreader', 'aspose.words_foss.rw.docx.reader', 'docxbookmarkreader')
    docxcommentsreader = _lazy_import(globals(), 'docxcommentsreader', 'aspose.words_foss.rw.docx.reader', 'docxcommentsreader')
    nrxeditablerangesreader = _lazy_import(globals(), 'nrxeditablerangesreader', 'aspose.words_foss.rw.nrx.reader', 'nrxeditablerangesreader')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    DocxAnnotationReader = _lazy_import(globals(), 'DocxAnnotationReader', 'aspose.words_foss.rw.docx.reader.docxannotationreader', 'DocxAnnotationReader')
    NrxRunReaderBase = _lazy_import(globals(), 'NrxRunReaderBase', 'aspose.words_foss.rw.nrx.reader.nrxrunreaderbase', 'NrxRunReaderBase')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class DocxStoryReader(NrxStoryReaderBase):
    def __init__(self, paraReader: DocxParaReader) -> None:
        super().__init__()
        self.__para_reader: DocxParaReader = paraReader

    def read(self, reader: NrxDocumentReaderBase, story: CompositeNode) -> None:
        reader.read_story(story)

    def read_child(self, reader: NrxDocumentReaderBase) -> None:
        # Written after this group: imported only inside the function that uses them.
        from aspose.words_foss.rw.docx.reader import docxreaderfactory
        from aspose.words_foss.rw.docx.reader import docxtablereader

        is_section_break = False

        xml_reader = reader.xml_reader
        tag = xml_reader.local_name
        if tag == "p":
            is_section_break = self.__para_reader.read(reader)
        elif tag == "tbl":
            docxtablereader.read(reader)
        elif tag == "bookmarkStart":
            docxbookmarkreader.read_start(reader)
        elif tag == "bookmarkEnd":
            docxbookmarkreader.read_end(reader)
        elif tag == "commentRangeStart":
            docxcommentsreader.read_comment_range_start(reader)
        elif tag == "commentRangeEnd":
            docxcommentsreader.read_comment_range_end(reader)
        elif tag == "permStart":
            nrxeditablerangesreader.read_editable_range_start(reader)
        elif tag == "permEnd":
            nrxeditablerangesreader.read_editable_range_end(reader)
        elif tag == "moveFromRangeStart":
            DocxAnnotationReader.read_move_range_start(reader, True)
        elif tag == "moveFromRangeEnd":
            DocxAnnotationReader.read_move_range_end(reader, True)
        elif tag == "moveToRangeStart":
            DocxAnnotationReader.read_move_range_start(reader, False)
        elif tag == "moveToRangeEnd":
            DocxAnnotationReader.read_move_range_end(reader, False)
        elif tag in ("customXmlDelRangeStart", "customXmlInsRangeStart"):
            DocxAnnotationReader.read_custom_xml_edit_revision(reader)
        elif tag in ("customXmlMoveFromRangeStart", "customXmlMoveToRangeStart"):
            DocxAnnotationReader.read_custom_xml_move_revision(reader)
        elif tag in (
            "customXmlDelRangeEnd",
            "customXmlInsRangeEnd",
            "customXmlMoveFromRangeEnd",
            "customXmlMoveToRangeEnd",
        ):
            DocxAnnotationReader.clear_custom_xml_revision(reader)
        elif tag == "sdt":
            sdt_reader = docxreaderfactory.create_block_level_sdt_reader()
            sdt_reader.read(reader)
        elif tag == "customXml":
            custom_xml_reader = docxreaderfactory.create_block_level_custom_xml_reader()
            custom_xml_reader.read(reader)
        elif tag == "altChunk":
            docxaltchunkreader.read(reader)
        elif tag == "br":
            # WORDSNET-10436 <w:br> element inside body element. Read it and when new
            # paragraph will be read, insert it there, as MSW does.
            xml_reader.run_text_builder.append(
                NrxRunReaderBase.read_break(xml_reader, RunPr())
            )
        elif tag in ("pict", "drawing"):
            # WORDSNET-13091 / WORDSNET-22916: a w:pict or w:drawing element directly in
            # the w:body element is covered with a new paragraph and run, as MS Word does.
            saved_container = None
            if not reader.cur_container.can_insert(Run(reader.document)):
                # Create dummy container and read into it.
                saved_container = reader.cur_container
                reader.cur_container = Paragraph(reader.document)

            docxreaderfactory.run_reader().read_text_level_element(reader, RunPr())
            reader.add_pending_inline(reader.cur_container.first_child, saved_container)

            if saved_container is not None:
                # Postpone read inline node and restore container.
                reader.cur_container = saved_container
        elif tag == "sectPr":
            # WORDSNET-17627 w:sectPr element is directly in w:document element.
            reader.read_global_sect_pr(False)
        else:
            # There seem to be other elements that we don't support, e.g. formulas,
            # that require this read_children.
            self.read_children(reader)

        if is_section_break:
            if reader.cur_container.node_type == NodeType.Body:
                reader.start_new_section()
            else:
                reader.warn_unexpected(warningstrings.UnexpectedSectionBreak)

    def read_children(self, reader: NrxDocumentReaderBase) -> None:
        xml_reader = reader.xml_reader
        xml_reader.move_to_element()
        tag_name = xml_reader.local_name
        while xml_reader.read_child(tag_name):
            self.read_child(reader)
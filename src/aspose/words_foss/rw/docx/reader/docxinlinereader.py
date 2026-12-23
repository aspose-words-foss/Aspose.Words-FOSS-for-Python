from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.rw.nrx.reader.nrxinlinereaderbase import NrxInlineReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.rw.docx.reader import docxaltchunkreader
    from aspose.words_foss.rw.docx.reader import docxbidicontrolcharreader
    from aspose.words_foss.rw.docx.reader import docxbookmarkreader
    from aspose.words_foss.rw.docx.reader import docxcommentsreader
    from aspose.words_foss.rw.nrx.reader import nrxeditablerangesreader
    from aspose.foundation.base import uriutil
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.rw.docx.reader.docxhyperlinkreader import DocxHyperlinkReader
    from aspose.words_foss.rw.docx.reader.docxmathreader import DocxMathReader
    from aspose.words_foss.rw.docx.reader.docxsmarttagreader import DocxSmartTagReader
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxfldcharreaderbase import NrxFldCharReaderBase
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.document.subdocument import SubDocument
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    docxaltchunkreader = _lazy_import(globals(), 'docxaltchunkreader', 'aspose.words_foss.rw.docx.reader', 'docxaltchunkreader')
    docxbidicontrolcharreader = _lazy_import(globals(), 'docxbidicontrolcharreader', 'aspose.words_foss.rw.docx.reader', 'docxbidicontrolcharreader')
    docxbookmarkreader = _lazy_import(globals(), 'docxbookmarkreader', 'aspose.words_foss.rw.docx.reader', 'docxbookmarkreader')
    docxcommentsreader = _lazy_import(globals(), 'docxcommentsreader', 'aspose.words_foss.rw.docx.reader', 'docxcommentsreader')
    nrxeditablerangesreader = _lazy_import(globals(), 'nrxeditablerangesreader', 'aspose.words_foss.rw.nrx.reader', 'nrxeditablerangesreader')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    DocxAnnotationReader = _lazy_import(globals(), 'DocxAnnotationReader', 'aspose.words_foss.rw.docx.reader.docxannotationreader', 'DocxAnnotationReader')
    DocxMathReader = _lazy_import(globals(), 'DocxMathReader', 'aspose.words_foss.rw.docx.reader.docxmathreader', 'DocxMathReader')
    NrxFldCharReaderBase = _lazy_import(globals(), 'NrxFldCharReaderBase', 'aspose.words_foss.rw.nrx.reader.nrxfldcharreaderbase', 'NrxFldCharReaderBase')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    SubDocument = _lazy_import(globals(), 'SubDocument', 'aspose.words_foss.model.document.subdocument', 'SubDocument')


class DocxInlineReader(NrxInlineReaderBase):
    def __init__(self, hyperlinkReader: DocxHyperlinkReader, smartTagReader: DocxSmartTagReader) -> None:
        super().__init__()
        self.__annotation_reader: DocxAnnotationReader = None
        self.__hyperlink_reader: DocxHyperlinkReader = hyperlinkReader
        self.__smart_tag_reader: DocxSmartTagReader = smartTagReader

    @overload
    def read_child(self, reader: NrxDocumentReaderBase, runPr: RunPr, /) -> None: ...
    @overload
    def read_child(self, reader: NrxDocumentReaderBase, /) -> None: ...
    def read_child(self, reader: NrxDocumentReaderBase, runPr: RunPr = ..., /) -> None:
        from aspose.words_foss.rw.docx.reader import docxreaderfactory

        if runPr is None or runPr is ...:
            runPr = RunPr()
        else:
            runPr = attrcollectionextension.clone(runPr)
        xml_reader = reader.xml_reader
        local_name = xml_reader.local_name
        if local_name == "bookmarkStart":
            docxbookmarkreader.read_start(reader)
        elif local_name == "bookmarkEnd":
            docxbookmarkreader.read_end(reader)
        elif local_name == "commentRangeStart":
            docxcommentsreader.read_comment_range_start(reader)
        elif local_name == "commentRangeEnd":
            docxcommentsreader.read_comment_range_end(reader)
        elif local_name == "permStart":
            nrxeditablerangesreader.read_editable_range_start(reader)
        elif local_name == "permEnd":
            nrxeditablerangesreader.read_editable_range_end(reader)
        elif local_name == "subDoc":
            rel_id = reader.xml_reader.read_attribute("id", "")
            doc_file_name = reader.document.original_file_name
            target = uriutil.unescape_href(reader.get_relationship_target(rel_id))
            reader.add_child(SubDocument(reader.document, uriutil.get_absolute_file_name(doc_file_name, target)))
        elif local_name == "r":
            docxreaderfactory.run_reader().read(reader, runPr)
        elif local_name == "hyperlink":
            self.__hyperlink_reader.read(reader)
        elif local_name == "smartTag":
            self.__smart_tag_reader.read(reader)
        elif local_name == "del":
            self.__annotation_reader.read_inline_deletion(reader)
        elif local_name == "ins":
            self.__annotation_reader.read_inline_insertion(reader)
        elif local_name == "moveFromRangeStart":
            DocxAnnotationReader.read_move_range_start(reader, True)
        elif local_name == "moveFromRangeEnd":
            DocxAnnotationReader.read_move_range_end(reader, True)
        elif local_name == "moveToRangeStart":
            DocxAnnotationReader.read_move_range_start(reader, False)
        elif local_name == "moveToRangeEnd":
            DocxAnnotationReader.read_move_range_end(reader, False)
        elif local_name == "moveFrom":
            self.__annotation_reader.read_inline_move(reader, False)
        elif local_name == "moveTo":
            self.__annotation_reader.read_inline_move(reader, True)
        elif local_name in ("customXmlDelRangeStart", "customXmlInsRangeStart"):
            DocxAnnotationReader.read_custom_xml_edit_revision(reader)
        elif local_name in ("customXmlMoveFromRangeStart", "customXmlMoveToRangeStart"):
            DocxAnnotationReader.read_custom_xml_move_revision(reader)
        elif local_name in ("customXmlDelRangeEnd", "customXmlInsRangeEnd", "customXmlMoveFromRangeEnd", "customXmlMoveToRangeEnd"):
            DocxAnnotationReader.clear_custom_xml_revision(reader)
        elif local_name == "sdt":
            sdt_reader = docxreaderfactory.create_inline_level_sdt_reader()
            sdt_reader.read(reader)
        elif local_name == "customXml":
            custom_xml_reader = docxreaderfactory.create_inline_level_custom_xml_reader()
            custom_xml_reader.read(reader)
        elif local_name == "oMath":
            DocxMathReader.read_o_math(reader)
        elif local_name == "oMathPara":
            DocxMathReader.read_o_math_para(reader)
        elif local_name == "altChunk":
            docxaltchunkreader.read(reader)
        elif local_name == "numPr":
            # WORDSNET-11281 numPr element was not loaded if it is in p element
            if reader.cur_container.node_type == NodeType.Paragraph:
                para_pr = reader.cur_container.para_pr
                docxreaderfactory.para_pr_reader().read_num_pr_with_collecting_list_id(reader, para_pr)
        elif local_name == "fldData":
            NrxFldCharReaderBase.read_field_data(reader)
        elif local_name in ("bdo", "dir"):
            docxbidicontrolcharreader.read(reader, self)
        else:
            # WORDSNET-20919 There is drawing element in 'p'. Fixed by reading text level elements here.
            if not docxreaderfactory.run_reader().read_text_level_element(reader, runPr):
                # DD: Left for resiliency, per spec it seems that we read all inlines that are out there.
                NrxInlineReaderBase.read_children(self, reader)

    @overload
    def read_children(self, reader: NrxDocumentReaderBase, runPr: RunPr, /) -> None: ...
    @overload
    def read_children(self, reader: NrxDocumentReaderBase, /) -> None: ...
    def read_children(self, reader: NrxDocumentReaderBase, runPr: RunPr = ..., /) -> None:
        xml_reader = reader.xml_reader
        xml_reader.move_to_element()
        tag_name = xml_reader.local_name
        while xml_reader.read_child(tag_name):
            self.read_child(reader, runPr)

    def set_annotation_reader(self, annotationReader: DocxAnnotationReader) -> None:
        self.__annotation_reader = annotationReader
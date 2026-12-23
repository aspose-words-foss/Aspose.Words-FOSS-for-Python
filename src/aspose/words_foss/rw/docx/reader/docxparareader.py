from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.rw.nrx.reader.nrxparareaderbase import NrxParaReaderBase
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_body
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.rw import formatrevisionutil
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.rw.docx.reader.docxparaprreader import DocxParaPrReader
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxrunreaderbase import NrxRunReaderBase
    from aspose.words_foss.model.text.runpr import RunPr
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    formatrevisionutil = _lazy_import(globals(), 'formatrevisionutil', 'aspose.words_foss.rw', 'formatrevisionutil')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    NrxRunReaderBase = _lazy_import(globals(), 'NrxRunReaderBase', 'aspose.words_foss.rw.nrx.reader.nrxrunreaderbase', 'NrxRunReaderBase')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxinlinereader import DocxInlineReader


class DocxParaReader(NrxParaReaderBase):
    def __init__(self, paraPrReader: DocxParaPrReader, inlineReader: 'DocxInlineReader') -> None:
        super().__init__()
        self.__para_pr_reader: DocxParaPrReader = paraPrReader
        self.__inline_reader: 'DocxInlineReader' = inlineReader

    def read(self, reader: NrxDocumentReaderBase) -> bool:
        if _fast_paths.ENABLED:
            result = _fast_body.read_paragraph(self, reader)
            if result is not _fast_paths.DECLINED:
                return result
        return self._read_paragraph_port(reader)

    def _read_paragraph_port(self, reader: NrxDocumentReaderBase) -> bool:
        from aspose.words_foss.rw.docx.reader import docxreaderfactory

        is_section_break = False

        para = Paragraph(reader.document)
        reader.add_and_push_container(para)

        # WORDSNET-10436 "w:br" element might be read, so flush the run before reading paragraph content.
        NrxRunReaderBase.flush_run(reader, RunPr())

        reader.flush_pending_inlines()
        reader.flush_pending_cross_structure_annotations()
        reader.flush_pending_markup(para)

        # WORDSNET-10994 Flush formatting collected outside paragraph element.
        if reader.GlobalParaPr.count > 0:
            reader.GlobalParaPr.expand_to(para.para_pr)
            reader.GlobalParagraphBreakRunPr.expand_to(para.paragraph_break_run_pr)

            reader.GlobalParaPr.clear()
            reader.GlobalParagraphBreakRunPr.clear()

        # Read 'p' element attributes.
        if not reader.load_options.skip_formatting:
            DocxParaReader.read_p_element_attributes(reader, para)

        xml_reader = reader.xml_reader

        # Read elements.
        xml_reader.move_to_element()
        while xml_reader.read_child("p"):
            local_name = xml_reader.local_name
            if local_name == "pPr":
                is_section_break = self.__para_pr_reader.read(
                    reader, para.para_pr, para.paragraph_break_run_pr)
            elif local_name == "rPr":
                # WORDSNET-22764 The document contains 'rPr' element in 'p'. MS Word reads it to
                # para.ParagraphBreakRunPr.
                docxreaderfactory.run_reader().read_text_level_element(
                    reader, para.paragraph_break_run_pr)
            else:
                self.__inline_reader.read_child(reader)

        # WORDSNET-22587 When Normal is not default paragraph style and there is no style defined at the paragraph,
        # Word applies default style to this paragraph explicitly.
        reader.apply_default_style(para.para_pr, StyleType.Paragraph)

        xml_reader.rsid_r_default = 0

        # andrnosk: WORDSNET-8164 Markup elements should be closed after the last read paragraph.
        # Since upon reading AltChunk we add placeholder paragraph and we should close SDT after it,
        # that is why use CurContainer as PossibleSdtEnd. If there is no AltChunk CurContainer is para.
        xml_reader.possible_sdt_end = reader.cur_container

        formatrevisionutil.convert_to_positive_difference(reader.cur_container)

        reader.pop_container(NodeType.Paragraph)
        return is_section_break

    @staticmethod
    def read_p_element_attributes(reader: NrxDocumentReaderBase, para: Paragraph) -> None:
        if _fast_paths.ENABLED:
            if _fast_body.read_p_attributes(reader, para) is not _fast_paths.DECLINED:
                return
        DocxParaReader._read_p_element_attributes_port(reader, para)

    @staticmethod
    def _read_p_element_attributes_port(reader: NrxDocumentReaderBase, para: Paragraph) -> None:
        from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase

        xml_reader = reader.xml_reader
        while xml_reader.move_to_next_attribute():
            # The reading below is not entirely correct because not all rsid attributes are in the model now.
            local_name = xml_reader.local_name
            if local_name == "paraId":
                para_id = nrxxmlutil.try_hex_to_int(xml_reader.value)
                # WORDSNET-22313 Store ParaId and resolve the duplicate ParaIds used in comments if necessary.
                # WORDSNET-24100 Word ignores negative ParaId.
                if para_id > 0:
                    doc_reader = reader if isinstance(reader, DocxDocumentReaderBase) else None
                    doc_reader.map_para_id(para_id, para)
            elif local_name == "textId":
                para.text_id = nrxxmlutil.try_hex_to_int(xml_reader.value)
            elif local_name == "rsidDel":
                # RK Don't know how to handle yet.
                pass
            elif local_name == "rsidP":
                # Specifies a unique identifier used to track the editing session when the
                # paragraph's properties were last modified in this document.
                rsid = nrxxmlutil.try_hex_to_int(xml_reader.value)
                if rsid != -2147483648:
                    para.para_pr.set_attr(paraattr.RsidP, rsid)
            elif local_name == "rsidR":
                # Specifies a unique identifier used to track the editing session when the
                # paragraph was added to the main document.
                rsid = nrxxmlutil.try_hex_to_int(xml_reader.value)
                if rsid != -2147483648:
                    para.paragraph_break_run_pr.set_attr(fontattr.RsidR, rsid)
            elif local_name == "rsidRDefault":
                # Specifies a unique identifier used for all runs in this paragraph which do not
                # explicitly declare an rsidR attribute. This attribute allows consumers to optimize
                # the locations where rsid* values are written in this document.
                rsid = nrxxmlutil.try_hex_to_int(xml_reader.value)
                if rsid != -2147483648:
                    xml_reader.rsid_r_default = rsid
            elif local_name == "rsidRPr":
                # Specifies a unique identifier used to track the editing session when
                # the glyph character representing the paragraph mark was last modified in the document.
                rsid = nrxxmlutil.try_hex_to_int(xml_reader.value)
                if rsid != -2147483648:
                    para.paragraph_break_run_pr.set_attr(fontattr.RsidRPr, rsid)
            else:
                # Do nothing.
                pass

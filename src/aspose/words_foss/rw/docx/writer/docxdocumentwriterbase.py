from __future__ import annotations
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_1 import DocxDocumentWriterBase_partial_part_1
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_2 import DocxDocumentWriterBase_partial_part_2
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_3 import DocxDocumentWriterBase_partial_part_3
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_4 import DocxDocumentWriterBase_partial_part_4
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_5 import DocxDocumentWriterBase_partial_part_5
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_6 import DocxDocumentWriterBase_partial_part_6
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_7 import DocxDocumentWriterBase_partial_part_7
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_8 import DocxDocumentWriterBase_partial_part_8
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_9 import DocxDocumentWriterBase_partial_part_9
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_10 import DocxDocumentWriterBase_partial_part_10
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_11 import DocxDocumentWriterBase_partial_part_11
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_12 import DocxDocumentWriterBase_partial_part_12
from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase_partial_part_13 import DocxDocumentWriterBase_partial_part_13
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
from aspose.words_foss.rw.docx.writer.imathwritercontext import IMathWriterContext
from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
from aspose.words_foss.rw.vml.ivmlshapewritercontext import IVmlShapeWriterContext
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.collections.auto.objtointdictionary import ObjToIntDictionary
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxwriter import DocxWriter
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.rw.nrx.writer.nrxstyleidgenerator import NrxStyleIdGenerator
    from aspose.words_foss.model.progress.savingprogressprocessor import SavingProgressProcessor
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    ObjToIntDictionary = _lazy_import(globals(), 'ObjToIntDictionary', 'aspose.foundation.collections.auto.objtointdictionary', 'ObjToIntDictionary')
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    NrxStyleIdGenerator = _lazy_import(globals(), 'NrxStyleIdGenerator', 'aspose.words_foss.rw.nrx.writer.nrxstyleidgenerator', 'NrxStyleIdGenerator')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')


class DocxDocumentWriterBase(DocxDocumentWriterBase_partial_part_1, DocxDocumentWriterBase_partial_part_2, DocxDocumentWriterBase_partial_part_3, DocxDocumentWriterBase_partial_part_4, DocxDocumentWriterBase_partial_part_5, DocxDocumentWriterBase_partial_part_6, DocxDocumentWriterBase_partial_part_7, DocxDocumentWriterBase_partial_part_8, DocxDocumentWriterBase_partial_part_9, DocxDocumentWriterBase_partial_part_10, DocxDocumentWriterBase_partial_part_11, DocxDocumentWriterBase_partial_part_12, DocxDocumentWriterBase_partial_part_13, DocumentVisitor, IVmlShapeWriterContext, IDmlShapeWriterContext, INrxWriterContext, IMathWriterContext):
    __control_xml_part_content: str = (
    '<?xml version="1.0" encoding="UTF-8" standalone="no"?><ax:ocx ax:classid="{{{0}}}" ax:persiste'
    'nce="persistStorage" r:id="rId1" xmlns:ax="{1}" xmlns:r="{2}"/>'
)

    def __init__(self, writer: DocxWriter, doc: DocumentBase, warningCallback: IWarningCallback) -> None:
        super().__init__()
        self._progress_processor: SavingProgressProcessor = None
        self.__fallback_deeps: int = 0
        self.__current_dml_chart: ShapeBase = None
        self.__bookmark_ids_by_name: StringToIntDictionary = StringToIntDictionary(False)
        self.__bookmark_ids_by_name_fallback: StringToIntDictionary = StringToIntDictionary(False)
        self.__id_to_annotation_id: IntToIntDictionary = IntToIntDictionary()
        self.__builder_stack: list[DocxBuilder] = []
        self.__builder: DocxBuilder = None
        self.__document_part: OpcPackagePart = None
        self.__comments_writer: 'DocxCommentsWriter' = None
        self.__footnotes_writer: 'DocxFootnotesWriter' = None
        self.__endnotes_writer: 'DocxFootnotesWriter' = None
        self.__annotation_id: int = 0
        self.__last_paragraph_of_current_section: Paragraph = None
        self.__current_section: Section = None
        self.__header_number: int = 0
        self.__footer_number: int = 0
        self.__diagram_references: IntToObjDictionary[str] = None
        self.__comment_paragraph_to_para_id: ObjToIntDictionary[Paragraph] = ObjToIntDictionary()
        self.__dmls_converted_from_vmls: list[Shape] = []
        self.__para_to_bidi_control_chars: dict[Paragraph, list[str]] = {}
        self.__sdt_range_start_map: IntToObjDictionary[StructuredDocumentTagRangeStart] = IntToObjDictionary()
        self.__writer: DocxWriter = writer
        self.__doc: DocumentBase = doc
        self.__style_id_generator: NrxStyleIdGenerator = NrxStyleIdGenerator(self.__doc.styles)
        from aspose.words_foss.rw.docx.writer.docxrunwriter import DocxRunWriter
        self.__run_writer: 'DocxRunWriter' = DocxRunWriter(self)
        from aspose.words_foss.rw.docx.writer.docxfieldswriter import DocxFieldsWriter
        self.__fields_writer: 'DocxFieldsWriter' = DocxFieldsWriter(self, self.__run_writer)
        self.__warning_callback: IWarningCallback = warningCallback

    @staticmethod
    def collapse_attrs(srcTablePr: TablePr, dstTablePr: TablePr) -> None:
        for key in TablePr.PossibleBorderKeys.values:
            dst = dstTablePr.get_direct_attr(key)
            src = srcTablePr.get_direct_attr(key)
            if dst is None and src is not None and src.line_style != LineStyle.None_ and not src.is_inherited:
                dstTablePr.set_attr(key, TablePr.fetch_default_attr(key))
            elif dst == src:
                dstTablePr.remove(key)

        for key in [4300, 4020, 4320, 4310, 4290, 4010]:
            dst = dstTablePr.get_direct_attr(key)
            src = srcTablePr.get_direct_attr(key)
            if dst is None and src is not None:
                dstTablePr.set_attr(key, TablePr.fetch_default_attr(key))
            elif dst == src:
                dstTablePr.remove(key)

    @property
    def current_section(self) -> Section:
        return self.__current_section

    @current_section.setter
    def current_section(self, value: Section) -> None:
        self.__current_section = value

    @property
    def document(self) -> DocumentBase:
        return self.__doc

    def get_style_id(self, istd: int) -> str:
        return self.__style_id_generator.get_style_id(istd)

    def write_footnote_pr(self, attrs: AttrCollection, writeSeparators: bool) -> None:
        self.__footnotes_writer.write_footnote_pr(attrs, writeSeparators)
        self.__endnotes_writer.write_footnote_pr(attrs, writeSeparators)
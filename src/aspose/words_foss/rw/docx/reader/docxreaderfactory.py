from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.foundation.opcpackaging.opcpackage import OpcPackage
    from aspose.words_foss.model.document.documentctormode import DocumentCtorMode
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.rw.docx.reader.docxcellprreader import DocxCellPrReader
    from aspose.words_foss.rw.docx.reader.docxcellreader import DocxCellReader
    from aspose.words_foss.rw.docx.reader.docxcustomxmlmarkupreader import DocxCustomXmlMarkupReader
    from aspose.words_foss.rw.docx.reader.docxfldcharreader import DocxFldCharReader
    from aspose.words_foss.rw.docx.reader.docxglossaryreader import DocxGlossaryReader
    from aspose.words_foss.rw.docx.reader.docxhyperlinkreader import DocxHyperlinkReader
    from aspose.words_foss.rw.docx.reader.docxinlinereader import DocxInlineReader
    from aspose.words_foss.rw.docx.reader.docxmailmergeprreader import DocxMailMergePrReader
    from aspose.words_foss.rw.docx.reader.docxmathreader import DocxMathReader
    from aspose.words_foss.rw.docx.reader.docxnumberingreader import DocxNumberingReader
    from aspose.words_foss.rw.docx.reader.docxparaprreader import DocxParaPrReader
    from aspose.words_foss.rw.docx.reader.docxparareader import DocxParaReader
    from aspose.words_foss.rw.docx.reader.docxrunprreader import DocxRunPrReader
    from aspose.words_foss.rw.docx.reader.docxrunreader import DocxRunReader
    from aspose.words_foss.rw.docx.reader.docxsdtreader import DocxSdtReader
    from aspose.words_foss.rw.docx.reader.docxsectprreader import DocxSectPrReader
    from aspose.words_foss.rw.docx.reader.docxsmarttagreader import DocxSmartTagReader
    from aspose.words_foss.rw.docx.reader.docxstoryreader import DocxStoryReader
    from aspose.words_foss.rw.docx.reader.docxstylesreader import DocxStylesReader
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.rw.nrx.reader.nrxannotationreader import NrxAnnotationReader
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxfldsimplereader import NrxFldSimpleReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.rw.vml.vmlshapereader import VmlShapeReader
else:
    OpcPackage = _lazy_import(globals(), 'OpcPackage', 'aspose.foundation.opcpackaging.opcpackage', 'OpcPackage')
    DocumentCtorMode = _lazy_import(globals(), 'DocumentCtorMode', 'aspose.words_foss.model.document.documentctormode', 'DocumentCtorMode')
    DocxAnnotationReader = _lazy_import(globals(), 'DocxAnnotationReader', 'aspose.words_foss.rw.docx.reader.docxannotationreader', 'DocxAnnotationReader')
    DocxCellPrReader = _lazy_import(globals(), 'DocxCellPrReader', 'aspose.words_foss.rw.docx.reader.docxcellprreader', 'DocxCellPrReader')
    DocxCellReader = _lazy_import(globals(), 'DocxCellReader', 'aspose.words_foss.rw.docx.reader.docxcellreader', 'DocxCellReader')
    DocxCustomXmlMarkupReader = _lazy_import(globals(), 'DocxCustomXmlMarkupReader', 'aspose.words_foss.rw.docx.reader.docxcustomxmlmarkupreader', 'DocxCustomXmlMarkupReader')
    DocxFldCharReader = _lazy_import(globals(), 'DocxFldCharReader', 'aspose.words_foss.rw.docx.reader.docxfldcharreader', 'DocxFldCharReader')
    DocxGlossaryReader = _lazy_import(globals(), 'DocxGlossaryReader', 'aspose.words_foss.rw.docx.reader.docxglossaryreader', 'DocxGlossaryReader')
    DocxHyperlinkReader = _lazy_import(globals(), 'DocxHyperlinkReader', 'aspose.words_foss.rw.docx.reader.docxhyperlinkreader', 'DocxHyperlinkReader')
    DocxInlineReader = _lazy_import(globals(), 'DocxInlineReader', 'aspose.words_foss.rw.docx.reader.docxinlinereader', 'DocxInlineReader')
    DocxMailMergePrReader = _lazy_import(globals(), 'DocxMailMergePrReader', 'aspose.words_foss.rw.docx.reader.docxmailmergeprreader', 'DocxMailMergePrReader')
    DocxMathReader = _lazy_import(globals(), 'DocxMathReader', 'aspose.words_foss.rw.docx.reader.docxmathreader', 'DocxMathReader')
    DocxNumberingReader = _lazy_import(globals(), 'DocxNumberingReader', 'aspose.words_foss.rw.docx.reader.docxnumberingreader', 'DocxNumberingReader')
    DocxParaPrReader = _lazy_import(globals(), 'DocxParaPrReader', 'aspose.words_foss.rw.docx.reader.docxparaprreader', 'DocxParaPrReader')
    DocxParaReader = _lazy_import(globals(), 'DocxParaReader', 'aspose.words_foss.rw.docx.reader.docxparareader', 'DocxParaReader')
    DocxRunPrReader = _lazy_import(globals(), 'DocxRunPrReader', 'aspose.words_foss.rw.docx.reader.docxrunprreader', 'DocxRunPrReader')
    DocxRunReader = _lazy_import(globals(), 'DocxRunReader', 'aspose.words_foss.rw.docx.reader.docxrunreader', 'DocxRunReader')
    DocxSdtReader = _lazy_import(globals(), 'DocxSdtReader', 'aspose.words_foss.rw.docx.reader.docxsdtreader', 'DocxSdtReader')
    DocxSectPrReader = _lazy_import(globals(), 'DocxSectPrReader', 'aspose.words_foss.rw.docx.reader.docxsectprreader', 'DocxSectPrReader')
    DocxSmartTagReader = _lazy_import(globals(), 'DocxSmartTagReader', 'aspose.words_foss.rw.docx.reader.docxsmarttagreader', 'DocxSmartTagReader')
    DocxStoryReader = _lazy_import(globals(), 'DocxStoryReader', 'aspose.words_foss.rw.docx.reader.docxstoryreader', 'DocxStoryReader')
    DocxStylesReader = _lazy_import(globals(), 'DocxStylesReader', 'aspose.words_foss.rw.docx.reader.docxstylesreader', 'DocxStylesReader')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    NrxAnnotationReader = _lazy_import(globals(), 'NrxAnnotationReader', 'aspose.words_foss.rw.nrx.reader.nrxannotationreader', 'NrxAnnotationReader')
    NrxFldSimpleReader = _lazy_import(globals(), 'NrxFldSimpleReader', 'aspose.words_foss.rw.nrx.reader.nrxfldsimplereader', 'NrxFldSimpleReader')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    VmlShapeReader = _lazy_import(globals(), 'VmlShapeReader', 'aspose.words_foss.rw.vml.vmlshapereader', 'VmlShapeReader')

__run_pr_reader: DocxRunPrReader = None
__annotation_reader: DocxAnnotationReader = None
__para_pr_reader: DocxParaPrReader = None
__nrx_annotation_reader: NrxAnnotationReader = None
__story_reader: DocxStoryReader = None
__run_reader: DocxRunReader = None
__styles_reader: DocxStylesReader = None
__numbering_reader: DocxNumberingReader = None
__cell_reader: DocxCellReader = None
__cell_pr_reader: DocxCellPrReader = None
__mail_merge_pr_reader: DocxMailMergePrReader = None
__inline_reader: DocxInlineReader = None
__sect_pr_reader: DocxSectPrReader = None


def _static_init() -> None:
    global __sect_pr_reader, __mail_merge_pr_reader, __run_pr_reader, __inline_reader, __para_pr_reader, __nrx_annotation_reader, __annotation_reader, __cell_pr_reader, __story_reader, __run_reader, __styles_reader, __numbering_reader, __cell_reader

    __sect_pr_reader = DocxSectPrReader()
    __mail_merge_pr_reader = DocxMailMergePrReader()
    fld_char_reader = DocxFldCharReader()
    hyperlink_reader = DocxHyperlinkReader()
    smart_tag_reader = DocxSmartTagReader()
    __run_pr_reader = DocxRunPrReader(fld_char_reader)
    __inline_reader = DocxInlineReader(hyperlink_reader, smart_tag_reader)
    hyperlink_reader.set_inline_reader(__inline_reader)
    smart_tag_reader.set_inline_reader(__inline_reader)
    fld_simple_reader = NrxFldSimpleReader(__inline_reader)
    __para_pr_reader = DocxParaPrReader(__run_pr_reader, __sect_pr_reader)
    __nrx_annotation_reader = NrxAnnotationReader(__run_pr_reader, __para_pr_reader)
    __annotation_reader = DocxAnnotationReader(__nrx_annotation_reader, __inline_reader, __sect_pr_reader)
    __inline_reader.set_annotation_reader(__annotation_reader)
    __para_pr_reader.set_annotation_reader(__annotation_reader)
    __run_pr_reader.set_annotation_reader(__annotation_reader)
    __sect_pr_reader.set_annotation_reader(__annotation_reader)
    para_reader = DocxParaReader(__para_pr_reader, __inline_reader)
    __cell_pr_reader = DocxCellPrReader(para_reader)
    __story_reader = DocxStoryReader(para_reader)
    vml_reader = VmlShapeReader()
    __run_reader = DocxRunReader(__story_reader, __run_pr_reader, para_reader, fld_char_reader, fld_simple_reader, hyperlink_reader, __annotation_reader, vml_reader)
    __styles_reader = DocxStylesReader(__para_pr_reader, __run_pr_reader)
    __numbering_reader = DocxNumberingReader(__para_pr_reader, __run_pr_reader, vml_reader)
    __cell_reader = DocxCellReader(__story_reader, __para_pr_reader, __cell_pr_reader)


def annotation_reader() -> DocxAnnotationReader:
    return __annotation_reader


def cell_pr_reader() -> DocxCellPrReader:
    return __cell_pr_reader


def cell_reader() -> DocxCellReader:
    return __cell_reader


def create_block_level_custom_xml_reader() -> DocxCustomXmlMarkupReader:
    return DocxCustomXmlMarkupReader(__inline_reader, MarkupLevel.Block)


def create_block_level_sdt_reader() -> DocxSdtReader:
    return DocxSdtReader(__inline_reader, MarkupLevel.Block)


def create_cell_level_custom_xml_reader(rowPr: TablePr) -> DocxCustomXmlMarkupReader:
    reader = DocxCustomXmlMarkupReader(__inline_reader, MarkupLevel.Cell, rowPr)
    return reader


def create_cell_level_sdt_reader(rowPr: TablePr) -> DocxSdtReader:
    return DocxSdtReader(__inline_reader, MarkupLevel.Cell, rowPr)


@overload
def create_document_reader(package: OpcPackageBase, documentPart: OpcPackagePart, doc: Document, loadOptions: LoadOptions, complianceInfo: OoxmlComplianceInfo, /) -> 'DocxDocumentReader': ...
@overload
def create_document_reader(documentPart: OpcPackagePart, /) -> 'DocxDocumentReader': ...
def create_document_reader(package: OpcPackageBase | OpcPackagePart, documentPart: OpcPackagePart = ..., doc: Document = ..., loadOptions: LoadOptions = ..., complianceInfo: OoxmlComplianceInfo = ..., /) -> 'DocxDocumentReader':
    from aspose.words_foss.rw.docx.reader.docxdocumentreader import DocxDocumentReader
    if documentPart is ...:
        return DocxDocumentReader(OpcPackage(), package, Document(DocumentCtorMode.BlankDocumentNode), LoadOptions(), OoxmlComplianceInfo(), __styles_reader, __story_reader, __numbering_reader, __sect_pr_reader)
    return DocxDocumentReader(package, documentPart, doc, loadOptions, complianceInfo, __styles_reader, __story_reader, __numbering_reader, __sect_pr_reader)


def create_glossary_reader(package: OpcPackageBase, documentPart: OpcPackagePart, doc: GlossaryDocument, loadOptions: LoadOptions, complianceInfo: OoxmlComplianceInfo) -> DocxGlossaryReader:
    return DocxGlossaryReader(package, documentPart, doc, loadOptions, complianceInfo, __styles_reader, __story_reader, __numbering_reader, __sect_pr_reader)


def create_inline_level_custom_xml_reader() -> DocxCustomXmlMarkupReader:
    return DocxCustomXmlMarkupReader(__inline_reader, MarkupLevel.Inline)


def create_inline_level_sdt_reader() -> DocxSdtReader:
    return DocxSdtReader(__inline_reader, MarkupLevel.Inline)


def create_math_reader(reader: NrxDocumentReaderBase) -> DocxMathReader:
    return DocxMathReader(reader, __run_pr_reader, __inline_reader, __annotation_reader)


def create_row_level_custom_xml_reader(tablePr: TablePr) -> DocxCustomXmlMarkupReader:
    reader = DocxCustomXmlMarkupReader(__inline_reader, MarkupLevel.Row, tablePr)
    return reader


def create_row_level_sdt_reader(tablePr: TablePr) -> DocxSdtReader:
    return DocxSdtReader(__inline_reader, MarkupLevel.Row, tablePr)


def mail_merge_pr_reader() -> DocxMailMergePrReader:
    return __mail_merge_pr_reader


def nrx_annotation_reader() -> NrxAnnotationReader:
    return __nrx_annotation_reader


def numbering_reader() -> DocxNumberingReader:
    return __numbering_reader


def para_pr_reader() -> DocxParaPrReader:
    return __para_pr_reader


def run_pr_reader() -> DocxRunPrReader:
    return __run_pr_reader


def run_reader() -> DocxRunReader:
    return __run_reader


def sect_pr_reader() -> DocxSectPrReader:
    return __sect_pr_reader


def story_reader() -> DocxStoryReader:
    return __story_reader


def styles_reader() -> DocxStylesReader:
    return __styles_reader


_static_init()
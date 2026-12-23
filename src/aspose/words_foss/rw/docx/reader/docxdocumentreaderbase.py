from __future__ import annotations
from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase_partial_part_1 import DocxDocumentReaderBase_partial_part_1
from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase_partial_part_2 import DocxDocumentReaderBase_partial_part_2
from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase_partial_part_3 import DocxDocumentReaderBase_partial_part_3
from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase_partial_part_4 import DocxDocumentReaderBase_partial_part_4
from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.rw.nrx.reader.inrxdmlreader import INrxDmlReader
from aspose.words_foss.model.lists.list import List
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.rw.docx.reader.commentextensible import CommentExtensible
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.rw.docx.docxaltchunk import DocxAltChunk
    from aspose.words_foss.rw.docx.reader.docxnumberingreader import DocxNumberingReader
    from aspose.words_foss.model.nrx.docxrelationshiptypes import DocxRelationshipTypes
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.rw.docx.reader.paragraphtocommentmapper import ParagraphToCommentMapper
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.document.warningsource import WarningSource
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    DocxRelationshipTypes = _lazy_import(globals(), 'DocxRelationshipTypes', 'aspose.words_foss.model.nrx.docxrelationshiptypes', 'DocxRelationshipTypes')
    DocxXmlReader = _lazy_import(globals(), 'DocxXmlReader', 'aspose.words_foss.rw.docx.reader.docxxmlreader', 'DocxXmlReader')
    ParagraphToCommentMapper = _lazy_import(globals(), 'ParagraphToCommentMapper', 'aspose.words_foss.rw.docx.reader.paragraphtocommentmapper', 'ParagraphToCommentMapper')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')


class DocxDocumentReaderBase(DocxDocumentReaderBase_partial_part_1, DocxDocumentReaderBase_partial_part_2, DocxDocumentReaderBase_partial_part_3, DocxDocumentReaderBase_partial_part_4, NrxDocumentReaderBase, INrxDmlReader):
    def __init__(self, package: OpcPackageBase, documentPart: OpcPackagePart, doc: DocumentBase, loadOptions: LoadOptions, complianceInfo: OoxmlComplianceInfo, stylesReader: 'DocxStylesReader', storyReader: 'DocxStoryReader', numberingReader: DocxNumberingReader, sectPrReader: 'DocxSectPrReader') -> None:
        NrxDocumentReaderBase.__init__(self, doc, loadOptions, WarningSource.Docx, complianceInfo, storyReader, sectPrReader)
        self.__rel_types: DocxRelationshipTypes = None
        self.__xml_reader_stack: list[DocxXmlReader] = []
        self.__id_to_comment: IntToObjDictionary[Comment] = IntToObjDictionary()
        self.__footnotes_reader: 'DocxFootnotesReader' = None
        self.__alt_chunk_collection: list[DocxAltChunk] = []
        self.__picture_bullet_translation: list[int] = []
        self.__image_bytes_by_part_name: dict[str, list[int]] = {}
        self.__package: OpcPackageBase = package
        self.__document_part: OpcPackagePart = documentPart
        self.__styles_reader: 'DocxStylesReader' = stylesReader
        self.__numbering_reader: DocxNumberingReader = numberingReader
        self.__xml_reader: DocxXmlReader = DocxXmlReader(self.__document_part, loadOptions.warning_callback, WarningSource.Docx, complianceInfo)
        self.__para_to_comment_mapper: ParagraphToCommentMapper = ParagraphToCommentMapper()

    def add_alt_chunk(self, altChunk: DocxAltChunk) -> None:
        self.__alt_chunk_collection.append(altChunk)

    @property
    def alt_chunks(self) -> list[DocxAltChunk]:
        return self.__alt_chunk_collection

    @property
    def document_part(self) -> OpcPackagePart:
        return self.__document_part

    def find_comment_extensible(self, durableId: int) -> CommentExtensible:
        return self.para_to_comment_mapper.find_comment_extensible(durableId)

    def fix_list_style(self, list: List) -> None:
        style = self.document.styles.get_by_istd(list.list_def.list_style_istd, False)
        if style is not None and style.type_ == StyleType.List and style.istd != styleindex.NoList:
            style_list = self.document.lists.get_list_by_list_id(style.para_pr.list_id)

            terminal_style_list = self.get_terminal_list(style_list)
            if terminal_style_list is None:
                style.para_pr.list_id = list.list_id

            # WORDSNET-11410 MS Word removes reference to style from the list definition if
            # list definition of this style hasn't reference to the style.
            if style_list is not None and style_list.list_def.list_style_istd == styleindex.NoList:
                list.list_def.list_style_istd = styleindex.NoList

    def get_terminal_list(self, list: List) -> List:
        if list is None:
            return None

        if list.style is None:
            return list

        style_list = self.document.lists.get_list_by_list_id(list.style.para_pr.list_id)
        if style_list is None:
            return None

        if style_list.list_id == list.list_id:
            return list

        return self.get_terminal_list(style_list)

    def map_para_id_and_durable_id(self, paraId: int, durableId: int) -> None:
        self.para_to_comment_mapper.map_para_id_and_durable_id(paraId, durableId)

    def map_para_id_and_parent_para_id(self, paraId: int, paraIdParent: int, done: bool) -> None:
        self.para_to_comment_mapper.map_para_id_and_parent_para_id(paraId, paraIdParent, done)

    @property
    def package(self) -> OpcPackageBase:
        return self.__package

    @property
    def para_to_comment_mapper(self) -> ParagraphToCommentMapper:
        return self.__para_to_comment_mapper

    @property
    def picture_bullet_translation(self) -> list[int]:
        return self.__picture_bullet_translation

    @property
    def rel_types(self) -> DocxRelationshipTypes:
        if self.__rel_types is None:
            self.__rel_types = DocxRelationshipTypes(self.compliance_info.is_iso_strict)
        return self.__rel_types

    def update_comment_tree(self) -> None:
        self.para_to_comment_mapper.apply_comment_ex_data()
        self.para_to_comment_mapper.apply_comment_extensible_data()
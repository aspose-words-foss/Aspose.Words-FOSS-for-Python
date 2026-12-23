from __future__ import annotations
import uuid
from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
    from aspose.words_foss.model.buildingblocks.buildingblocktype import BuildingBlockType
    from aspose.words_foss.rw.docx.reader import docxbackgroundreader
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.docx.reader.docxnumberingreader import DocxNumberingReader
    from aspose.words_foss.rw.docx.reader.docxsectprreader import DocxSectPrReader
    from aspose.words_foss.rw.docx.reader.docxstoryreader import DocxStoryReader
    from aspose.words_foss.rw.docx.reader.docxstylesreader import DocxStylesReader
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
else:
    BuildingBlock = _lazy_import(globals(), 'BuildingBlock', 'aspose.words_foss.model.buildingblocks.buildingblock', 'BuildingBlock')
    BuildingBlockType = _lazy_import(globals(), 'BuildingBlockType', 'aspose.words_foss.model.buildingblocks.buildingblocktype', 'BuildingBlockType')
    docxbackgroundreader = _lazy_import(globals(), 'docxbackgroundreader', 'aspose.words_foss.rw.docx.reader', 'docxbackgroundreader')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')


class DocxGlossaryReader(DocxDocumentReaderBase):
    def __init__(self, package: OpcPackageBase, documentPart: OpcPackagePart, doc: GlossaryDocument, loadOptions: LoadOptions, complianceInfo: OoxmlComplianceInfo, stylesReader: DocxStylesReader, storyReader: DocxStoryReader, numberingReader: DocxNumberingReader, sectPrReader: DocxSectPrReader) -> None:
        super().__init__(package, documentPart, doc, loadOptions, complianceInfo, stylesReader, storyReader, numberingReader, sectPrReader)
        self.__glossary_doc: GlossaryDocument = doc
        self.__block: BuildingBlock = None

    def do_read(self) -> None:
        while self.xml_reader.read_child("glossaryDocument"):
            local_name = self.xml_reader.local_name
            if local_name == "background":
                docxbackgroundreader.read(self)
            elif local_name == "docParts":
                self.read_doc_parts()
            else:
                self.xml_reader.ignore_element()

    @property
    def is_equation_xml_reader(self) -> bool:
        return False

    def read_behaviors(self) -> None:
        while self.xml_reader.read_child("behaviors"):
            local_name = self.xml_reader.local_name
            if local_name == "behavior":
                self.__block.behavior = docxenum.docx_to_doc_part_behavior(self.xml_reader.read_val())
            else:
                self.xml_reader.ignore_element()

    def read_category(self) -> None:
        while self.xml_reader.read_child("category"):
            local_name = self.xml_reader.local_name
            if local_name == "gallery":
                self.__block.gallery = docxenum.docx_to_doc_part_gallery(self.xml_reader.read_val())
            elif local_name == "name":
                self.__block.set_category_safe(self.xml_reader.read_val())
            else:
                self.xml_reader.ignore_element()

    def read_doc_part(self) -> None:
        self.__block = BuildingBlock(self.__glossary_doc)
        self.add_and_push_container(self.__block)

        while self.xml_reader.read_child("docPart"):
            local_name = self.xml_reader.local_name
            if local_name == "docPartPr":
                self.read_doc_part_pr()
            elif local_name == "docPartBody":
                self.read_body(self.__glossary_doc)
                self.end_section()
            else:
                self.xml_reader.ignore_element()

        self.pop_container(NodeType.BuildingBlock)

    def read_doc_part_pr(self) -> None:
        while self.xml_reader.read_child("docPartPr"):
            local_name = self.xml_reader.local_name
            if local_name == "behaviors":
                self.read_behaviors()
            elif local_name == "category":
                self.read_category()
            elif local_name == "description":
                self.__block.description = self.xml_reader.read_val()
            elif local_name == "guid":
                self.__block.guid = str(uuid.UUID(self.xml_reader.read_val()))
            elif local_name == "name":
                self.read_name()
            elif local_name == "style":
                self.__block.style = self.xml_reader.read_val()
            elif local_name == "types":
                self.read_types()
            else:
                self.xml_reader.ignore_element()

    def read_doc_parts(self) -> None:
        while self.xml_reader.read_child("docParts"):
            local_name = self.xml_reader.local_name
            if local_name == "docPart":
                self.read_doc_part()
            else:
                self.xml_reader.ignore_element()

    def read_name(self) -> None:
        while self.xml_reader.move_to_next_attribute():
            local_name = self.xml_reader.local_name
            if local_name == "decorated":
                self.__block.decorated = self.xml_reader.value_as_bool
            elif local_name == "val":
                self.__block.set_name_safe(self.xml_reader.value)

    def read_types(self) -> None:
        is_all = False
        while self.xml_reader.move_to_next_attribute():
            local_name = self.xml_reader.local_name
            if local_name == "all":
                is_all = self.xml_reader.value_as_bool

        while self.xml_reader.read_child("types"):
            local_name = self.xml_reader.local_name
            if local_name == "type":
                self.__block.type_ = docxenum.docx_to_doc_part_type(self.xml_reader.read_val())
            else:
                self.xml_reader.ignore_element()

        if is_all:
            self.__block.type_ = BuildingBlockType.All
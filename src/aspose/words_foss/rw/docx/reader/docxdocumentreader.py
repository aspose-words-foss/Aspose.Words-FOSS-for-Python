from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.rw.docx.reader.docxstylesreader import DocxStylesReader
    from aspose.words_foss.rw.docx.reader.docxstoryreader import DocxStoryReader
    from aspose.words_foss.rw.docx.reader.docxnumberingreader import DocxNumberingReader
    from aspose.words_foss.rw.docx.reader.docxsectprreader import DocxSectPrReader
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.rw.docx.reader import docxbackgroundreader
    from aspose.words_foss.rw.docx.reader import docxreaderfactory
else:
    GlossaryDocument = _lazy_import(globals(), 'GlossaryDocument', 'aspose.words_foss.model.buildingblocks.glossarydocument', 'GlossaryDocument')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    docxbackgroundreader = _lazy_import(globals(), 'docxbackgroundreader', 'aspose.words_foss.rw.docx.reader', 'docxbackgroundreader')
    docxreaderfactory = _lazy_import(globals(), 'docxreaderfactory', 'aspose.words_foss.rw.docx.reader', 'docxreaderfactory')


class DocxDocumentReader(DocxDocumentReaderBase):
    def __init__(self, package: OpcPackageBase, documentPart: OpcPackagePart, doc: Document, loadOptions: LoadOptions, complianceInfo: OoxmlComplianceInfo, stylesReader: DocxStylesReader, storyReader: DocxStoryReader, numberingReader: DocxNumberingReader, sectPrReader: DocxSectPrReader) -> None:
        super().__init__(package, documentPart, doc, loadOptions, complianceInfo, stylesReader, storyReader, numberingReader, sectPrReader)
        self.__main_doc: Document = doc
        self.__story_reader: DocxStoryReader = storyReader

    def do_read(self) -> None:
        from aspose.words_foss.rw.docx.reader import docxcustomxmlpartreader
        from aspose.words_foss.rw.docx.reader.docxthemereader import DocxThemeReader
        from aspose.words_foss.rw.docx.reader import docxvbareader
        from aspose.words_foss.rw.docx.reader.docxcustomizationsreader import DocxCustomizationsReader

        docxcustomxmlpartreader.read(self, self.load_options.warning_callback)

        # WORDSNET-14302 Theme should be loaded before main document since it is needed for font resolution that occurs
        # on accessing the Font property of a run. The Font property may be called on reading/parsing fields.
        DocxThemeReader.read(self)

        self.read_document()
        self.resolve_markup()

        docxvbareader.read(self)
        DocxCustomizationsReader.read(self)

        self.read_glossary()
        self.validate_page_size()

    @property
    def document(self) -> Document:
        # Re-expose this as Document instead of DocumentBase.
        return self.__main_doc

    @property
    def is_equation_xml_reader(self) -> bool:
        return False

    def read_document(self) -> None:
        # WORDSNET-6928 It will be needed to determine whether we should trim leading and trailing white-spaces from runs.
        self.preserve_space = (self.xml_reader.read_attribute("space", "") == "preserve")

        while self.xml_reader.read_child("document"):
            local_name = self.xml_reader.local_name
            if local_name == "background":
                docxbackgroundreader.read(self)
            elif local_name == "body":
                self.read_body(self.__main_doc)
            else:
                self.resilient_body_read()
        self.end_section()

    def read_glossary(self) -> None:
        glossary_part = self.get_part_by_relationship_type(self.document_part, self.rel_types.glossary_document)
        if glossary_part is None:
            return

        self.__main_doc.glossary_document = GlossaryDocument()
        glossary_reader = docxreaderfactory.create_glossary_reader(
            self.package, glossary_part, self.__main_doc.glossary_document, self.load_options, self.__main_doc.compliance_info)
        glossary_reader.read()
        glossary_reader.resolve_markup()

    def resilient_body_read(self) -> None:
        # Document can contain some content outside body, if such content encountered before body,
        # we should start a new section.
        self.start_section(self.__main_doc)

        # Read content outside body into the current section.
        self.__story_reader.read_child(self)

    def validate_page_size(self) -> None:
        # WORDSNET-20656 We need to truncate page size if it's too big.
        # The spec says that the maximum page size is 31680 twips, but Word actually
        # truncates it to 61056 twips (3052.8 points), so do we.

        maximum_size = 3052.8

        for section in self.document.sections:
            if section.page_setup.page_width > maximum_size:
                section.page_setup.page_width = maximum_size
                self.warn(WarningType.MinorFormattingLoss, WarningSource.Docx, "PageWidth has been truncated.")

            if section.page_setup.page_height > maximum_size:
                section.page_setup.page_height = maximum_size
                self.warn(WarningType.MinorFormattingLoss, WarningSource.Docx, "PageHeight has been truncated.")
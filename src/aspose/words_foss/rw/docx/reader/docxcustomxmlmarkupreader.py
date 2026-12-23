from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import warningstrings
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DocxCustomXmlMarkupReader:
    @overload
    def __init__(self, inlineReader: 'DocxInlineReader', level: MarkupLevel, /) -> None: ...
    @overload
    def __init__(self, inlineReader: 'DocxInlineReader', level: MarkupLevel, objPr: TablePr, /) -> None: ...
    def __init__(self, inlineReader: 'DocxInlineReader', level: MarkupLevel, objPr: TablePr = ..., /) -> None:
        if objPr is Ellipsis:
            objPr = None
        self.__inline_reader: 'DocxInlineReader' = inlineReader
        self.__level: MarkupLevel = level
        self.__obj_pr: TablePr = objPr

    def read(self, reader: NrxDocumentReaderBase) -> None:
        # WORDSNET-10749 CustomXml is no longer supported.
        reader.warn(WarningType.DataLoss, WarningSource.Docx, warningstrings.ViolationI4I)

        xml_reader = reader.xml_reader

        # Read elements.
        xml_reader.move_to_element()
        while xml_reader.read_child("customXml"):
            if xml_reader.local_name == "customXmlPr":
                # WORDSNET-10749 We are not reading CustomXml now and should skip reading its properties too.
                pass
            else:
                self.read_custom_xml_content(reader)

    def read_custom_xml_content(self, reader: NrxDocumentReaderBase) -> None:
        if self.__level == MarkupLevel.Inline:
            self.__inline_reader.read_child(reader)
        elif self.__level == MarkupLevel.Block:
            from aspose.words_foss.rw.docx.reader import docxreaderfactory
            docxreaderfactory.story_reader().read_child(reader)
        elif self.__level == MarkupLevel.Row:
            from aspose.words_foss.rw.docx.reader import docxtablereader
            docxtablereader.read_child(reader, self.__obj_pr)
        elif self.__level == MarkupLevel.Cell:
            from aspose.words_foss.rw.docx.reader import docxrowreader
            docxrowreader.read_child(reader, self.__obj_pr)
        else:
            raise InvalidOperationException("Unexpected custom XML markup level.")
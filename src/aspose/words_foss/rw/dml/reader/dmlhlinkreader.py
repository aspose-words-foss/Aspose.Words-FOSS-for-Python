from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlhlink import DmlHlink
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    DmlHlink = _lazy_import(globals(), 'DmlHlink', 'aspose.words_foss.model.drawing.core.dml.dmlhlink', 'DmlHlink')


class DmlHlinkReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        self.__document_reader: DocxDocumentReaderBase = reader
        self.__xml_reader: NrxXmlReader = reader.xml_reader

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> DmlHlink:
        hlink_reader = DmlHlinkReader(reader)
        return hlink_reader.read_core()

    def read_core(self) -> DmlHlink:
        tag_name = self.__xml_reader.local_name

        hlink = DmlHlink()

        # Read attributes.
        while self.__xml_reader.move_to_next_attribute():
            attr_name = self.__xml_reader.local_name
            if attr_name == "id":
                hlink.id = self.__document_reader.get_relationship_target(self.__xml_reader.value)
            elif attr_name == "tgtFrame":
                hlink.target_frame = self.__xml_reader.value
            elif attr_name == "tooltip":
                hlink.tooltip = self.__xml_reader.value
            else:
                # "action", "endSnd", "highlightClick", "history", "invalidUrl" and the rest.
                DmlReaderBase.warn_unexpected(self.__xml_reader)

        # Read elements.
        while self.__xml_reader.read_child(tag_name):
            elem_name = self.__xml_reader.local_name
            if elem_name == "extLst":
                hlink.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                # "snd" and the rest.
                DmlReaderBase.warn_not_supported_and_ignore_element(self.__xml_reader)

        return hlink
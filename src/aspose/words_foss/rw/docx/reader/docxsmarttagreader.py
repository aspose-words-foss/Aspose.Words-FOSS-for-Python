from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.markup.smarttag import SmartTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.markup.customxmlproperty import CustomXmlProperty
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CustomXmlProperty = _lazy_import(globals(), 'CustomXmlProperty', 'aspose.words_foss.model.markup.customxmlproperty', 'CustomXmlProperty')


class DocxSmartTagReader:
    def __init__(self) -> None:
        self.__inline_reader: 'DocxInlineReader' = None

    def read(self, reader: NrxDocumentReaderBase) -> None:
        smart_tag = SmartTag(reader.document)
        reader.add_and_push_container(smart_tag)

        # Read attributes.
        xml_reader = reader.xml_reader
        while xml_reader.move_to_next_attribute():
            if xml_reader.local_name == "element":
                smart_tag.element = xml_reader.value
            elif xml_reader.local_name == "uri":
                smart_tag.uri = xml_reader.value
            # Do nothing otherwise.

        # Read elements.
        xml_reader.move_to_element()
        while xml_reader.read_child("smartTag"):
            if xml_reader.local_name == "smartTagPr":
                self.read_smart_tag_pr(xml_reader, smart_tag)
            else:
                self.__inline_reader.read_child(reader)

        reader.pop_container(NodeType.SmartTag)

    @staticmethod
    def read_attr(partReader: AnyXmlReader, smartTag: SmartTag) -> None:
        name = ""
        uri = ""
        val = ""

        while partReader.move_to_next_attribute():
            if partReader.local_name == "name":
                name = partReader.value
            elif partReader.local_name == "uri":
                uri = partReader.value
            elif partReader.local_name == "val":
                val = partReader.value
            # Do nothing otherwise.

        if stringutil.has_chars(name):
            smartTag.properties.add_safe(CustomXmlProperty(name, uri, val))

    @staticmethod
    def read_smart_tag_pr(partReader: AnyXmlReader, smartTag: SmartTag) -> None:
        while partReader.read_child("smartTagPr"):
            if partReader.local_name == "attr":
                DocxSmartTagReader.read_attr(partReader, smartTag)
            else:
                partReader.ignore_element()

    def set_inline_reader(self, inlineReader: 'DocxInlineReader') -> None:
        self.__inline_reader = inlineReader
from __future__ import annotations

import copy

from dotnet.exceptions import XmlException
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import arrayutil
    from aspose.foundation.crypto import crc32xfer
    from aspose.foundation.xml import xmlutilpal
    from aspose.words_foss.model.markup.customxmlschemacollection import CustomXmlSchemaCollection
    from dotnet.encoding import MemoryStream
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    crc32xfer = _lazy_import(globals(), 'crc32xfer', 'aspose.foundation.crypto', 'crc32xfer')
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')
    CustomXmlSchemaCollection = _lazy_import(globals(), 'CustomXmlSchemaCollection', 'aspose.words_foss.model.markup.customxmlschemacollection', 'CustomXmlSchemaCollection')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')


class CustomXmlPart:
    def __init__(self) -> None:
        self.__id: str = ""
        self.__schemas: CustomXmlSchemaCollection = CustomXmlSchemaCollection()
        self.__data: list[int] = arrayutil.EmptyByteArray

    def clone(self) -> CustomXmlPart:
        # Shallow copy some fields.
        lhs = copy.copy(self)

        # Deep copy others.
        lhs.__schemas = self.__schemas.clone()

        return lhs

    @property
    def data(self) -> list[int]:
        return self.__data

    @data.setter
    def data(self, value: list[int]) -> None:
        if isinstance(value, (bytes, bytearray, memoryview)):
            value = list(value)
        argumentutil.check_not_null(value, "data")
        self.__data = value

    @property
    def data_checksum(self) -> int:
        return crc32xfer.get_crc(self.__data)

    @property
    def id(self) -> str:
        return self.__id

    @id.setter
    def id(self, value: str) -> None:
        argumentutil.check_not_null(value, "id")
        self.__id = value

    @property
    def schemas(self) -> CustomXmlSchemaCollection:
        return self.__schemas

    def validate_custom_xml_data(self) -> bool:
        is_xml_valid = True

        if len(self.data) > 0:
            with MemoryStream(self.data, False) as ms:
                try:
                    # Custom XML data properties can contain XML schemas that are associated with the custom XML data
                    # part, however decided to skip validating XML according to schemas for a while (see section
                    # "7.5 Custom XML Data Properties" of the OOXML spec).
                    reader = xmlutilpal.create_xml_text_reader(ms)
                    while reader.read():
                        # Read all data.
                        pass
                except XmlException:
                    is_xml_valid = False

        return is_xml_valid

    data = _api.as_bytes(data)

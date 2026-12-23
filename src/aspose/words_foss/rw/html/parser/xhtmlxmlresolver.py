from __future__ import annotations
import typing
from typing import Any

from dotnet.xml import XmlResolver
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss import resourceutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.io import streamutil
    from dotnet.encoding import MemoryStream
    from dotnet.xml import Uri
    from dotnet.xml import XmlNodeType
else:
    resourceutil = _lazy_import(globals(), 'resourceutil', 'aspose.words_foss', 'resourceutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    XmlNodeType = _lazy_import(globals(), 'XmlNodeType', 'dotnet.xml', 'XmlNodeType')


class XhtmlXmlResolver(XmlResolver):
    def __init__(self) -> None:
        super().__init__()
        self.__inside_element_node: bool = False
        self.__credentials: Any = None

    @property
    def credentials(self) -> Any:
        return self.__credentials

    @credentials.setter
    def credentials(self, value: Any) -> None:
        self.__credentials = value

    def get_entity(self, absoluteUri: Uri, role: str, ofObjectToReturn: type) -> object:
        if ofObjectToReturn == typing.IO[bytes]:
            # The XHTML entity may be resolved during parsing the DocumentType node as well as during parsing Element nodes.
            # If the XHTML entity is resolved during the Element node then it is an external entity.
            # Like Adobe Digital Editions, we don't support external entities and resolve them to empty strings.
            if self.__inside_element_node:
                return MemoryStream([], False)

            uri = absoluteUri.to_string()

            # If XML parser resolves XHTML 1.1 DTD resource then we return all XHTML entities.
            # XHTML doctype declarations list: https://www.w3.org/QA/2002/04/valid-dtd-list.html
            if (uri == "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd" or
                    uri == "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd" or
                    uri == "http://www.w3.org/TR/xhtml1/DTD/xhtml1-frameset.dtd" or
                    uri == "http://www.w3.org/TR/xhtml11/DTD/xhtml11.dtd" or
                    uri == "http://www.w3.org/TR/xhtml-basic/xhtml-basic11.dtd"):
                with resourceutil.fetch_resource_stream("Aspose.Words.Resources.XhtmlEntities.dtd") as stream:
                    xhtml_dtd = streamutil.copy_stream_to_byte_array(stream)

                # We return a read-only stream, because we don't want the calling code to modify the content of DTD.
                return MemoryStream(xhtml_dtd, False)

            # The XML parser first tries to load the XHTML DTD using the public identifier. It appends the public
            # identifier to the base URL of the XHTML document and passes an URL like
            # "file:///C:/Users/Username/AppData/Local/Temp/-/W3C/DTD%20XHTML%201.1/EN".
            # We return null if we detect that the XML parser passed the public identifier. This makes the XML parser
            # try to load XHTML DTD using the system identifier (an URI). If we don't return null here, the XML parser
            # won't use the system identifier and won't load the DTD at all.
            # Note that public identifiers are case-insensitive.
            if stringutil.index_of_ignore_case(uri, "-/W3C/DTD XHTML") >= 0:
                return None

            # It is an unknown entity in the DocumentType node.
            # Resolve it to an empty string.
            return MemoryStream([], False)

        return None

    def set_current_node_type(self, nodeType: XmlNodeType) -> None:
        self.__inside_element_node = nodeType == XmlNodeType.Element
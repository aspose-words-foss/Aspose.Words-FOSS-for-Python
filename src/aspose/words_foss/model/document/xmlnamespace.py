from __future__ import annotations

import copy
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document


class XmlNamespace:
    def __init__(self, uri: str, manifestLocation: str, schemaLanguage: str, schemaLocation: str) -> None:
        argumentutil.check_has_chars(uri, "uri")

        self.__uri = uri
        self.__manifest_location = manifestLocation
        self.__schema_language = schemaLanguage
        self.__schema_location = schemaLocation

    def attach_to_document(self, doc: Document) -> None:
        # AM. VBA like method. http://msdn.microsoft.com/en-us/library/office/ff191784.aspx Not sure this is really needed.
        doc.xml_namespaces.add(self)
        doc.xml_schema_references.add(self)

    def clone(self) -> XmlNamespace:
        return copy.copy(self)

    @property
    def manifest_location(self) -> str:
        return self.__manifest_location

    @property
    def schema_language(self) -> str:
        return self.__schema_language

    @property
    def schema_location(self) -> str:
        return self.__schema_location

    @property
    def uri(self) -> str:
        return self.__uri
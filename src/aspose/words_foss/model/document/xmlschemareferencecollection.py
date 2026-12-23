from __future__ import annotations
from typing import TYPE_CHECKING, Iterator, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.xmlschemareference import XmlSchemaReference
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    XmlSchemaReference = _lazy_import(globals(), 'XmlSchemaReference', 'aspose.words_foss.model.document.xmlschemareference', 'XmlSchemaReference')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.xmlnamespace import XmlNamespace


class XmlSchemaReferenceCollection:
    def __init__(self) -> None:
        self.__items: SortedStringListGeneric[XmlSchemaReference] = SortedStringListGeneric()

    @overload
    def add(self, uri: str, location: str, /) -> None: ...
    @overload
    def add(self, xmlNamespace: "XmlNamespace", /) -> None: ...
    def add(self, uri: "str | XmlNamespace", location: str = ..., /) -> None:
        if location is ...:
            xml_namespace = uri
            self.add(xml_namespace.uri, xml_namespace.manifest_location)
            return
        argumentutil.check_has_chars(uri, "uri")
        if self.__items.contains_key(uri):
            raise InvalidOperationException("Document already has attached schema with such Uri.")
        self.__items.add(uri, XmlSchemaReference(uri, location))

    def clear(self) -> None:
        for key in list(self.__items.keys):
            self.__items.remove(key)

    def clone(self) -> "XmlSchemaReferenceCollection":
        lhs = XmlSchemaReferenceCollection()
        for xml_schema_reference in self:
            lhs.add(xml_schema_reference.uri, xml_schema_reference.location)
        return lhs

    @property
    def count(self) -> int:
        return self.__items.count

    def get_enumerator(self) -> Iterator[XmlSchemaReference]:
        return iter(self.__items.values)

    def __iter__(self):
        return iter(self.get_enumerator())

    def remove(self, uri: str) -> None:
        self.__items.remove(uri)

    def remove_at(self, index: int) -> None:
        self.__items.remove(self.__items.keys[index])

    def __getitem__(self, index: int) -> XmlSchemaReference:
        return self.__items.values[index]
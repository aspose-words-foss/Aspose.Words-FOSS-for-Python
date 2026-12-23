from __future__ import annotations

from typing import Iterator, overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.xml import xmlutilpal
    from aspose.words_foss.model.markup.customxmlpart import CustomXmlPart
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')
    CustomXmlPart = _lazy_import(globals(), 'CustomXmlPart', 'aspose.words_foss.model.markup.customxmlpart', 'CustomXmlPart')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class CustomXmlPartCollection:
    CitationSourcesElementName: str = "b:Sources"

    def __init__(self) -> None:
        self.__items: list[CustomXmlPart] = []
        self.__data_store_raw: list[int] | None = None

    @overload
    def add(self, part: CustomXmlPart, /) -> None: ...

    @overload
    def add(self, id: str, xml: str, /) -> CustomXmlPart: ...

    def add(self, part: CustomXmlPart | str, xml: str = ..., /) -> None | CustomXmlPart:
        if xml is ...:
            self.__items.append(part)
            return None
        new_part = CustomXmlPart()
        new_part.id = part
        new_part.data = Encoding.UTF8.get_bytes(xml)
        self.__items.append(new_part)
        return new_part

    def clear(self) -> None:
        self.__items.clear()
        self.data_store_raw = None

    def clone(self) -> CustomXmlPartCollection:
        # We don't have derived classes therefore we can simply create a new object, don't memberwise clone.
        lhs = CustomXmlPartCollection()
        for item in self:
            lhs.add(item.clone())
        if self.data_store_raw is not None:
            source = self.data_store_raw
            copied = [0] * len(source)
            copied[0:len(source)] = source
            lhs.data_store_raw = copied
        return lhs

    def contains(self, item: CustomXmlPart) -> bool:
        return item in self.__items

    @property
    def count(self) -> int:
        return len(self.__items)

    @property
    def data_store_raw(self) -> list[int]:
        return self.__data_store_raw

    @data_store_raw.setter
    def data_store_raw(self, value: list[int]) -> None:
        self.__data_store_raw = value

    def get_by_id(self, id: str) -> CustomXmlPart:
        for part in self.__items:
            if part.id == id:
                return part
        return None

    def get_citation_sources(self) -> CustomXmlPart:
        for xml_part in self.__items:
            # WORDSNET-28059 Resilience against zero length xml part.
            if not arrayutil.has_data(xml_part.data):
                continue
            with MemoryStream(xml_part.data) as stream:
                document = xmlutilpal.load_xml(stream, True)
                root = document.getroot()
                if root is not None and root.xpath("name()") == self.CitationSourcesElementName:
                    return xml_part
        return None

    def get_enumerator(self) -> Iterator[CustomXmlPart]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[CustomXmlPart]:
        return iter(self.get_enumerator())

    def remove_at(self, index: int) -> None:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        del self.__items[index]

    def __getitem__(self, index: int) -> CustomXmlPart:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        return self.__items[index]

    def __setitem__(self, index: int, value: CustomXmlPart) -> None:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException()
        self.__items[index] = value


from inspect import getattr_static as _static

CustomXmlPartCollection.add = _api.keywords(_static(CustomXmlPartCollection, 'add'), False, [['part'], ['id', 'xml']])

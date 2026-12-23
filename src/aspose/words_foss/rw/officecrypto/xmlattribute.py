from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


def _utf16_units(text: str) -> list[int]:
    data = text.encode("utf-16-le", "surrogatepass")
    return [data[i] | (data[i + 1] << 8) for i in range(0, len(data), 2)]


def _compare_ordinal(first: str | None, second: str | None) -> int:
    if first is second:
        return 0
    if first is None:
        return -1
    if second is None:
        return 1
    units_first = _utf16_units(first)
    units_second = _utf16_units(second)
    for unit_first, unit_second in zip(units_first, units_second):
        if unit_first != unit_second:
            return unit_first - unit_second
    return len(units_first) - len(units_second)


class XmlAttribute:
    @overload
    def __init__(self, reader: AnyXmlReader, /) -> None: ...
    @overload
    def __init__(self, name: str, value: str, /) -> None: ...
    def __init__(self, reader: AnyXmlReader | str, value: str = ..., /) -> None:
        if isinstance(reader, str):
            name, text, namespace_uri, prefix = reader, value, None, None
        else:
            name, text, namespace_uri, prefix = (
                reader.name,
                reader.value,
                reader.namespace_uri,
                reader.prefix,
            )
        self.__name: str = name
        self.__value: str = text
        self.__namespace_uri: str = namespace_uri
        self.__prefix: str = prefix

    def compare_as_attribute(self, otherAttr: XmlAttribute) -> int:
        if self.namespace_uri == otherAttr.namespace_uri:
            return _compare_ordinal(self.name, otherAttr.name)

        if stringutil.has_chars(self.namespace_uri):
            if not stringutil.has_chars(otherAttr.namespace_uri):
                return 1
            return _compare_ordinal(self.namespace_uri, otherAttr.namespace_uri)
        if stringutil.has_chars(otherAttr.namespace_uri):
            return -1

        return 0

    def compare_as_namespace(self, otherNamespace: XmlAttribute) -> int:
        names_compare = _compare_ordinal(self.name, otherNamespace.name)
        if names_compare != 0:
            return names_compare
        return _compare_ordinal(self.value, otherNamespace.value)

    def compare_to(self, otherXmlAttribute: XmlAttribute) -> int:
        if self.is_namespace:
            return self.compare_as_namespace(otherXmlAttribute)
        return self.compare_as_attribute(otherXmlAttribute)

    def equals(self, otherXmlAttribute: XmlAttribute) -> bool:
        return self.compare_to(otherXmlAttribute) == 0


    def exists(self, items: list[XmlAttribute]) -> bool:
        for attr in items:
            if self.equals(attr):
                return True
        return False

    @property
    def is_namespace(self) -> bool:
        xmlns = "xmlns"
        return (self.__prefix == xmlns) or (self.__name == xmlns)

    @property
    def name(self) -> str:
        return self.__name

    @property
    def namespace_uri(self) -> str:
        return self.__namespace_uri

    @property
    def value(self) -> str:
        return self.__value
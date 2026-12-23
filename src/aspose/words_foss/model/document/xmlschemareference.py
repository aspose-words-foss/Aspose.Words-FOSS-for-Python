from __future__ import annotations

import copy


class XmlSchemaReference:
    def __init__(self, uri: str, location: str) -> None:
        self.__uri: str = uri
        self.__location: str = location

    def clone(self) -> XmlSchemaReference:
        return copy.copy(self)

    @property
    def location(self) -> str:
        return self.__location

    @property
    def uri(self) -> str:
        return self.__uri
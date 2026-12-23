from __future__ import annotations

from dotnet.xml.xmlnametable import XmlNameTable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')


class NameTable(XmlNameTable):

    def __init__(self) -> None:
        self._entries: dict[str, str] = {}

    def add(self, key: str) -> str:
        if key is None:
            raise ArgumentNullException("key")
        return self._entries.setdefault(key, key)

    def get(self, value: str) -> str | None:
        if value is None:
            raise ArgumentNullException("value")
        if not value:
            return ""
        return self._entries.get(value)

from __future__ import annotations

from dotnet.xml._names import NS_XML, NS_XMLNS, XML, XMLNS
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.xml import _messages
    from dotnet.xml.xmlnamespacescope import XmlNamespaceScope
    from dotnet.xml.xmlnametable import XmlNameTable
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    _messages = _lazy_import(globals(), '_messages', 'dotnet.xml', '_messages')
    XmlNamespaceScope = _lazy_import(globals(), 'XmlNamespaceScope', 'dotnet.xml.xmlnamespacescope', 'XmlNamespaceScope')

_NONE = -1


class _Declaration:

    __slots__ = ("prefix", "uri", "scope_id", "previous")

    def __init__(self, prefix: str, uri: str, scope_id: int, previous: int) -> None:
        self.prefix = prefix
        self.uri = uri
        self.scope_id = scope_id
        self.previous = previous


class _Slots:

    def __init__(self) -> None:
        self._slots: list[tuple[str, str] | None] = []
        self._where: dict[str, int] = {}
        self._free: list[int] = []

    def set(self, prefix: str, uri: str) -> None:
        index = self._where.get(prefix)
        if index is not None:
            self._slots[index] = (prefix, uri)
        elif self._free:
            index = self._free.pop()
            self._slots[index] = (prefix, uri)
            self._where[prefix] = index
        else:
            self._where[prefix] = len(self._slots)
            self._slots.append((prefix, uri))

    def remove(self, prefix: str) -> None:
        index = self._where.pop(prefix, None)
        if index is not None:
            self._slots[index] = None
            self._free.append(index)

    def items(self) -> dict[str, str]:
        return dict(slot for slot in self._slots if slot is not None)


class XmlNamespaceManager:

    def __init__(self, name_table: XmlNameTable) -> None:
        self._name_table = name_table
        xml = name_table.add(XML)
        xmlns = name_table.add(XMLNS)
        empty = name_table.add("")
        self._decls = [
            _Declaration(empty, empty, -1, _NONE),
            _Declaration(xmlns, name_table.add(NS_XMLNS), -1, _NONE),
            _Declaration(xml, name_table.add(NS_XML), 0, _NONE),
        ]
        self._latest = {decl.prefix: index for index, decl in enumerate(self._decls)}
        self._scope_id = 1

    def add_namespace(self, prefix: str, uri: str) -> None:
        if prefix is None:
            raise ArgumentNullException("prefix")
        if uri is None:
            raise ArgumentNullException("uri")
        prefix = self._name_table.add(prefix)
        uri = self._name_table.add(uri)
        if prefix == XML and uri != NS_XML:
            raise ArgumentException(_messages.XML_XML_PREFIX)
        if prefix == XMLNS:
            raise ArgumentException(_messages.XML_XMLNS_PREFIX)
        index = self._latest.get(prefix, _NONE)
        previous = _NONE
        if index != _NONE:
            if self._decls[index].scope_id == self._scope_id:
                self._decls[index].uri = uri
                return
            previous = index
        self._decls.append(_Declaration(prefix, uri, self._scope_id, previous))
        self._latest[prefix] = len(self._decls) - 1

    def _push_scope(self) -> None:
        self._scope_id += 1

    def _pop_scope(self) -> bool:
        if self._scope_id == 1:
            return False
        decls = self._decls
        while decls[-1].scope_id == self._scope_id:
            decl = decls.pop()
            self._latest[decl.prefix] = decl.previous
        self._scope_id -= 1
        return True

    def _lookup_namespace(self, prefix: str) -> str | None:
        index = self._latest.get(prefix, _NONE)
        return None if index == _NONE else self._decls[index].uri

    def _get_namespaces_in_scope(self, scope: XmlNamespaceScope) -> dict[str, str]:
        decls = self._decls
        first = 0
        if scope == XmlNamespaceScope.All:
            first = 2
        elif scope == XmlNamespaceScope.ExcludeXml:
            first = 3
        elif scope == XmlNamespaceScope.Local:
            first = len(decls) - 1
            while decls[first].scope_id == self._scope_id:
                first -= 1
            first += 1
        slots = _Slots()
        for decl in decls[first:]:
            if decl.uri or decl.prefix or scope == XmlNamespaceScope.Local:
                slots.set(decl.prefix, decl.uri)
            else:
                slots.remove(decl.prefix)
        return slots.items()

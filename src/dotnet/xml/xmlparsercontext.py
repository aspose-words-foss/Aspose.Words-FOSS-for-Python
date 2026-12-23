from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.exceptions import XmlException
    from dotnet.xml import _messages
    from dotnet.xml.xmlnamespacemanager import XmlNamespaceManager
    from dotnet.xml.xmlnametable import XmlNameTable
    from dotnet.xml.xmlspace import XmlSpace
else:
    XmlException = _lazy_import(globals(), 'XmlException', 'dotnet.exceptions', 'XmlException')
    _messages = _lazy_import(globals(), '_messages', 'dotnet.xml', '_messages')
    XmlSpace = _lazy_import(globals(), 'XmlSpace', 'dotnet.xml.xmlspace', 'XmlSpace')


class XmlParserContext:

    def __init__(self, nt: XmlNameTable | None, nsMgr: XmlNamespaceManager | None, *args) -> None:
        if len(args) in (2, 3):
            args = (None, None, None, None, "", *args)
        doc_type_name, pub_id, sys_id, internal_subset, base_uri, xml_lang, xml_space = args[:7]
        if nsMgr is not None:
            if nt is None:
                nt = nsMgr._name_table
            elif nt is not nsMgr._name_table:
                raise XmlException(_messages.XML_NOT_SAME_NAMETABLE, "")
        self._name_table = nt
        self._namespace_manager = nsMgr
        self._doc_type_name = "" if doc_type_name is None else doc_type_name
        self._public_id = "" if pub_id is None else pub_id
        self._system_id = "" if sys_id is None else sys_id
        self._internal_subset = "" if internal_subset is None else internal_subset
        self._base_uri = "" if base_uri is None else base_uri
        self._xml_lang = "" if xml_lang is None else xml_lang
        self._xml_space = XmlSpace(xml_space)
        self._encoding: Encoding | None = args[7] if len(args) > 7 else None

    @property
    def name_table(self) -> XmlNameTable | None:
        return self._name_table

    @name_table.setter
    def name_table(self, value: XmlNameTable | None) -> None:
        self._name_table = value

    @property
    def namespace_manager(self) -> XmlNamespaceManager | None:
        return self._namespace_manager

    @namespace_manager.setter
    def namespace_manager(self, value: XmlNamespaceManager | None) -> None:
        self._namespace_manager = value

    @property
    def doc_type_name(self) -> str:
        return self._doc_type_name

    @doc_type_name.setter
    def doc_type_name(self, value: str | None) -> None:
        self._doc_type_name = "" if value is None else value

    @property
    def public_id(self) -> str:
        return self._public_id

    @public_id.setter
    def public_id(self, value: str | None) -> None:
        self._public_id = "" if value is None else value

    @property
    def system_id(self) -> str:
        return self._system_id

    @system_id.setter
    def system_id(self, value: str | None) -> None:
        self._system_id = "" if value is None else value

    @property
    def internal_subset(self) -> str:
        return self._internal_subset

    @internal_subset.setter
    def internal_subset(self, value: str | None) -> None:
        self._internal_subset = "" if value is None else value

    @property
    def base_uri(self) -> str:
        return self._base_uri

    @base_uri.setter
    def base_uri(self, value: str | None) -> None:
        self._base_uri = "" if value is None else value

    @property
    def xml_lang(self) -> str:
        return self._xml_lang

    @xml_lang.setter
    def xml_lang(self, value: str | None) -> None:
        self._xml_lang = "" if value is None else value

    @property
    def xml_space(self) -> XmlSpace:
        return self._xml_space

    @xml_space.setter
    def xml_space(self, value: XmlSpace) -> None:
        self._xml_space = value

    @property
    def encoding(self) -> Encoding | None:
        return self._encoding

    @encoding.setter
    def encoding(self, value: Encoding | None) -> None:
        self._encoding = value

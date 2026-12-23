from __future__ import annotations
import datetime
from typing import TYPE_CHECKING, overload

from lxml import etree

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.crypto import crc32xfer
else:
    crc32xfer = _lazy_import(globals(), 'crc32xfer', 'aspose.foundation.crypto', 'crc32xfer')

if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
    from aspose.words_foss.model.markup.sdt.xmlmapping import XmlMapping


def _cache_key(store_item_id: str, x_path: str) -> str:
    # string.Format("{0}{1}", ...) writes a null argument as the empty string
    return ("" if store_item_id is None else store_item_id) + ("" if x_path is None else x_path)


class XmlMappingContext:
    def __init__(self) -> None:
        self.CustomTimeZone: datetime.tzinfo = datetime.datetime.now().astimezone().tzinfo
        self.__xml_cache: dict[str, etree._ElementTree] = {}
        self.__store_item_checksum_cache: dict[str, str] = {}
        self.__x_path_cache: dict[str, list[etree._Element]] = {}
        self.__inner_tags: "list[StructuredDocumentTag]" = []

    @overload
    def add(self, storeItemId: str, xPath: str, xmlNodes: list[etree._Element], /) -> None: ...
    @overload
    def add(self, storeItemId: str, xmlDocument: etree._ElementTree, /) -> etree._ElementTree: ...
    def add(self, storeItemId: str, xPath: str | etree._ElementTree, xmlNodes: list[etree._Element] = ..., /) -> None | etree._ElementTree:
        if xmlNodes is ...:
            xml_document = xPath
            if storeItemId in self.__xml_cache:
                raise ValueError(f"An item with the same key has already been added. Key: {storeItemId}")
            self.__xml_cache[storeItemId] = xml_document
            return xml_document
        cache_key = _cache_key(storeItemId, xPath)
        if cache_key in self.__x_path_cache:
            raise ValueError(f"An item with the same key has already been added. Key: {cache_key}")
        self.__x_path_cache[cache_key] = xmlNodes
        return None

    def contains_x_path(self, storeItemId: str, xPath: str) -> bool:
        cache_key = _cache_key(storeItemId, xPath)
        return cache_key in self.__x_path_cache

    def contains_xml_document(self, storeItemId: str) -> bool:
        return storeItemId in self.__xml_cache

    @overload
    def get(self, storeItemId: str, /) -> etree._ElementTree: ...
    @overload
    def get(self, storeItemId: str, xPath: str, /) -> list[etree._Element]: ...
    def get(self, storeItemId: str, xPath: str = ..., /) -> etree._ElementTree | list[etree._Element]:
        if xPath is ...:
            if storeItemId in self.__xml_cache:
                return self.__xml_cache[storeItemId]
            return None
        cache_key = _cache_key(storeItemId, xPath)
        return self.__x_path_cache[cache_key]

    def get_store_item_checksum(self, xmlMapping: "XmlMapping") -> str:
        # WORDSNET-23673 Missing CustomXmlPart.
        if xmlMapping.custom_xml_part is None:
            return None

        store_item_id = xmlMapping.store_item_id

        if store_item_id not in self.__store_item_checksum_cache:
            checksum = crc32xfer.get_base_64_string(xmlMapping.custom_xml_part.data)
            self.__store_item_checksum_cache[store_item_id] = checksum

        return self.__store_item_checksum_cache[store_item_id]

    @property
    def inner_tags(self) -> list["StructuredDocumentTag"]:
        return self.__inner_tags

    def remove(self, storeItemId: str) -> None:
        if storeItemId in self.__xml_cache:
            del self.__xml_cache[storeItemId]

        if storeItemId in self.__store_item_checksum_cache:
            del self.__store_item_checksum_cache[storeItemId]

        if len(self.__x_path_cache) > 0:
            items_to_remove: list[str] = []
            for key in self.__x_path_cache.keys():
                if key.startswith(storeItemId):
                    items_to_remove.append(key)

            for key in items_to_remove:
                del self.__x_path_cache[key]
from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.webextensions.enums.webextensionstoretype import WebExtensionStoreType
else:
    WebExtensionStoreType = _lazy_import(globals(), 'WebExtensionStoreType', 'aspose.words_foss.model.webextensions.enums.webextensionstoretype', 'WebExtensionStoreType')


class WebExtensionReference:
    def __init__(self) -> None:
        self.__id = None
        self.__store = None
        self.__store_type = WebExtensionStoreType(0)
        self.__version = None

    @property
    def id(self) -> str:
        return self.__id

    @id.setter
    def id(self, value: str) -> None:
        self.__id = value

    @property
    def store(self) -> str:
        return self.__store

    @store.setter
    def store(self, value: str) -> None:
        self.__store = value

    @property
    def store_type(self) -> WebExtensionStoreType:
        return self.__store_type

    @store_type.setter
    def store_type(self, value: WebExtensionStoreType) -> None:
        self.__store_type = value

    @property
    def version(self) -> str:
        return self.__version

    @version.setter
    def version(self, value: str) -> None:
        self.__version = value
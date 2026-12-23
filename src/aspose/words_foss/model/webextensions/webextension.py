from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblip import DmlBlip
    from aspose.words_foss.model.webextensions.collections.webextensionbindingcollection import WebExtensionBindingCollection
    from aspose.words_foss.model.webextensions.collections.webextensionpropertycollection import WebExtensionPropertyCollection
    from aspose.words_foss.model.webextensions.webextensionreference import WebExtensionReference
    from aspose.words_foss.model.webextensions.collections.webextensionreferencecollection import WebExtensionReferenceCollection
else:
    WebExtensionBindingCollection = _lazy_import(globals(), 'WebExtensionBindingCollection', 'aspose.words_foss.model.webextensions.collections.webextensionbindingcollection', 'WebExtensionBindingCollection')
    WebExtensionPropertyCollection = _lazy_import(globals(), 'WebExtensionPropertyCollection', 'aspose.words_foss.model.webextensions.collections.webextensionpropertycollection', 'WebExtensionPropertyCollection')
    WebExtensionReference = _lazy_import(globals(), 'WebExtensionReference', 'aspose.words_foss.model.webextensions.webextensionreference', 'WebExtensionReference')
    WebExtensionReferenceCollection = _lazy_import(globals(), 'WebExtensionReferenceCollection', 'aspose.words_foss.model.webextensions.collections.webextensionreferencecollection', 'WebExtensionReferenceCollection')


class WebExtension:
    def __init__(self) -> None:
        self.__snapshot: DmlBlip = None
        self.__reference: WebExtensionReference = WebExtensionReference()
        self.__bindings: WebExtensionBindingCollection = WebExtensionBindingCollection()
        self.__properties: WebExtensionPropertyCollection = WebExtensionPropertyCollection()
        self.__alternate_references: WebExtensionReferenceCollection = WebExtensionReferenceCollection()
        self.__id = None
        self.__is_frozen = False

    @property
    def alternate_references(self) -> WebExtensionReferenceCollection:
        return self.__alternate_references

    @property
    def bindings(self) -> WebExtensionBindingCollection:
        return self.__bindings

    @property
    def id(self) -> str:
        return self.__id

    @id.setter
    def id(self, value: str) -> None:
        self.__id = value

    @property
    def is_frozen(self) -> bool:
        return self.__is_frozen

    @is_frozen.setter
    def is_frozen(self, value: bool) -> None:
        self.__is_frozen = value

    @property
    def properties(self) -> WebExtensionPropertyCollection:
        return self.__properties

    @property
    def reference(self) -> WebExtensionReference:
        return self.__reference

    @property
    def snapshot(self) -> DmlBlip:
        return self.__snapshot

    @snapshot.setter
    def snapshot(self, value: DmlBlip) -> None:
        self.__snapshot = value
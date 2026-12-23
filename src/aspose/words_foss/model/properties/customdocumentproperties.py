from __future__ import annotations

import datetime
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.properties.documentpropertycollection import DocumentPropertyCollection
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.properties.documentproperty import DocumentProperty


class CustomDocumentProperties(DocumentPropertyCollection):
    @overload
    def __init__(self, document: Document, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, document: Document = ..., /) -> None:
        DocumentPropertyCollection.__init__(self)
        self.__document: Document = None if document is ... else document

    @overload
    def add(self, name: str, value: str, /) -> DocumentProperty: ...
    @overload
    def add(self, name: str, value: int, /) -> DocumentProperty: ...
    @overload
    def add(self, name: str, value: datetime.datetime, /) -> DocumentProperty: ...
    @overload
    def add(self, name: str, value: bool, /) -> DocumentProperty: ...
    @overload
    def add(self, name: str, value: float, /) -> DocumentProperty: ...
    @overload
    def add(self, name: str, value: object, /) -> DocumentProperty: ...
    def add(self, name: str, value: str | int | datetime.datetime | bool | float | object, /) -> DocumentProperty:
        return DocumentPropertyCollection.add(self, name, value)

    def add_link_to_content(self, name: str, linkSource: str) -> DocumentProperty:
        value = CustomDocumentProperties.get_linked_content(self.__document, linkSource)

        # MSW allows to create a linked content only for valid bookmarks.
        if value is None:
            return None

        linked_property = DocumentPropertyCollection.add(self, name, value)
        linked_property.link_target = linkSource

        return linked_property

    def create(self) -> DocumentPropertyCollection:
        return CustomDocumentProperties(self.__document)

    @staticmethod
    def get_linked_content(document: Document, linkTarget: str) -> str:
        bookmark = document.range.bookmarks[linkTarget]

        return bookmark.get_text(True) if bookmark is not None else None

    def set_document(self, document: Document) -> None:
        self.__document = document


from inspect import getattr_static as _static

CustomDocumentProperties.__init__ = _api.keywords(_static(CustomDocumentProperties, '__init__'), False, [['document'], []])
CustomDocumentProperties.add = _api.keywords(_static(CustomDocumentProperties, 'add'), False, [['name', 'value'], ['name', 'value'], ['name', 'value'], ['name', 'value'], ['name', 'value'], ['name', 'value']])
CustomDocumentProperties.add_link_to_content = _api.keywords(_static(CustomDocumentProperties, 'add_link_to_content'), False, [['name', 'linkSource']])

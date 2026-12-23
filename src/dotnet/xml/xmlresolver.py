from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from dotnet.xml._types import STREAM
from dotnet.xml.uri import resolve
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import NotSupportedException
    from dotnet.xml import _messages
    from dotnet.xml.uri import Uri
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    _messages = _lazy_import(globals(), '_messages', 'dotnet.xml', '_messages')


class XmlResolver(ABC):

    @abstractmethod
    def get_entity(self, absoluteUri: Uri, role: str | None, ofObjectToReturn: Any) -> Any:
        raise NotImplementedError

    def resolve_uri(self, baseUri: Uri | None, relativeUri: str | None) -> Uri:
        if baseUri is None or (not baseUri.is_absolute_uri and not baseUri.original_string):
            if relativeUri is None:
                raise ArgumentNullException("uriString")
            return resolve(None, relativeUri)
        if not relativeUri:
            return baseUri
        if not baseUri.is_absolute_uri:
            raise NotSupportedException(_messages.XML_RELATIVE_URI_NOT_SUPPORTED)
        return resolve(baseUri, relativeUri)

    def _set_credentials(self, value: Any) -> None:
        pass

    credentials = property(None, _set_credentials)

    def supports_type(self, absoluteUri: Uri, type: Any) -> bool:
        if absoluteUri is None:
            raise ArgumentNullException("absoluteUri")
        return type is None or type is STREAM

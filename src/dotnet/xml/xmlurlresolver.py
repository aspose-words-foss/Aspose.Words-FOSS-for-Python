from __future__ import annotations

import io
import urllib.request
from typing import Any

from dotnet.xml._types import STREAM
from dotnet.xml.xmlresolver import XmlResolver
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import File
    from dotnet.exceptions import NotSupportedException
    from dotnet.exceptions import NullReferenceException
    from dotnet.exceptions import XmlException
    from dotnet.xml import _messages
    from dotnet.xml.uri import Uri
else:
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    NullReferenceException = _lazy_import(globals(), 'NullReferenceException', 'dotnet.exceptions', 'NullReferenceException')
    XmlException = _lazy_import(globals(), 'XmlException', 'dotnet.exceptions', 'XmlException')
    _messages = _lazy_import(globals(), '_messages', 'dotnet.xml', '_messages')

_WEB = ("http", "https")


class XmlUrlResolver(XmlResolver):

    def __init__(self) -> None:
        self._credentials = None
        self._proxy = None

    def _set_credentials(self, value: Any) -> None:
        self._credentials = value

    credentials = property(None, _set_credentials)

    def _set_proxy(self, value: Any) -> None:
        self._proxy = value

    proxy = property(None, _set_proxy)

    def get_entity(self, absoluteUri: Uri, role: str | None, ofObjectToReturn: Any) -> Any:
        if ofObjectToReturn is None or ofObjectToReturn is STREAM or ofObjectToReturn is object:
            if absoluteUri is None:
                raise NullReferenceException()
            scheme = absoluteUri.scheme
            if scheme == "file":
                return File.open_read(absoluteUri.local_path)
            if scheme not in _WEB:
                raise NotSupportedException(_messages.NET_HTTP_UNSUPPORTED_REQUEST_URI_SCHEME.format(scheme))
            with urllib.request.urlopen(absoluteUri.absolute_uri) as response:
                return io.BytesIO(response.read())
        raise XmlException(_messages.XML_UNSUPPORTED_CLASS)

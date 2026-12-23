from typing import Any, overload

from dotnet.exceptions import Exception
from aspose.words_foss import _public_api as _api  # integrate_port public_api


class DocumentReaderPluginLoadException(Exception):
    dotnet_name = "Aspose.Words.DocumentReaderPluginLoadException"
    @overload
    def __init__(self, message: str, /) -> None: ...
    @overload
    def __init__(self, message: str, innerException: Exception, /) -> None: ...
    @overload
    def __init__(self, info: Any, context: Any, /) -> None: ...
    def __init__(self, message: str | Any, innerException: Exception | Any = ..., /) -> None:
        if innerException is Ellipsis:
            super().__init__(message)
        elif innerException is None or isinstance(innerException, Exception):
            super().__init__(message, innerException)
        else:
            # Serialization constructor: info and context are accepted and never read.
            super().__init__()


from inspect import getattr_static as _static

DocumentReaderPluginLoadException.__init__ = _api.keywords(_static(DocumentReaderPluginLoadException, '__init__'), False, [['message'], ['message', 'innerException'], ['info', 'context']])

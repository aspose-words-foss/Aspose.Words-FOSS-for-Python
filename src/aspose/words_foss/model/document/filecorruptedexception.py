from __future__ import annotations

from typing import Any, overload

from dotnet.exceptions import Exception
from aspose.words_foss import _public_api as _api  # integrate_port public_api


class FileCorruptedException(Exception):
    dotnet_name = "Aspose.Words.FileCorruptedException"
    @overload
    def __init__(self, message: str, /) -> None: ...
    @overload
    def __init__(self, message: str, innerException: Exception, /) -> None: ...
    @overload
    def __init__(self, innerException: Exception, /) -> None: ...
    @overload
    def __init__(self, info: Any, context: Any, /) -> None: ...
    def __init__(self, message: str | Exception | Any, innerException: Exception | Any = ..., /) -> None:
        if innerException is ...:
            if isinstance(message, Exception):
                super().__init__("The document appears to be corrupted and cannot be loaded.", message)
            else:
                super().__init__(message)
        elif isinstance(message, str) and (innerException is None or isinstance(innerException, Exception)):
            super().__init__(message, innerException)
        else:
            super().__init__()


from inspect import getattr_static as _static

FileCorruptedException.__init__ = _api.keywords(_static(FileCorruptedException, '__init__'), False, [['message'], ['message', 'innerException'], ['innerException'], ['info', 'context']])

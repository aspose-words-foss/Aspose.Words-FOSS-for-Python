from typing import Any, overload

from dotnet.exceptions import Exception
from aspose.words_foss import _public_api as _api  # integrate_port public_api


class UnsupportedFileFormatException(Exception):
    dotnet_name = "Aspose.Words.UnsupportedFileFormatException"
    @overload
    def __init__(self, message: str, /) -> None: ...
    @overload
    def __init__(self, message: str, innerException: Exception, /) -> None: ...
    @overload
    def __init__(self, info: Any, context: Any, /) -> None: ...
    def __init__(self, message: str | Any, innerException: Exception | Any = ..., /) -> None:
        if isinstance(message, str):
            if innerException is ...:
                super().__init__(message)
            else:
                super().__init__(message, innerException)
        else:
            super().__init__()


from inspect import getattr_static as _static

UnsupportedFileFormatException.__init__ = _api.keywords(_static(UnsupportedFileFormatException, '__init__'), False, [['message'], ['message', 'innerException'], ['info', 'context']])

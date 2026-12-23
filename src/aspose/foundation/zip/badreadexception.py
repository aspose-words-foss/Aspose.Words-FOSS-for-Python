import typing
from typing import overload

from aspose.foundation.common.zipexception import ZipException


class BadReadException(ZipException):
    dotnet_name = "Aspose.Zip.BadReadException"
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, message: str, /) -> None: ...
    @overload
    def __init__(self, message: str, innerException: Exception, /) -> None: ...
    @overload
    def __init__(self, info: typing.Any, context: typing.Any, /) -> None: ...
    def __init__(self, message: str | typing.Any = ..., innerException: Exception | typing.Any = ..., /) -> None:
        # The protected (info, context) form arrives as two arguments and
        # reaches the base as base(info, context) does in C#.
        # An argument the caller left out arrives as `...`.
        if message is ...:
            super().__init__()
        elif innerException is ...:
            super().__init__(message)
        else:
            super().__init__(message, innerException)
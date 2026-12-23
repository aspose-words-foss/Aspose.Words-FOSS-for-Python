from __future__ import annotations
import typing
from typing import overload

from aspose.foundation.common.zipexception import ZipException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions import Exception


class BadStateException(ZipException):
    dotnet_name = "Aspose.Zip.BadStateException"
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, message: str, /) -> None: ...
    @overload
    def __init__(self, message: str, innerException: Exception, /) -> None: ...
    @overload
    def __init__(self, info: typing.Any, context: typing.Any, /) -> None: ...
    def __init__(self, message: str | typing.Any = ..., innerException: Exception | typing.Any = ..., /) -> None:
        # The protected (SerializationInfo, StreamingContext) constructor is not ported:
        # its arguments are dropped and the default Exception constructor is kept.
        if message is ... or not (message is None or isinstance(message, str)):
            super().__init__()
        elif innerException is ...:
            super().__init__(message)
        else:
            super().__init__(message, innerException)
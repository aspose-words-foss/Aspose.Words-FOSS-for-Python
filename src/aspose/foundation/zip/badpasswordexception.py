from __future__ import annotations
import typing
from typing import overload

from aspose.foundation.common.zipexception import ZipException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions import Exception


class BadPasswordException(ZipException):
    dotnet_name = "Aspose.Zip.BadPasswordException"
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, message: str, /) -> None: ...

    @overload
    def __init__(self, message: str, innerException: Exception, /) -> None: ...

    @overload
    def __init__(self, info: typing.Any, context: typing.Any, /) -> None: ...

    def __init__(self, message: str | typing.Any = ..., innerException: Exception | typing.Any = ..., /) -> None:
        if message is ...:
            super().__init__()
        elif innerException is ...:
            super().__init__(message)
        else:
            super().__init__(message, innerException)
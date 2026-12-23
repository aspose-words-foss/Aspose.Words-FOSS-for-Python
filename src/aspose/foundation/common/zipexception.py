import typing
from typing import overload

from dotnet.exceptions import Exception


class ZipException(Exception):
    dotnet_name = "Aspose.Common.ZipException"
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, message: str, /) -> None: ...

    @overload
    def __init__(self, message: str, innerException: Exception, /) -> None: ...

    @overload
    def __init__(self, info: typing.Any, context: typing.Any, /) -> None: ...

    def __init__(self, message: str | typing.Any = ..., innerException: Exception | typing.Any = ..., /) -> None:
        if message is ... or (message is not None and not isinstance(message, str)):
            # (), or the protected (SerializationInfo, StreamingContext) constructor,
            # which is not ported: the default Exception constructor is kept
            super().__init__()
        elif innerException is ...:
            super().__init__(message)
        else:
            super().__init__(message, innerException)
from typing import overload
import typing

from aspose.foundation.common.zipexception import ZipException


class BadCrcException(ZipException):
    dotnet_name = "Aspose.Zip.BadCrcException"
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, message: str, /) -> None: ...
    @overload
    def __init__(self, info: typing.Any, context: typing.Any, /) -> None: ...
    def __init__(self, message: str | typing.Any = ..., context: typing.Any = ..., /) -> None:
        # The serialization form (info, context) is not ported: as the typemap
        # says, it keeps the default Exception constructor.
        if context is not ... or message is ...:
            super().__init__()
        else:
            super().__init__(message)
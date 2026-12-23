import typing
from typing import overload

from aspose.foundation.common.zipexception import ZipException


class SfxGenerationException(ZipException):
    dotnet_name = "Aspose.Zip.SfxGenerationException"
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, message: str, /) -> None: ...

    @overload
    def __init__(self, info: typing.Any, context: typing.Any, /) -> None: ...

    def __init__(self, message: str | typing.Any = ..., context: typing.Any = ..., /) -> None:
        if context is not ...:
            # the protected constructor that takes SerializationInfo and
            # StreamingContext is not ported: the base's default constructor is kept
            super().__init__()
        elif message is ...:
            super().__init__()
        else:
            super().__init__(message)
import typing
from typing import overload

from dotnet.exceptions import Exception


class ZlibException(Exception):
    dotnet_name = "Aspose.Zip.ZlibException"
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, s: str, /) -> None: ...
    @overload
    def __init__(self, info: typing.Any, context: typing.Any, /) -> None: ...
    def __init__(self, s: str | typing.Any = ..., context: typing.Any = ..., /) -> None:
        if s is ...:
            super().__init__()
        elif context is ...:
            super().__init__(s)
        else:
            # The protected constructor that takes SerializationInfo and
            # StreamingContext is not ported: the default Exception constructor.
            super().__init__()
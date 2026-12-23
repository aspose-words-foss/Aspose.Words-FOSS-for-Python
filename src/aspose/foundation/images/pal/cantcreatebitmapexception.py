from __future__ import annotations

from typing import overload

from dotnet.exceptions import ApplicationException


class CantCreateBitmapException(ApplicationException):
    dotnet_name = "Aspose.Images.Pal.CantCreateBitmapException"
    __exception_message: str = "Could not create the bitmap with the specified parameters. Possible lack of system resources."

    @overload
    def __init__(self, originalException: Exception, /) -> None: ...
    @overload
    def __init__(self, message: str, /) -> None: ...
    def __init__(self, originalException: Exception | str, /) -> None:
        # Python picks the overload by the runtime type: a str is the message overload.
        if isinstance(originalException, str):
            super().__init__(self.__exception_message + ": " + originalException)
        else:
            super().__init__(self.__exception_message, originalException)
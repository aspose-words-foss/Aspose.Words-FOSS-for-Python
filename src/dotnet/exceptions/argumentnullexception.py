from __future__ import annotations

from dotnet.exceptions.argumentexception import ArgumentException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Value cannot be null."


class ArgumentNullException(ArgumentException):

    dotnet_name = "System.ArgumentNullException"
    _HRESULT = -2147467261

    def __init__(
        self,
        paramName: str | None = None,
        message: str | Exception | None = None,
    ) -> None:
        if isinstance(message, BaseException):
            super().__init__(paramName, None, message)
        elif message is not None:
            super().__init__(message, paramName)
        elif paramName is not None:
            super().__init__(_DEFAULT_MESSAGE, paramName)
        else:
            super().__init__(_DEFAULT_MESSAGE)

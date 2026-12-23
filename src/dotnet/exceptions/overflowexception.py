from __future__ import annotations

from dotnet.exceptions.arithmeticexception import ArithmeticException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Arithmetic operation resulted in an overflow."


class OverflowException(ArithmeticException, OverflowError):

    dotnet_name = "System.OverflowException"
    _HRESULT = -2146233066

    def __init__(self, message: str | None = None, innerException: Exception | None = None) -> None:
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, innerException)

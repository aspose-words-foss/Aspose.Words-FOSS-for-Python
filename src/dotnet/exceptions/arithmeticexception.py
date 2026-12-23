from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Overflow or underflow in the arithmetic operation."


class ArithmeticException(SystemException, ArithmeticError):

    dotnet_name = "System.ArithmeticException"
    _HRESULT = -2147024362

    def __init__(self, message: str | None = None, innerException: Exception | None = None) -> None:
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, innerException)

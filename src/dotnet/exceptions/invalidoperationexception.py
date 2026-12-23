from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Operation is not valid due to the current state of the object."


class InvalidOperationException(SystemException, RuntimeError):

    dotnet_name = "System.InvalidOperationException"
    _HRESULT = -2146233079

    def __init__(self, message: str | None = None, innerException: Exception | None = None) -> None:
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, innerException)

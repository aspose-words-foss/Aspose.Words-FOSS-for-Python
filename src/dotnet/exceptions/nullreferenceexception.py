from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Object reference not set to an instance of an object."


class NullReferenceException(SystemException):

    dotnet_name = "System.NullReferenceException"
    _HRESULT = -2147467261

    def __init__(self, message: str | None = None, innerException: Exception | None = None) -> None:
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, innerException)

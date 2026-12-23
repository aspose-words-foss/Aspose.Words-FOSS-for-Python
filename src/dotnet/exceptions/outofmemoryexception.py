from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Insufficient memory to continue the execution of the program."


class OutOfMemoryException(SystemException, MemoryError):

    dotnet_name = "System.OutOfMemoryException"
    _HRESULT = -2147024882

    def __init__(self, message: str | None = None, innerException: Exception | None = None) -> None:
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, innerException)

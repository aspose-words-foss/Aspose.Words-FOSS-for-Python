from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "The given key was not present in the dictionary."


class KeyNotFoundException(SystemException, KeyError):

    dotnet_name = "System.Collections.Generic.KeyNotFoundException"
    _HRESULT = -2146232969

    def __init__(self, message: str | None = None, innerException: Exception | None = None) -> None:
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, innerException)

    def __str__(self) -> str:
        return self.message

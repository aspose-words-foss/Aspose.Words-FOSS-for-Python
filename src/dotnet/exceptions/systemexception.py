from __future__ import annotations

from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "System error."


class SystemException(Exception):

    dotnet_name = "System.SystemException"
    _HRESULT = -2146233087

    def __init__(self, message: str | None = None, innerException: Exception | None = None) -> None:
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, innerException)

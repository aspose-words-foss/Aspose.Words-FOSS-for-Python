from __future__ import annotations

from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Error in the application."


class ApplicationException(Exception):

    dotnet_name = "System.ApplicationException"
    _HRESULT = -2146232832

    def __init__(
        self,
        message: str | None = None,
        innerException: Exception | None = None,
    ) -> None:
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, innerException)

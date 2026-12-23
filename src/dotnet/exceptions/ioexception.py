from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "I/O error occurred."


class IOException(SystemException, OSError):

    dotnet_name = "System.IO.IOException"
    _HRESULT = -2146232800

    def __init__(
        self,
        message: str | None = None,
        hresultOrInnerException: int | Exception | None = None,
    ) -> None:
        innerException: Exception | None = None
        hresult: int | None = None
        if isinstance(hresultOrInnerException, BaseException):
            innerException = hresultOrInnerException
        elif hresultOrInnerException is not None:
            hresult = hresultOrInnerException
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, innerException)
        if hresult is not None:
            self.h_result = hresult

from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Specified cast is not valid."


class InvalidCastException(SystemException, TypeError):

    dotnet_name = "System.InvalidCastException"
    _HRESULT = -2147467262

    def __init__(
        self,
        message: str | None = None,
        innerExceptionOrErrorCode: Exception | int | None = None,
    ) -> None:
        inner_exception: Exception | None = None
        error_code: int | None = None
        if isinstance(innerExceptionOrErrorCode, BaseException):
            inner_exception = innerExceptionOrErrorCode
        elif isinstance(innerExceptionOrErrorCode, int):
            error_code = innerExceptionOrErrorCode
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, inner_exception)
        if error_code is not None:
            self.h_result = error_code

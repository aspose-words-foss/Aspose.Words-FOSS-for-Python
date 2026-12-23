from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "The operation was canceled."


class OperationCanceledException(SystemException):

    dotnet_name = "System.OperationCanceledException"
    _HRESULT = -2146233029

    def __init__(
        self,
        message: str | CancellationToken | None = None,
        innerException: Exception | CancellationToken | None = None,
        token: CancellationToken | None = None,
    ) -> None:
        if message is not None and not isinstance(message, str):
            token = message
            message = None
        if innerException is not None and not isinstance(innerException, BaseException):
            token = innerException
            innerException = None
        text = message if message is not None else _DEFAULT_MESSAGE
        self._cancellation_token = token
        super().__init__(text, innerException)

    @property
    def cancellation_token(self) -> CancellationToken:
        return self._cancellation_token

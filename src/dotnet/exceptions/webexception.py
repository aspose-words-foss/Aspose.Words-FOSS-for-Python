from __future__ import annotations

from dotnet.exceptions.invalidoperationexception import InvalidOperationException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Operation is not valid due to the current state of the object."
_STATUS_UNKNOWN = -1


class WebException(InvalidOperationException):

    dotnet_name = "System.Net.WebException"

    def __init__(
        self,
        message: str | None = None,
        inner: Exception | int | None = None,
        status: int | None = None,
        response: WebResponse | None = None,
    ) -> None:
        inner_exception: Exception | None = None
        resolved_status = status
        if isinstance(inner, int):
            resolved_status = inner
        elif inner is not None:
            inner_exception = inner
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, inner_exception)
        self._status = _STATUS_UNKNOWN if resolved_status is None else resolved_status
        self._response = response

    @property
    def response(self) -> WebResponse:
        return self._response

    @property
    def status(self) -> int:
        return self._status

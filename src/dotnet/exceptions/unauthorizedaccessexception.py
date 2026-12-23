from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Attempted to perform an unauthorized operation."


class UnauthorizedAccessException(SystemException, PermissionError):

    dotnet_name = "System.UnauthorizedAccessException"
    _HRESULT = -2147024891

    def __init__(self, message: str | None = None, inner: Exception | None = None) -> None:
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, inner)

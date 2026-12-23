from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Found invalid data while decoding."


class InvalidDataException(SystemException, ValueError):

    dotnet_name = "System.IO.InvalidDataException"

    def __init__(self, message: str | None = None, innerException: Exception | None = None) -> None:
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, innerException)

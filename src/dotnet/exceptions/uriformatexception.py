from __future__ import annotations

from dotnet.exceptions.formatexception import FormatException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "One of the identified items was in an invalid format."


class UriFormatException(FormatException):

    dotnet_name = "System.UriFormatException"

    def __init__(self, textString: str | None = None, e: Exception | None = None) -> None:
        message = _DEFAULT_MESSAGE if textString is None else textString
        super().__init__(message, e)

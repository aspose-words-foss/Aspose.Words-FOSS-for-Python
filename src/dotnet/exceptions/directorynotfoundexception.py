from __future__ import annotations

from dotnet.exceptions.ioexception import IOException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Attempted to access a path that is not on the disk."


class DirectoryNotFoundException(IOException, FileNotFoundError):

    dotnet_name = "System.IO.DirectoryNotFoundException"
    _HRESULT = -2147024893

    def __init__(self, message: str | None = None, innerException: Exception | None = None) -> None:
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, innerException)

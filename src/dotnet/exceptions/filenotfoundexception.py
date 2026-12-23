from __future__ import annotations

from dotnet.exceptions.ioexception import IOException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Unable to find the specified file."
_FULL_NAME = "System.IO.FileNotFoundException"


class FileNotFoundException(IOException, FileNotFoundError):

    dotnet_name = _FULL_NAME
    _HRESULT = -2147024894

    def __init__(
        self,
        message: str | None = None,
        fileNameOrInnerException: str | Exception | None = None,
        innerException: Exception | None = None,
    ) -> None:
        fileName: str | None = None
        if isinstance(fileNameOrInnerException, BaseException):
            innerException = fileNameOrInnerException
        elif fileNameOrInnerException is not None:
            fileName = fileNameOrInnerException
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, innerException)
        self._file_name = fileName

    @property
    def file_name(self) -> str:
        return self._file_name

    @property
    def fusion_log(self) -> str:
        return None

    def to_string(self) -> str:
        header = f"{_FULL_NAME}: {self.message}"
        inner = self.inner_exception
        if inner is not None:
            inner_text = inner.to_string() if hasattr(inner, "to_string") else str(inner)
            header = f"{header} ---> {inner_text}\n   --- End of inner exception stack trace ---"
        if self._file_name:
            header += f"\nFile name: '{self._file_name}'"
        return header

from __future__ import annotations

from dotnet.exceptions.typeloadexception import TypeLoadException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Dll was not found."


class DllNotFoundException(TypeLoadException, ImportError):

    dotnet_name = "System.DllNotFoundException"
    _HRESULT = -2146233052

    def __init__(
        self,
        message: str | None = None,
        inner: Exception | None = None,
    ) -> None:
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, inner)

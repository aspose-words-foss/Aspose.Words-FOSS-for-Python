from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Failure has occurred while loading a type."


class TypeLoadException(SystemException):

    dotnet_name = "System.TypeLoadException"
    _HRESULT = -2146233054

    def __init__(self, message: str | None = None, inner: Exception | None = None) -> None:
        if message is None:
            text = _DEFAULT_MESSAGE
        else:
            text = message
        super().__init__(text, inner)
        self._type_name = ""

    @property
    def type_name(self) -> str:
        return self._type_name

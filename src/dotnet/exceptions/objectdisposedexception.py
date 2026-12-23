from __future__ import annotations

from dotnet.exceptions.invalidoperationexception import InvalidOperationException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_GENERIC_MESSAGE = "Cannot access a disposed object."


class ObjectDisposedException(InvalidOperationException):

    dotnet_name = "System.ObjectDisposedException"
    _HRESULT = -2146232798

    def __init__(self, objectName: str, message: str | Exception | None = None) -> None:
        if isinstance(message, BaseException):
            innerException = message
            message = objectName
            objectName = ""
        else:
            innerException = None
        self._object_name = objectName if objectName else ""
        base_text = message if message is not None else _GENERIC_MESSAGE
        if self._object_name:
            text = f"{base_text}\nObject name: '{self._object_name}'."
        else:
            text = base_text
        super().__init__(text, innerException)

    @property
    def object_name(self) -> str:
        return self._object_name

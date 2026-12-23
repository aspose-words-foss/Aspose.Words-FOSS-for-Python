from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Value does not fall within the expected range."


class ArgumentException(SystemException, ValueError):

    dotnet_name = "System.ArgumentException"
    _HRESULT = -2147024809

    def __init__(
        self,
        message: str | None = None,
        paramName: str | Exception | None = None,
        innerException: Exception | None = None,
    ) -> None:
        if isinstance(paramName, BaseException) and innerException is None:
            innerException, paramName = paramName, None
        self._param_name = paramName
        if message is None:
            text = _DEFAULT_MESSAGE
        elif paramName is None:
            text = message
        else:
            text = f"{message} (Parameter '{paramName}')"
        super().__init__(text, innerException)

    @property
    def param_name(self) -> str:
        return self._param_name

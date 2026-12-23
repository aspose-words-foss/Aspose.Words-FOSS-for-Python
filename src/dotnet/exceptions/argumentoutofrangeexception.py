from __future__ import annotations

from dotnet.exceptions.argumentexception import ArgumentException
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions._values import shown
    from dotnet.exceptions.exception import Exception
else:
    shown = _lazy_import(globals(), 'shown', 'dotnet.exceptions._values', 'shown')

_DEFAULT_MESSAGE = "Specified argument was out of the range of valid values."


class ArgumentOutOfRangeException(ArgumentException):

    dotnet_name = "System.ArgumentOutOfRangeException"
    _HRESULT = -2146233086

    def __init__(
        self,
        paramName: str | None = None,
        actualValue: object | None = None,
        message: str | None = None,
        innerException: Exception | None = None,
    ) -> None:
        if isinstance(actualValue, BaseException) and message is None and innerException is None:
            innerException = actualValue
            message = paramName
            paramName = None
            actualValue = None
        elif isinstance(actualValue, str) and message is None:
            message = actualValue
            actualValue = None
        self._actual_value = actualValue
        base_message = message if message is not None else _DEFAULT_MESSAGE
        text = f"{base_message} (Parameter '{paramName}')" if paramName is not None else base_message
        if actualValue is not None:
            text = f"{text}\nActual value was {shown(actualValue)}."
        super().__init__(text, None, innerException)
        self._param_name = paramName

    @property
    def actual_value(self) -> object:
        return self._actual_value

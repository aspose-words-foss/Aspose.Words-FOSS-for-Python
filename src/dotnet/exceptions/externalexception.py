from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "External component has thrown an exception."
_E_FAIL = -2147467259
_FULL_TYPE_NAME = "System.Runtime.InteropServices.ExternalException"


class ExternalException(SystemException, OSError):

    def __init__(
        self,
        message: str | None = None,
        inner: Exception | int | None = None,
    ) -> None:
        error_code: int | None = None
        inner_exception: Exception | None = None
        if isinstance(inner, int) and not isinstance(inner, bool):
            error_code = inner
        elif inner is not None:
            inner_exception = inner
        if message is None:
            message = _DEFAULT_MESSAGE
        super().__init__(message, inner_exception)
        self.h_result = _E_FAIL if error_code is None else error_code

    def _full_type_name(self) -> str:
        if type(self) is ExternalException:
            return _FULL_TYPE_NAME
        return f"{type(self).__module__}.{type(self).__qualname__}"

    @property
    def error_code(self) -> int:
        return self.h_result

    def to_string(self) -> str:
        header = f"{self._full_type_name()} (0x{self.h_result & 0xFFFFFFFF:08X})"
        text = f"{header}: {self.message}" if self.message else header
        inner_exception = self.inner_exception
        if inner_exception is not None:
            inner_text = (
                inner_exception.to_string()
                if hasattr(inner_exception, "to_string")
                else str(inner_exception)
            )
            text = (
                text
                + "\n ---> "
                + inner_text
                + "\n   --- End of inner exception stack trace ---"
            )
        return text

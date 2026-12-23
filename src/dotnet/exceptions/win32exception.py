from __future__ import annotations

import os

from dotnet.exceptions.externalexception import ExternalException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_FULL_NAME = "System.ComponentModel.Win32Exception"


class Win32Exception(ExternalException):

    def __init__(
        self,
        error: int | str | None = None,
        message: str | Exception | None = None,
    ) -> None:
        native_error_code = 0
        inner_exception: Exception | None = None

        if error is None:
            text = self._native_message(native_error_code)
        elif isinstance(error, int):
            native_error_code = error
            text = self._native_message(native_error_code) if message is None else message
        else:
            text = error
            if isinstance(message, BaseException):
                inner_exception = message

        if inner_exception is not None:
            super().__init__(text, inner_exception)
        else:
            super().__init__(text)
        self._native_error_code = native_error_code

    @property
    def native_error_code(self) -> int:
        return self._native_error_code

    def to_string(self) -> str:
        hex_code = f"0x{self.h_result & 0xFFFFFFFF:08X}"
        text = f"{_FULL_NAME} ({hex_code}): {self.message}"
        inner = self.inner_exception
        if inner is None:
            return text
        inner_text = inner.to_string() if hasattr(inner, "to_string") else str(inner)
        return f"{text} ---> {inner_text}\n   --- End of inner exception stack trace ---"

    @staticmethod
    def _native_message(error: int) -> str:
        return os.strerror(error)

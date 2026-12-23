"""Org.BouncyCastle.Security.GeneralSecurityException."""
from __future__ import annotations


class GeneralSecurityException(Exception):

    def __init__(self, message: str | None = None, exception: BaseException | None = None) -> None:
        """GeneralSecurityException(), (string message), (string message, Exception exception)."""
        super().__init__(*(() if message is None else (message,)))
        self.inner_exception = exception
        if exception is not None:
            self.__cause__ = exception

    @property
    def message(self) -> str:
        return self.args[0] if self.args else "Exception of type '" + type(self).__name__ + "' was thrown."

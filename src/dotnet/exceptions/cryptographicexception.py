from __future__ import annotations

import re

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Error occurred during a cryptographic operation."
_ITEM = re.compile(r"\{\{|\}\}|\{0(?:,(-?\d+))?(?::[^}]*)?\}")


def _formatted(format: str, insert: str) -> str:
    def item(m: re.Match) -> str:
        if m.group(0) in ("{{", "}}"):
            return m.group(0)[0]
        width = int(m.group(1) or 0)
        return insert.ljust(-width) if width < 0 else insert.rjust(width)
    return _ITEM.sub(item, format)


class CryptographicException(SystemException):

    dotnet_name = "System.Security.Cryptography.CryptographicException"

    def __init__(self, message: str | int | None = None, inner: Exception | str | None = None) -> None:
        hresult = None
        if isinstance(message, int) and not isinstance(message, bool):
            hresult, message = message, None
        if isinstance(inner, str):
            message, inner = _formatted(message, inner), None
        super().__init__(_DEFAULT_MESSAGE if message is None else message, inner)
        if hresult is not None:
            self.h_result = hresult

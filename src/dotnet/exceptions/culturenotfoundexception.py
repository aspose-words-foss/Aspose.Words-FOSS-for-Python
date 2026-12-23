from __future__ import annotations

from dotnet.exceptions.argumentexception import ArgumentException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Culture is not supported."
_INVALID_IDENTIFIER = "{0} is an invalid culture identifier."
_UNSET = object()


class CultureNotFoundException(ArgumentException):

    dotnet_name = "System.Globalization.CultureNotFoundException"

    def __init__(
        self,
        paramName: str | None = _UNSET,
        invalidCultureName: str | int | Exception | None = _UNSET,
        message: str | Exception | None = _UNSET,
    ) -> None:
        given = [a for a in (paramName, invalidCultureName, message) if a is not _UNSET]
        param, culture, text, inner = None, None, None, None
        if len(given) == 1:
            text = given[0]
        elif len(given) == 2:
            if isinstance(given[1], BaseException):
                text, inner = given
            else:
                param, text = given
        elif len(given) == 3:
            if isinstance(given[2], BaseException):
                text, culture, inner = given
            else:
                param, culture, text = given
        self._invalid_culture_name = culture if isinstance(culture, str) else None
        self._invalid_culture_id = culture if isinstance(culture, int) and not isinstance(culture, bool) else None
        base = text if text is not None else _DEFAULT_MESSAGE
        if inner is not None:
            super().__init__(base, inner)
        else:
            super().__init__(base, param)
        shown = self._shown()
        if shown is not None:
            self._message = f"{self._message}\n{_INVALID_IDENTIFIER.format(shown)}"
            self.args = (self._message,)

    def _shown(self) -> str | None:
        if self._invalid_culture_id is not None:
            value = self._invalid_culture_id
            return f"{value} (0x{value & 0xFFFFFFFF:04x})"
        return self._invalid_culture_name

    @property
    def invalid_culture_id(self) -> int | None:
        return self._invalid_culture_id

    @property
    def invalid_culture_name(self) -> str | None:
        return self._invalid_culture_name

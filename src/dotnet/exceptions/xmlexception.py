from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "An XML error has occurred."


class XmlException(SystemException, ValueError):

    dotnet_name = "System.Xml.XmlException"
    _HRESULT = -2146232000

    def __init__(
        self,
        message: str | None = None,
        innerException: Exception | None = None,
        lineNumber: int = 0,
        linePosition: int = 0,
        sourceUri: str | None = None,
    ) -> None:
        text = _DEFAULT_MESSAGE if message is None else message
        if lineNumber != 0:
            text = f"{text} Line {lineNumber}, position {linePosition}."
        self._line_number = lineNumber
        self._line_position = linePosition
        self._source_uri = sourceUri
        super().__init__(text, innerException)

    @property
    def line_number(self) -> int:
        return self._line_number

    @property
    def line_position(self) -> int:
        return self._line_position

    @property
    def source_uri(self) -> str:
        return self._source_uri

from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.tokentype import TokenType


class Token:
    def __init__(self, type: TokenType, text: str) -> None:
        self.__type: TokenType = type
        self.__text: str = text

    @property
    def text(self) -> str:
        return self.__text

    @property
    def token_type(self) -> TokenType:
        return self.__type
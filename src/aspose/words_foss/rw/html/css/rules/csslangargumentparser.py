from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.parser.csstoken import CssToken
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType
else:
    CssToken = _lazy_import(globals(), 'CssToken', 'aspose.words_foss.rw.html.css.parser.csstoken', 'CssToken')
    CssTokenType = _lazy_import(globals(), 'CssTokenType', 'aspose.words_foss.rw.html.css.parser.csstokentype', 'CssTokenType')


class CssLangArgumentParser:
    def __init__(self, tokens: list[CssToken]) -> None:
        self.__token_index: int = 0
        self.__current_token: CssToken = None
        self.__tokens: list[CssToken] = tokens

    def advance(self) -> None:
        if self.__token_index < len(self.__tokens):
            self.__token_index += 1
            self.__current_token = (
                self.__tokens[self.__token_index]
                if self.__token_index < len(self.__tokens)
                else CssToken.Eof
            )
        else:
            pass

    @staticmethod
    def parse(tokens: list[CssToken]) -> str:
        parser = CssLangArgumentParser(tokens)
        return parser.run()

    def run(self) -> str:
        self.__token_index = 0
        if self.__tokens is None or self.__token_index >= len(self.__tokens):
            # Parsing error. The list of argument tokens is empty.
            return None

        # Pre-fetch the current token.
        self.__current_token = (
            self.__tokens[self.__token_index]
            if self.__token_index < len(self.__tokens)
            else CssToken.Eof
        )

        # Optional leading whitespace.
        self.skip_optional_whitespace()

        # The argument token, which must be an identifier.
        if self.__current_token.type_ != CssTokenType.Ident:
            # Parsing error. Unexpected token.
            return None

        result: str = self.__current_token.text
        if len(result) == 0:
            # Parsing error. Unexpected token value.
            return None
        self.advance()

        # Optional trailing whitespace.
        self.skip_optional_whitespace()

        if not self.__current_token.is_eof():
            # Parsing error. There are some additional tokens after the parsed argument.
            return None

        return result

    def skip_optional_whitespace(self) -> None:
        if self.__current_token.is_whitespace():
            self.advance()
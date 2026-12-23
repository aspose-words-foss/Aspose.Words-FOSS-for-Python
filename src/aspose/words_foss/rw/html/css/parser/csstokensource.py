from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.parser.csstoken import CssToken


class CssTokenSource(ABC):

    @abstractmethod
    def consume(self) -> CssToken:
        raise NotImplementedError

    def consume_optional_whitespace(self) -> None:
        token = self.consume()
        if token.is_whitespace():
            self.consume()
        self.reconsume()

    def consume_whitespace_and_token(self) -> CssToken:
        token = self.consume()
        return self.consume() if token.is_whitespace() else token

    def has_more_tokens(self) -> bool:
        next_token = self.consume()
        self.reconsume()
        return not next_token.is_eof()

    @abstractmethod
    def reconsume(self) -> None:
        raise NotImplementedError
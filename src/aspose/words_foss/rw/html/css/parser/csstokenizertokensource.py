from __future__ import annotations
from aspose.words_foss.rw.html.css.parser.csstokensource import CssTokenSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.parser.csstoken import CssToken
    from aspose.words_foss.rw.html.css.parser.csstokenizer import CssTokenizer
else:
    CssTokenizer = _lazy_import(globals(), 'CssTokenizer', 'aspose.words_foss.rw.html.css.parser.csstokenizer', 'CssTokenizer')


class CssTokenizerTokenSource(CssTokenSource):
    def __init__(self, css: str) -> None:
        super().__init__()
        self.__tokenizer: CssTokenizer = CssTokenizer(css)
        self.__reconsumed: bool = False

    def consume(self) -> CssToken:
        if not self.__reconsumed:
            self.__tokenizer.move_next()
        self.__reconsumed = False
        return self.__tokenizer.current_token

    def reconsume(self) -> None:
        self.__reconsumed = True
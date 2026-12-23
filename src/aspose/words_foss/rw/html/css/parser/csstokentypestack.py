from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType
    from dotnet.exceptions import InvalidOperationException
else:
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    CssTokenType = _lazy_import(globals(), 'CssTokenType', 'aspose.words_foss.rw.html.css.parser.csstokentype', 'CssTokenType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class CssTokenTypeStack:
    def __init__(self) -> None:
        self.__tokens: IntList = IntList()
        self.__token_count: IntList = IntList()

    @property
    def is_empty(self) -> bool:
        return self.__tokens.count == 0

    def peek(self) -> CssTokenType:
        if self.is_empty:
            raise InvalidOperationException()
        return CssTokenType(self.__tokens[self.__tokens.count - 1])

    def pop(self) -> None:
        if self.is_empty:
            raise InvalidOperationException()
        index = self.__token_count.count - 1
        remaining = self.__token_count[index] - 1
        if remaining <= 0:
            self.__tokens.remove_at(index)
            self.__token_count.remove_at(index)
        else:
            # The count sits at the last index: replace it by remove and add.
            self.__token_count.remove_at(index)
            self.__token_count.add(remaining)

    def push(self, tokenType: CssTokenType) -> None:
        # If the new token equals the last pushed token, bump its run length.
        if not self.is_empty and tokenType == self.peek():
            last_item_index = self.__token_count.count - 1
            run_length = self.__token_count[last_item_index] + 1
            # The count sits at the last index: replace it by remove and add.
            self.__token_count.remove_at(last_item_index)
            self.__token_count.add(run_length)
        else:
            self.__tokens.add(int(tokenType))
            self.__token_count.add(1)
from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.rw.ole.rlecompressor.rletoken import RleToken
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class TokenSequence:
    __max_tokens_per_sequence: int = 8
    __bytes_per_copy_token: int = 2

    def __init__(self) -> None:
        self.__flag_byte: int = 0x0
        self.__copy_tokens_count: int = 0
        self.__literal_tokens_count: int = 0
        self.__tokens: list[RleToken] = []

    def add_copy_token(self, token: RleToken) -> None:
        if self.tokens_count >= self.__max_tokens_per_sequence:
            raise ArgumentOutOfRangeException()
        self.__flag_byte |= (1 << len(self.__tokens)) & 0xFF
        self.__copy_tokens_count += 1
        self.__tokens.append(token)

    def add_literal_token(self, token: RleToken) -> None:
        if self.tokens_count >= self.__max_tokens_per_sequence:
            raise ArgumentOutOfRangeException()
        self.__literal_tokens_count += 1
        self.__tokens.append(token)

    def add_token(self, token: RleToken) -> None:
        if token.is_literal:
            self.add_literal_token(token)
        else:
            self.add_copy_token(token)

    def get_data(self) -> list[int]:
        size = self.__copy_tokens_count * self.__bytes_per_copy_token + self.__literal_tokens_count + 1
        data: list[int] = [0] * size
        data[0] = self.__flag_byte
        position = 1
        for token in self.__tokens:
            token_bytes = token.bytes
            for i in range(len(token_bytes)):
                data[position + i] = token_bytes[i]
            position += len(token_bytes)
        return data

    @property
    def tokens_count(self) -> int:
        return len(self.__tokens)
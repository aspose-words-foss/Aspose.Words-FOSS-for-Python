from __future__ import annotations

from typing import Generic, TypeVar

from dotnet.collections._text import text

TKey = TypeVar("TKey")
TValue = TypeVar("TValue")


class KeyValuePair(tuple, Generic[TKey, TValue]):

    __slots__ = ()

    def __new__(cls, key: TKey = None, value: TValue = None) -> KeyValuePair[TKey, TValue]:
        return tuple.__new__(cls, (key, value))

    def __getnewargs__(self) -> tuple:
        return self[0], self[1]

    @property
    def key(self) -> TKey:
        return self[0]

    @property
    def value(self) -> TValue:
        return self[1]

    def to_string(self) -> str:
        return f"[{text(self[0])}, {text(self[1])}]"

    def __str__(self) -> str:
        return self.to_string()

    def __repr__(self) -> str:
        return f"KeyValuePair{self.to_string()}"

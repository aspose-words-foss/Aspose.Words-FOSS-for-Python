from __future__ import annotations

from typing import overload


class Person:
    def __init__(self, last: str, first: str, middle: str) -> None:
        self.last = last
        self.first = first
        self.middle = middle

    def clone(self) -> Person:
        return Person(self.last, self.first, self.middle)

    @overload
    def equals(self, obj: object, /) -> bool: ...

    @overload
    def equals(self, other: Person, /) -> bool: ...

    def equals(self, obj: object | Person, /) -> bool:
        if obj is None:
            return False
        if self is obj:
            return True
        if not isinstance(obj, Person):
            return False
        other = obj
        return (
            (self.last == other.last)
            and (self.first == other.first)
            and (self.middle == other.middle)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @property
    def first(self) -> str:
        return self.__first

    @first.setter
    def first(self, value: str) -> None:
        self.__first = value

    def get_hash_code(self) -> int:
        def wrap(value: int) -> int:
            value &= 0xFFFFFFFF
            return value - 0x100000000 if value >= 0x80000000 else value

        hash_code = wrap(hash(self.last)) if self.last is not None else 0
        hash_code = wrap(
            (hash_code * 397)
            ^ (wrap(hash(self.first)) if self.first is not None else 0)
        )
        hash_code = wrap(
            (hash_code * 397)
            ^ (wrap(hash(self.middle)) if self.middle is not None else 0)
        )
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def last(self) -> str:
        return self.__last

    @last.setter
    def last(self, value: str) -> None:
        self.__last = value

    @property
    def middle(self) -> str:
        return self.__middle

    @middle.setter
    def middle(self, value: str) -> None:
        self.__middle = value
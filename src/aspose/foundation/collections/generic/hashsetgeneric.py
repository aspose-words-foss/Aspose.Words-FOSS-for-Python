from typing import Generic, Iterator, TypeVar, overload

from aspose.foundation.collections.generic.isetgeneric import ISetGeneric

T = TypeVar("T")


class _Reference:
    __slots__ = ("item",)

    def __init__(self, item) -> None:
        self.item = item

    def __hash__(self) -> int:
        return id(self.item)

    def __eq__(self, other: object) -> bool:
        return isinstance(other, _Reference) and other.item is self.item


def _key(item):
    return _Reference(item) if isinstance(item, (list, bytearray, dict, set)) else item


class HashSetGeneric(ISetGeneric, Generic[T]):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, capacity: int, /) -> None: ...
    @overload
    def __init__(self, items: list[T], /) -> None: ...
    def __init__(self, capacity: int | list[T] = ..., /) -> None:
        self.__dictionary: dict = {}
        if capacity is ...:
            return
        if isinstance(capacity, int):
            # A dict takes no capacity, but .NET rejects a negative one.
            if capacity < 0:
                raise ValueError(
                    "Specified argument was out of the range of valid values. "
                    "(Parameter 'capacity')"
                )
            return
        for item in capacity:
            self.add(item)

    def add(self, item: T) -> bool:
        if item is None:
            raise TypeError("Value cannot be null. (Parameter 'key')")
        key = _key(item)
        if key in self.__dictionary:
            return False
        self.__dictionary[key] = item
        return True

    def clear(self) -> None:
        self.__dictionary.clear()

    def contains(self, item: T) -> bool:
        if item is None:
            raise TypeError("Value cannot be null. (Parameter 'key')")
        return _key(item) in self.__dictionary

    @property
    def count(self) -> int:
        return len(self.__dictionary)

    def get_enumerator(self) -> Iterator[T]:
        # As .NET's enumerator does, a key removed before it is reached is skipped.
        for key in list(self.__dictionary):
            if key in self.__dictionary:
                yield self.__dictionary[key]

    def __iter__(self) -> Iterator[T]:
        return iter(self.get_enumerator())

    def remove(self, item: T) -> bool:
        if item is None:
            raise TypeError("Value cannot be null. (Parameter 'key')")
        key = _key(item)
        if key not in self.__dictionary:
            return False
        del self.__dictionary[key]
        return True
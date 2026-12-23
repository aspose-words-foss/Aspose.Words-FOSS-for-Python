from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


class EnumeratorWrapperPalGeneric(Generic[T]):
    def __init__(self, wrappedEnumerator: Iterator[T]) -> None:
        self.__wrapped_enumerator: Iterator[T] = wrappedEnumerator
        self.__current: T = None

    @property
    def current(self) -> T:
        if hasattr(self.__wrapped_enumerator, "move_next"):
            return self.__wrapped_enumerator.current
        return self.__current

    def move_next(self) -> bool:
        if hasattr(self.__wrapped_enumerator, "move_next"):
            return self.__wrapped_enumerator.move_next()
        try:
            self.__current = next(self.__wrapped_enumerator)
        except StopIteration:
            return False
        return True

    def reset(self) -> None:
        self.__wrapped_enumerator.reset()

    @property
    def wrapped_enumerator(self) -> Iterator:
        return self.__wrapped_enumerator

    def __iter__(self):
        return self

    def __next__(self) -> T:
        if self.move_next():
            return self.current
        raise StopIteration
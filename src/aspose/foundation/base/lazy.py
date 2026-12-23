from typing import Generic, TypeVar

T = TypeVar("T")


class Lazy(Generic[T]):
    def __init__(self) -> None:
        self.__value: T = None

    def init_value(self) -> T:
        raise NotImplementedError

    @property
    def value(self) -> T:
        if self.__value is None:
            self.__value = self.init_value()
        return self.__value
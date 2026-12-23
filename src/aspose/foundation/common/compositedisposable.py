from typing import Generic, TypeVar

T = TypeVar("T")


class CompositeDisposable(Generic[T]):
    def __init__(self, items: list[T]) -> None:
        self.__items: list[T] = list(items)

    def dispose(self) -> None:
        for item in self.__items:
            if item is not None:
                item.dispose()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()

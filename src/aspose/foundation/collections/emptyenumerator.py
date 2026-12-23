from __future__ import annotations

from typing import Generic, Iterator, TypeVar

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

T = TypeVar("T")


class EmptyEnumerator(Generic[T]):
    __instance: Iterator[T]

    def __init__(self) -> None:
        pass

    @property
    def current(self) -> T | object:
        raise InvalidOperationException()

    def dispose(self) -> None:
        # Do nothing
        pass

    @staticmethod
    def get_instance() -> Iterator[T]:
        return EmptyEnumerator.__instance

    def move_next(self) -> bool:
        return False

    def reset(self) -> None:
        # Do nothing
        pass

    def __iter__(self) -> Iterator[T]:
        return self

    def __next__(self) -> T | object:
        if self.move_next():
            return self.current
        raise StopIteration

    @classmethod
    def _static_init(cls) -> None:
        cls.__instance = cls()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()


EmptyEnumerator._static_init()

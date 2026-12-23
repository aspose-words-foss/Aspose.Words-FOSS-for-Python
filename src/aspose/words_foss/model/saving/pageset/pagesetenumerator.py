from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterator


class PageSetEnumerator(ABC):
    @property
    @abstractmethod
    def current(self) -> int | object:
        raise NotImplementedError

    def dispose(self) -> None:
        # Nothing to dispose.
        pass

    def get_enumerator(self) -> Iterator[int]:
        return self

    @abstractmethod
    def move_next(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def reset(self) -> None:
        raise NotImplementedError

    def __iter__(self) -> Iterator[int]:
        return self.get_enumerator()

    def __next__(self) -> int:
        if self.move_next():
            return self.current
        raise StopIteration

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()

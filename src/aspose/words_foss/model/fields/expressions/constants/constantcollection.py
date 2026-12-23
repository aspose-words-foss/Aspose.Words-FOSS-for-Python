from __future__ import annotations

from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
else:
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')


class ConstantCollection:
    def __init__(self) -> None:
        self.__items: list[Constant] = []

    def add(self, constant: Constant) -> None:
        self.__items.append(constant)

    def add_range(self, constantCollection: ConstantCollection) -> None:
        self.__items.extend(constantCollection.__items)

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator[Constant]:
        return ConstantCollection.ConstantEnumerator(self)

    def __iter__(self) -> Iterator[Constant]:
        return iter(self.get_enumerator())

    def __getitem__(self, index: int) -> Constant:
        if not (0 <= index < len(self.__items)):
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection.")
        return self.__items[index]

    class ConstantEnumerator:
        def __init__(self, constants: ConstantCollection) -> None:
            self.__constants: ConstantCollection = constants
            self.__index: int = -1
            self.__aggregate_enumerator: ConstantCollection.ConstantEnumerator | None = None

        @property
        def current(self) -> object | Constant:
            if self.is_in_aggregate:
                return self.__aggregate_enumerator.current
            return self.__constants[self.__index]

        def dispose(self) -> None:
            pass  # Nothing to dispose.

        @property
        def is_in_aggregate(self) -> bool:
            return self.__aggregate_enumerator is not None

        def move_next(self) -> bool:
            if self.is_in_aggregate:
                if self.__aggregate_enumerator.move_next():
                    return True
                else:
                    self.__aggregate_enumerator = None

            while True:  # Break inside.
                self.__index += 1

                # RK Should this be done using HasNextCore?
                if self.__index == self.__constants.count:
                    return False

                if self.current.constant_type == ConstantType.Aggregate:
                    aggregate = self.current
                    self.__aggregate_enumerator = aggregate.values.get_enumerator()

                    if not self.__aggregate_enumerator.move_next():
                        self.__aggregate_enumerator = None
                    else:
                        return True
                else:
                    self.__aggregate_enumerator = None
                    return True

        def reset(self) -> None:
            self.__index = -1

        def __iter__(self) -> ConstantCollection.ConstantEnumerator:
            return self

        def __next__(self) -> Constant:
            if self.move_next():
                return self.current
            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()

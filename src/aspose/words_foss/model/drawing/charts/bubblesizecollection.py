from __future__ import annotations

import math
from typing import Iterator

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.charts.core.iseriesdatastore import ISeriesDataStore
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class BubbleSizeCollection:
    __non_loaded_bubble_size: float = float("nan")

    def __init__(self, seriesDataStore: ISeriesDataStore) -> None:
        self.__series_data_store: ISeriesDataStore = seriesDataStore
        self.__values: list[float] = []

    def clear(self) -> None:
        self.__values.clear()

    @property
    def count(self) -> int:
        if self.__series_data_store.is_bubble_size_supported:
            return self.__series_data_store.value_count
        return 0

    @property
    def format_code(self) -> str:
        value = self.__series_data_store.bubble_size_format_code
        return "" if value is None else value

    @format_code.setter
    def format_code(self, value: str) -> None:
        self.__series_data_store.bubble_size_format_code = value

    def get_enumerator(self) -> Iterator[float]:
        # Some bubble sizes may not yet be materialized, so use the special Enumerator class to materialize them
        # on access.
        return BubbleSizeCollection.Enumerator(self)

    def __iter__(self) -> Iterator[float]:
        return iter(self.get_enumerator())

    def insert(self, index: int, value: float) -> None:
        while len(self.__values) < index:
            self.__values.append(self.__non_loaded_bubble_size)
        if index < 0:
            raise ArgumentOutOfRangeException("index")
        self.__values.insert(index, value)

    @staticmethod
    def is_non_loaded_bubble_size(value: float) -> bool:
        return math.isnan(value)

    def materialize_item(self, index: int) -> float:

        while len(self.__values) <= index:
            self.__values.append(self.__non_loaded_bubble_size)

        if index < 0:
            raise ArgumentOutOfRangeException("index")

        if self.is_non_loaded_bubble_size(self.__values[index]):
            self.__values[index] = self.__series_data_store.get_bubble_size(index)
        else:
            # Only this class changes bubble size data in the series: let's insure that the value has not changed
            # in the corresponding DmlChartValueCollection since the last time.
            pass

        return self.__values[index]

    def remove(self, index: int) -> None:
        if len(self.__values) > index:
            if index < 0:
                raise ArgumentOutOfRangeException("index")
            self.__values.pop(index)

    def __getitem__(self, index: int) -> float:
        if (index < 0) or (index >= self.count):
            raise ArgumentOutOfRangeException("index")

        return self.materialize_item(index)

    def __setitem__(self, index: int, value: float) -> None:
        if not self.__series_data_store.is_bubble_size_supported:
            raise InvalidOperationException("This chart does not support bubble size.")

        if (index < 0) or (index >= self.count):
            raise ArgumentOutOfRangeException("index")

        while len(self.__values) <= index:
            self.__values.append(self.__non_loaded_bubble_size)

        self.__values[index] = value

        self.__series_data_store.change_bubble_size(value, index)

    class Enumerator:
        def __init__(self, collection: BubbleSizeCollection) -> None:
            self.__collection: BubbleSizeCollection = collection
            self.__current_index: int = -1

        @property
        def current(self) -> object | float:
            return self.__collection[self.__current_index]

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            self.__current_index += 1
            return self.__current_index < self.__collection.count

        def reset(self) -> None:
            self.__current_index = -1

        def __iter__(self) -> Iterator[float]:
            return self

        def __next__(self) -> float:
            if self.move_next():
                return self.current
            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()


from inspect import getattr_static as _static

BubbleSizeCollection.__init__ = _api.keywords(_static(BubbleSizeCollection, '__init__'), False, [['seriesDataStore']])

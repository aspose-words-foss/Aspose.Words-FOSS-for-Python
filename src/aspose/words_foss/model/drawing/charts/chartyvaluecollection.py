from __future__ import annotations

from typing import Iterator

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartyvalue import ChartYValue
    from aspose.words_foss.model.drawing.charts.chartyvaluetype import ChartYValueType
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.charts.core.iseriesdatastore import ISeriesDataStore
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class ChartYValueCollection:
    def __init__(self, seriesDataStore: ISeriesDataStore) -> None:
        self.__series_data_store: ISeriesDataStore = seriesDataStore
        self.__values: list[ChartYValue] = []

    def clear(self) -> None:
        self.__values.clear()

    @property
    def count(self) -> int:
        if self.__series_data_store.is_y_value_supported:
            return self.__series_data_store.value_count
        return 0

    def ensure_correct_data_type(self, value: ChartYValue) -> None:
        # The value must be of the correct data type, or be null.
        if value is None:
            return

        existing_value = self.get_first_not_null_value()
        if existing_value is None:
            self.__series_data_store.y_value_type = value.value_type
            return

        if existing_value.value_type != value.value_type:
            raise InvalidOperationException(
                "The value must be of the same type as the existing items in the collection.")

    @property
    def format_code(self) -> str:
        stored = self.__series_data_store.y_format_code
        return '' if stored is None else stored

    @format_code.setter
    def format_code(self, value: str) -> None:
        self.__series_data_store.y_format_code = value

    def get_enumerator(self) -> Iterator[ChartYValue]:
        # Some Y values may not yet be materialized, so use the special Enumerator class to materialize them
        # on access.
        return ChartYValueCollection.Enumerator(self)

    def __iter__(self) -> Iterator[ChartYValue]:
        return iter(self.get_enumerator())

    def get_first_not_null_value(self) -> ChartYValue:
        for value in self.__values:
            if value is not None:
                return value

        return None

    def insert(self, index: int, value: ChartYValue) -> None:
        self.ensure_correct_data_type(value)

        while len(self.__values) < index:
            self.__values.append(None)

        if index < 0:
            raise ArgumentOutOfRangeException("index")

        self.__values.insert(index, value)

    def materialize_item(self, index: int) -> ChartYValue:

        while len(self.__values) <= index:
            self.__values.append(None)

        if index < 0:
            raise ArgumentOutOfRangeException("index")

        if self.__values[index] is None:
            self.__values[index] = self.__series_data_store.get_y_value(index, self.value_type)
        else:
            # Only this class changes Y data in the series: let's insure that the value has not changed in the
            # corresponding DmlChartValueCollection collection since the last time.
            pass

        return self.__values[index]

    def remove(self, index: int) -> None:
        if len(self.__values) > index:
            if index < 0:
                raise ArgumentOutOfRangeException("index")
            del self.__values[index]

    def set_value(self, index: int, value: ChartYValue) -> None:
        self.ensure_correct_data_type(value)

        while len(self.__values) <= index:
            self.__values.append(None)

        if index < 0:
            raise ArgumentOutOfRangeException("index")

        self.__values[index] = value

    @property
    def value_type(self) -> ChartYValueType:
        existing_value = self.get_first_not_null_value()
        if existing_value is not None:
            return existing_value.value_type
        return self.__series_data_store.y_value_type

    def __getitem__(self, index: int) -> ChartYValue:
        if (index < 0) or (index >= self.count):
            raise ArgumentOutOfRangeException("index")

        return self.materialize_item(index)

    def __setitem__(self, index: int, value: ChartYValue) -> None:
        if not self.__series_data_store.is_y_value_supported:
            raise InvalidOperationException("This chart series does not support Y values.")

        if (index < 0) or (index >= self.count):
            raise ArgumentOutOfRangeException("index")

        self.set_value(index, value)

        self.__series_data_store.change_y_value(value, index)

    class Enumerator:
        def __init__(self, collection: ChartYValueCollection) -> None:
            self.__collection: ChartYValueCollection = collection
            self.__current_index: int = -1

        def __iter__(self) -> ChartYValueCollection.Enumerator:
            return self

        def __next__(self) -> ChartYValue:
            if self.move_next():
                return self.current
            raise StopIteration

        @property
        def current(self) -> object | ChartYValue:
            return self.__collection[self.__current_index]

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            self.__current_index += 1
            return self.__current_index < self.__collection.count

        def reset(self) -> None:
            self.__current_index = -1

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()


from inspect import getattr_static as _static

ChartYValueCollection.__init__ = _api.keywords(_static(ChartYValueCollection, '__init__'), False, [['seriesDataStore']])

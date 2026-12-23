from __future__ import annotations
from typing import Iterator, TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.emptyenumerator import EmptyEnumerator
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.update.ifieldupdatedataprovider import IFieldUpdateDataProvider
else:
    EmptyEnumerator = _lazy_import(globals(), 'EmptyEnumerator', 'aspose.foundation.collections.emptyenumerator', 'EmptyEnumerator')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field


class FieldUpdateDataProviderCollection:
    def __init__(self) -> None:
        self.__data_providers: list[IFieldUpdateDataProvider] = None

    def add(self, dataProvider: IFieldUpdateDataProvider) -> None:
        if not self.has_data_providers:
            self.__data_providers = []  # Create on the first demand.

        self.__data_providers.append(dataProvider)

    def get_data(self, field: 'Field') -> object:
        if self.has_data_providers:
            for data_provider in self.__data_providers:
                data = data_provider.get_data(field)
                if data is not None:
                    return data

        return None

    def get_enumerator(self) -> Iterator[IFieldUpdateDataProvider]:
        if self.has_data_providers:
            return iter(self.__data_providers)

        return EmptyEnumerator.get_instance()

    def __iter__(self):
        return iter(self.get_enumerator())

    def get_value(self, field: 'Field') -> Constant:
        if self.has_data_providers:
            for data_provider in self.__data_providers:
                value = data_provider.get_value(field)
                if value is not None:
                    return value

        return None

    @property
    def has_data_providers(self) -> bool:
        return self.__data_providers is not None

    def remove(self, dataProvider: IFieldUpdateDataProvider) -> None:
        if not self.has_data_providers:
            return

        if dataProvider in self.__data_providers:
            self.__data_providers.remove(dataProvider)

        if len(self.__data_providers) == 0:
            self.__data_providers = None
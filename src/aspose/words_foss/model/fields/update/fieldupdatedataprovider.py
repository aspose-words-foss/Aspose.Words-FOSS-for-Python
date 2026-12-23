from __future__ import annotations

from typing import TypeVar

from aspose.words_foss.model.fields.update.ifieldupdatedataprovider import IFieldUpdateDataProvider
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.update.fieldupdatedataprovidercollection import FieldUpdateDataProviderCollection
    from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

T = TypeVar("T", bound=IFieldUpdateDataProvider)


class FieldUpdateDataProvider:
    def __init__(self, updater: FieldUpdater, dataProviderCollection: FieldUpdateDataProviderCollection) -> None:
        self.__updater: FieldUpdater = updater
        self.__data_providers: FieldUpdateDataProviderCollection = dataProviderCollection

    def add(self, dataProvider: IFieldUpdateDataProvider) -> None:
        self.__data_providers.add(dataProvider)

    def ensure(self, dataProvider: T) -> T:
        result = self.get_of_type(type(dataProvider))
        if result is not None:
            return result  # type: ignore[return-value]

        self.__data_providers.add(dataProvider)

        return dataProvider

    def get_data(self, field: Field) -> object:
        return self.__data_providers.get_data(field)

    def get_of_type(self, type: type) -> IFieldUpdateDataProvider:
        result = None

        for provider in self.__data_providers:
            if provider.__class__ is type:
                result = provider

        return result

    def get_value(self, field: Field) -> Constant:
        # Treat display context as a data provider either.
        display_context = self.__updater.display_context
        if display_context is not None:
            value = display_context.get_field_value(field)
            if value is not None:
                return value

        return self.__data_providers.get_value(field)

    def remove(self, dataProvider: IFieldUpdateDataProvider) -> None:
        self.__data_providers.remove(dataProvider)
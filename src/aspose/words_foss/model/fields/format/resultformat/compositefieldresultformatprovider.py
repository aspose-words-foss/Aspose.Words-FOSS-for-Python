from __future__ import annotations
from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatprovider import IFieldResultFormatProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier
    from aspose.words_foss.model.fields.format.resultformat.compositefieldresultformatapplier import CompositeFieldResultFormatApplier
    from aspose.words_foss.model.text.inline import Inline
else:
    CompositeFieldResultFormatApplier = _lazy_import(globals(), 'CompositeFieldResultFormatApplier', 'aspose.words_foss.model.fields.format.resultformat.compositefieldresultformatapplier', 'CompositeFieldResultFormatApplier')


class CompositeFieldResultFormatProvider(IFieldResultFormatProvider):
    def __init__(self) -> None:
        self.__providers: list[IFieldResultFormatProvider] = []

    def append_provider(self, provider: IFieldResultFormatProvider) -> None:
        if self.has_provider(provider):
            return

        self.__providers.append(provider)

    def get_format_applier(self) -> IFieldResultFormatApplier:
        applier = CompositeFieldResultFormatApplier()

        for provider in self.__providers:
            applier.add_applier(provider.get_format_applier())

        return applier

    def get_source_node(self) -> Inline:
        if self.is_empty:
            return None

        for i in range(len(self.__providers) - 1, -1, -1):
            node = self.__providers[i].get_source_node()
            if node is not None:
                return node

        return None

    def has_provider(self, provider: IFieldResultFormatProvider) -> bool:
        provider_type = type(provider)

        for existed_provider in self.__providers:
            if type(existed_provider) is provider_type:
                return True

        return False

    def insert_provider(self, provider: IFieldResultFormatProvider) -> None:
        if self.has_provider(provider):
            return

        self.__providers.insert(0, provider)

    @property
    def is_empty(self) -> bool:
        return len(self.__providers) == 0
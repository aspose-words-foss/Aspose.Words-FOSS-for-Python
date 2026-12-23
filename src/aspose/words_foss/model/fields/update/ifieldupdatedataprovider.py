from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field


class IFieldUpdateDataProvider(ABC):

    @abstractmethod
    def get_data(self, field: 'Field') -> object:
        raise NotImplementedError

    @abstractmethod
    def get_value(self, field: 'Field') -> Constant:
        raise NotImplementedError
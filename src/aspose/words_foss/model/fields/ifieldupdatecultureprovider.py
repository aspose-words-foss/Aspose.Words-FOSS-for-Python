from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.globalization import CultureInfo


class IFieldUpdateCultureProvider(ABC):
    @abstractmethod
    def get_culture(self, culture: str, field: "Field") -> CultureInfo:
        from aspose.words_foss.model.fields.field import Field

        raise NotImplementedError
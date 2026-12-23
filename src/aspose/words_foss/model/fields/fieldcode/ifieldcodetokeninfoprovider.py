from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType


class IFieldCodeTokenInfoProvider(ABC):
    @abstractmethod
    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        raise NotImplementedError
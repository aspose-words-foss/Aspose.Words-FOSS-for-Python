from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange


class IFieldResult(ABC):
    @abstractmethod
    def get_field_result_range(self) -> NodeRange:
        raise NotImplementedError

    @abstractmethod
    def get_field_result_value(self) -> Constant:
        raise NotImplementedError
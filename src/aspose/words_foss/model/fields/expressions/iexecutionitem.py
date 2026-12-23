from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantstack import ConstantStack


class IExecutionItem(ABC):
    @abstractmethod
    def evaluate(self, calculationStack: "ConstantStack") -> "Constant":
        raise NotImplementedError
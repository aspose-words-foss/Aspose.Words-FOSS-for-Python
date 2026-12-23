from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.text.runpr import RunPr


class IFieldRunPrProvider(ABC):
    @abstractmethod
    def get_run_pr(self) -> "RunPr":
        raise NotImplementedError
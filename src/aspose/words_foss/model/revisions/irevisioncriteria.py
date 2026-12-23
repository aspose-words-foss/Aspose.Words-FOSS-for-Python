from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.revision import Revision


class IRevisionCriteria(ABC):
    @abstractmethod
    def is_match(self, revision: "Revision") -> bool:
        raise NotImplementedError
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING  # integrate_port public_api
if TYPE_CHECKING:
    from aspose.words_foss.model.bibliography.corporate import Corporate
    from aspose.words_foss.model.bibliography.personcollection import PersonCollection


class Contributor(ABC):
    def __init__(self) -> None:
        pass

    @abstractmethod
    def clone(self) -> Contributor:
        raise NotImplementedError

    def as_corporate(self) -> Corporate:
        """This object as Corporate, None if it is not one."""
        from aspose.words_foss.model.bibliography.corporate import Corporate
        return self if isinstance(self, Corporate) else None

    def as_person_collection(self) -> PersonCollection:
        """This object as PersonCollection, None if it is not one."""
        from aspose.words_foss.model.bibliography.personcollection import PersonCollection
        return self if isinstance(self, PersonCollection) else None

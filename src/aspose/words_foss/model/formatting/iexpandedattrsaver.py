from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection


class IExpandedAttrSaver(ABC):
    @abstractmethod
    def save(self, dstAttrs: "AttrCollection", key: int, value: object) -> None:
        raise NotImplementedError
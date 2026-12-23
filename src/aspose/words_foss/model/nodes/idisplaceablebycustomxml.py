from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType


class IDisplaceableByCustomXml(ABC):
    @property
    @abstractmethod
    def displaced_by_custom_xml(self) -> DisplacedByType:
        raise NotImplementedError

    @displaced_by_custom_xml.setter
    @abstractmethod
    def displaced_by_custom_xml(self, value: DisplacedByType) -> None:
        raise NotImplementedError
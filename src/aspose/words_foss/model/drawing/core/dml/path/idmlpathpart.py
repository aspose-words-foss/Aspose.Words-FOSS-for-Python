from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype import DmlPathPartType

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder


class IDmlPathPart(ABC):
    @abstractmethod
    def clone(self) -> "IDmlPathPart":
        raise NotImplementedError

    @property
    @abstractmethod
    def path_part_type(self) -> DmlPathPartType:
        raise NotImplementedError

    @abstractmethod
    def write(self, builder: "NrxXmlBuilder") -> None:
        raise NotImplementedError
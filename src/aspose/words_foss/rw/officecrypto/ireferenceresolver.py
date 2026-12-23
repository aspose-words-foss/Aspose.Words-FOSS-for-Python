from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from dotnet.encoding import MemoryStream

if TYPE_CHECKING:
    from aspose.words_foss.rw.officecrypto.reference import Reference


class IReferenceResolver(ABC):
    @abstractmethod
    def resolve(self, reference: "Reference") -> MemoryStream:
        raise NotImplementedError
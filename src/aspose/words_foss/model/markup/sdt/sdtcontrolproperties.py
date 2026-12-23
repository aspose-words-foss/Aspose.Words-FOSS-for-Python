from __future__ import annotations

import copy
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType


class SdtControlProperties(ABC):
    def clone(self) -> SdtControlProperties:
        return copy.copy(self)

    @property
    @abstractmethod
    def type_(self) -> SdtType:
        raise NotImplementedError
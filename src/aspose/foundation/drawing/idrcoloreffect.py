from __future__ import annotations

from abc import ABC, abstractmethod
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor


class IDrColorEffect(ABC):
    @overload
    def apply(self, color: DrColor, /) -> DrColor: ...

    @overload
    def apply(self, imageBytes: list[int], /) -> list[int]: ...

    @abstractmethod
    def apply(self, color: DrColor | list[int], /) -> DrColor | list[int]:
        raise NotImplementedError
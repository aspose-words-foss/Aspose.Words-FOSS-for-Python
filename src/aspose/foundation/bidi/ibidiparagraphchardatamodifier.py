from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.bidi.bidichardata import BidiCharData


class IBidiParagraphCharDataModifier(ABC):
    @abstractmethod
    def modify(self, paragraph: "BidiParagraph", textData: list[BidiCharData]) -> None:
        raise NotImplementedError
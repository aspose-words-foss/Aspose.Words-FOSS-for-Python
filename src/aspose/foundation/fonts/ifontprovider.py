from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.foundation.fonts.truetype.ttfont import TTFont


class IFontProvider(ABC):
    @abstractmethod
    def fetch_tt_font(self, familyName: str, style: FontStyle) -> TTFont:
        raise NotImplementedError

    @abstractmethod
    def get_fallback_font(self, font: TTFont, charCode: int, useCharacterReplacements: bool) -> TTFont:
        raise NotImplementedError

    @abstractmethod
    def get_tt_font(self, familyName: str, style: FontStyle) -> TTFont:
        raise NotImplementedError
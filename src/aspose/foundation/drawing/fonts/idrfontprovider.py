from __future__ import annotations
from abc import abstractmethod
from typing import overload

from aspose.foundation.fonts.ifontprovider import IFontProvider
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.drawing.fonts.drfont import DrFont
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle


class IDrFontProvider(IFontProvider):
    @overload
    def fetch_dr_font(self, familyName: str, sizePoints: float, style: FontStyle, /) -> DrFont: ...

    @overload
    def fetch_dr_font(self, familyName: str, sizePoints: float, actualStyle: FontStyle, fontFaceStyle: FontStyle, isVertical: bool, /) -> DrFont: ...

    @abstractmethod
    def fetch_dr_font(self, familyName: str, sizePoints: float, style: FontStyle, fontFaceStyle: FontStyle = ..., isVertical: bool = ..., /) -> DrFont:
        raise NotImplementedError
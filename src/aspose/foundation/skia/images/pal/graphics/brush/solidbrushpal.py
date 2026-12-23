from __future__ import annotations
from aspose.foundation.skia.images.pal.graphics.brush.nativebrushpal import NativeBrushPal
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor


class SolidBrushPal(NativeBrushPal):
    def __init__(self, color: DrColor) -> None:
        super().__init__()
        sk_color = NativeBrushPal.dr_color_to_sk_color(color)
        self.color = sk_color
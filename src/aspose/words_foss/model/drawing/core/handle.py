from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.handlepositionvalue import HandlePositionValue
    from aspose.words_foss.model.drawing.core.pathvalue import PathValue
else:
    PathValue = _lazy_import(globals(), 'PathValue', 'aspose.words_foss.model.drawing.core.pathvalue', 'PathValue')


class Handle:
    def __init__(self) -> None:
        self.HasRadiusRange: bool = False
        self.HasXYRange: bool = False
        self.HasMap: bool = False
        self.HasPolar: bool = False
        self.HasSwitch: bool = False
        self.HasInvX: bool = False
        self.HasInvY: bool = False
        self.PositionX: HandlePositionValue = None
        self.PositionY: HandlePositionValue = None
        self.PolarX: PathValue = PathValue()
        self.PolarY: PathValue = PathValue()
        self.XMin: PathValue = PathValue()
        self.XMax: PathValue = PathValue()
        self.YMin: PathValue = PathValue()
        self.YMax: PathValue = PathValue()

    def get_flags(self) -> int:
        flags = 0

        flags |= 0x2000 if self.HasRadiusRange else 0
        flags |= 0x1000 if self.PolarY.is_formula else 0
        flags |= 0x0800 if self.PolarX.is_formula else 0
        flags |= 0x0400 if self.YMax.is_formula else 0
        flags |= 0x0200 if self.YMin.is_formula else 0
        flags |= 0x0100 if self.XMax.is_formula else 0
        flags |= 0x0080 if self.XMin.is_formula else 0
        flags |= 0x0020 if self.HasXYRange else 0
        flags |= 0x0010 if self.HasMap else 0
        flags |= 0x08 if self.HasPolar else 0
        flags |= 0x04 if self.HasSwitch else 0
        flags |= 0x02 if self.HasInvY else 0
        flags |= 0x01 if self.HasInvX else 0

        return flags
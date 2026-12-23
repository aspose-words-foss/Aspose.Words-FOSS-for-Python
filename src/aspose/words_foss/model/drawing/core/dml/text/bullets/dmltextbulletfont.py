from __future__ import annotations

import copy

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlfont import DmlFont


class DmlTextBulletFont:
    def __init__(self) -> None:
        self.__font: DmlFont | None = None

    def clone(self) -> DmlTextBulletFont:
        lhs = copy.copy(self)
        if self.__font is not None:
            lhs.__font = self.__font.clone()
        return lhs

    @property
    def follow_text(self) -> bool:
        return self.__font is None

    @property
    def font(self) -> DmlFont:
        return self.__font

    @font.setter
    def font(self, value: DmlFont) -> None:
        if value is None:
            return
        self.__font = value
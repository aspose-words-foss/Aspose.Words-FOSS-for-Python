from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
else:
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')


class DmlSolidFill(DmlFill):

    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, color: DmlColor, /) -> None: ...

    def __init__(self, color: DmlColor = ..., /) -> None:
        super().__init__()
        self.__color: DmlColor | None = None
        if color is not ...:
            self.__color = color

    def apply_style_color(self, styleColor: DmlColor) -> None:
        self.color.apply_style_color(styleColor)

    def clone(self) -> DmlFill:
        result = DmlSolidFill()
        result.color = self.color.clone()
        return result

    @property
    def color(self) -> DmlColor:
        if self.__color is None:
            self.__color = DmlHexRgbColor()
        return self.__color

    @color.setter
    def color(self, value: DmlColor) -> None:
        self.__color = value

    @property
    def dml_color_internal(self) -> DmlColor:
        return self.color

    @dml_color_internal.setter
    def dml_color_internal(self, value: DmlColor) -> None:
        self.color = value

    @property
    def dml_fill_type(self) -> DmlFillType:
        return DmlFillType.SolidFill

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False
        value: DmlSolidFill = obj
        return value.color == self.color

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_value = super().get_hash_code()
        hash_value ^= self.color.get_hash_code()
        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_color_empty(self) -> bool:
        return self.color.is_empty
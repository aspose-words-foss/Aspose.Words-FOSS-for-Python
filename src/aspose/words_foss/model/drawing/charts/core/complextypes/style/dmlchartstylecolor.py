from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')


class DmlChartStyleColor(DmlColor):
    def __init__(self) -> None:
        super().__init__()
        self.__value: str = None

    def clone(self) -> DmlColor:
        result = DmlChartStyleColor()
        result.value = self.value
        self.copy_color_modifiers_to(result)
        return result

    @property
    def color_index(self) -> int:
        index = formatterpal.try_parse_int(self.__value)
        return index if index >= 0 else 0

    @property
    def color_type(self) -> DmlColorType:
        return DmlColorType.ChartStyleColor

    def create_unmodified_color(self, themeProvider: IThemeProvider) -> DrColor:
        # Now only reading/writing is supported.
        return None

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False
        value = obj
        return value.value == self.value

    def get_hash_code(self) -> int:
        result = super().get_hash_code()
        result ^= hash(self.value)
        return result

    @property
    def is_auto(self) -> bool:
        return self.value == "auto"

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        self.__value = value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()
from __future__ import annotations
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tablelayout.layoutwidth import LayoutWidth
    from aspose.foundation.base import convertutilcore
else:
    LayoutWidth = _lazy_import(globals(), 'LayoutWidth', 'aspose.words_foss.model.tablelayout.layoutwidth', 'LayoutWidth')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')


class Column:
    def __init__(self) -> None:
        self.__preferred_width: PreferredWidth = PreferredWidth.Auto
        self.__layout_width: LayoutWidth = LayoutWidth()
        self.__effective_preferred_width: PreferredWidth = None
        self.__effective_layout_width: LayoutWidth = None
        self.__calculated_width: float = 0.0

    @property
    def calculated_width(self) -> float:
        return self.__calculated_width

    @calculated_width.setter
    def calculated_width(self, value: float) -> None:
        self.__calculated_width = value

    @property
    def effective_layout_width(self) -> LayoutWidth:
        return self.__effective_layout_width

    @effective_layout_width.setter
    def effective_layout_width(self, value: LayoutWidth) -> None:
        self.__effective_layout_width = value

    @property
    def effective_preferred_width(self) -> PreferredWidth:
        return self.__effective_preferred_width

    @effective_preferred_width.setter
    def effective_preferred_width(self, value: PreferredWidth) -> None:
        self.__effective_preferred_width = value

    def ensure_column_has_layout_width(self) -> None:
        self.layout_width.min = max(self.layout_width.min, convertutilcore.MinSizePoint)  # 1 px.
        self.layout_width.max = max(self.layout_width.max, convertutilcore.MinSizePoint)  # 1 px.

    def initialize_effective_width(self) -> None:
        self.__effective_preferred_width = self.__preferred_width
        self.__effective_layout_width = self.__layout_width.clone()

    @property
    def layout_width(self) -> LayoutWidth:
        return self.__layout_width

    @layout_width.setter
    def layout_width(self, value: LayoutWidth) -> None:
        self.__layout_width = value

    @property
    def preferred_width(self) -> PreferredWidth:
        return self.__preferred_width

    @preferred_width.setter
    def preferred_width(self, value: PreferredWidth) -> None:
        self.__preferred_width = value
from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.dml.styles.dmlstylereferencebase import DmlStyleReferenceBase
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider

if TYPE_CHECKING:
    from aspose.words_foss.model.themes.effectstyle import EffectStyle


class DmlEffectReference(DmlStyleReferenceBase):

    def __init__(self) -> None:
        super().__init__()
        self.__style_matrix_index: int = 0

    def get_effect_style(self, theme: IThemeProvider) -> 'EffectStyle':
        # Zero index disables effects.
        if self.style_matrix_index == 0 or theme is None:
            return None

        # In theme effect references have zero based indexes, but in document one based.
        return theme.get_effect_style(self.style_matrix_index - 1)

    @property
    def style_matrix_index(self) -> int:
        return self.__style_matrix_index

    @style_matrix_index.setter
    def style_matrix_index(self, value: int) -> None:
        self.__style_matrix_index = value
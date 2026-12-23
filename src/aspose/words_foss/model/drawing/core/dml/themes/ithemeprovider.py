from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from aspose.words_foss.model.themes.themecolor import ThemeColor
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.themes.effectstyle import EffectStyle


class IThemeProvider(ABC):
    @abstractmethod
    def get_background_fill_style(self, index: int) -> "DmlFill":
        raise NotImplementedError

    @abstractmethod
    def get_effect_style(self, index: int) -> "EffectStyle":
        raise NotImplementedError

    @abstractmethod
    def get_fill_style(self, index: int) -> "DmlFill":
        raise NotImplementedError

    @abstractmethod
    def get_font_name(self, themeFont: ThemeFontCore) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_line_style(self, index: int) -> "DmlOutline":
        raise NotImplementedError

    @abstractmethod
    def get_theme_color(self, color: ThemeColor) -> "DmlColor":
        raise NotImplementedError

    @abstractmethod
    def on_change(self) -> None:
        raise NotImplementedError
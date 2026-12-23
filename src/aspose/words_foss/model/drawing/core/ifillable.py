from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from dotnet.drawing import Color
from aspose.words_foss.model.themes.themecolor import ThemeColor
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.model.drawing.core.ifill import IFill
    from aspose.words_foss.model.drawing.patterntype import PatternType
    from aspose.words_foss.model.drawing.presettexture import PresetTexture
    from aspose.words_foss.model.drawing.texturealignment import TextureAlignment

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.gradientstopcollection import GradientStopCollection
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider


class IFillable(ABC):
    @property
    @abstractmethod
    def fill_type(self) -> FillTypeCore:
        raise NotImplementedError

    @property
    @abstractmethod
    def fillable_back_color(self) -> Color:
        raise NotImplementedError

    @fillable_back_color.setter
    @abstractmethod
    def fillable_back_color(self, value: Color) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def fillable_back_theme_color(self) -> ThemeColor:
        raise NotImplementedError

    @fillable_back_theme_color.setter
    @abstractmethod
    def fillable_back_theme_color(self, value: ThemeColor) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def fillable_back_tint_and_shade(self) -> float:
        raise NotImplementedError

    @fillable_back_tint_and_shade.setter
    @abstractmethod
    def fillable_back_tint_and_shade(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def fillable_base_fore_color(self) -> Color:
        raise NotImplementedError

    @property
    @abstractmethod
    def fillable_fore_color(self) -> Color:
        raise NotImplementedError

    @fillable_fore_color.setter
    @abstractmethod
    def fillable_fore_color(self, value: Color) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def fillable_fore_theme_color(self) -> ThemeColor:
        raise NotImplementedError

    @fillable_fore_theme_color.setter
    @abstractmethod
    def fillable_fore_theme_color(self, value: ThemeColor) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def fillable_fore_tint_and_shade(self) -> float:
        raise NotImplementedError

    @fillable_fore_tint_and_shade.setter
    @abstractmethod
    def fillable_fore_tint_and_shade(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def fillable_image_bytes(self) -> list[int]:
        raise NotImplementedError

    @property
    @abstractmethod
    def fillable_theme_provider(self) -> "IThemeProvider":
        raise NotImplementedError

    @property
    @abstractmethod
    def fillable_transparency(self) -> float:
        raise NotImplementedError

    @fillable_transparency.setter
    @abstractmethod
    def fillable_transparency(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def fillable_visible(self) -> bool:
        raise NotImplementedError

    @fillable_visible.setter
    @abstractmethod
    def fillable_visible(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def filled_color(self) -> Color:
        raise NotImplementedError

    @filled_color.setter
    @abstractmethod
    def filled_color(self, value: Color) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_pattern_type(self) -> PatternType:
        raise NotImplementedError

    @abstractmethod
    def get_preset_texture(self) -> PresetTexture:
        raise NotImplementedError

    @abstractmethod
    def get_transparency(self, color: "DmlColor") -> float:
        raise NotImplementedError

    @property
    @abstractmethod
    def gradient_angle(self) -> float:
        raise NotImplementedError

    @gradient_angle.setter
    @abstractmethod
    def gradient_angle(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def gradient_stops(self) -> "GradientStopCollection":
        raise NotImplementedError

    @property
    @abstractmethod
    def gradient_style(self) -> GradientStyle:
        raise NotImplementedError

    @property
    @abstractmethod
    def gradient_variant(self) -> GradientVariant:
        raise NotImplementedError

    @property
    @abstractmethod
    def old_on(self) -> bool:
        raise NotImplementedError

    @old_on.setter
    @abstractmethod
    def old_on(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def old_opacity(self) -> float:
        raise NotImplementedError

    @old_opacity.setter
    @abstractmethod
    def old_opacity(self, value: float) -> None:
        raise NotImplementedError

    @abstractmethod
    def one_color_gradient(self, style: GradientStyle, variant: GradientVariant, degree: float) -> None:
        raise NotImplementedError

    @abstractmethod
    def patterned(self, patternType: PatternType) -> None:
        raise NotImplementedError

    @abstractmethod
    def preset_textured(self, presetTexture: PresetTexture) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def rotate_with_object(self) -> bool:
        raise NotImplementedError

    @rotate_with_object.setter
    @abstractmethod
    def rotate_with_object(self, value: bool) -> None:
        raise NotImplementedError

    @abstractmethod
    def set_fill(self, fill: IFill) -> None:
        raise NotImplementedError

    @abstractmethod
    def set_image(self, imageBytes: list[int]) -> None:
        raise NotImplementedError

    @abstractmethod
    def set_transparency(self, color: "DmlColor", value: float) -> None:
        raise NotImplementedError

    @abstractmethod
    def solid(self) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def texture_alignment(self) -> TextureAlignment:
        raise NotImplementedError

    @texture_alignment.setter
    @abstractmethod
    def texture_alignment(self, value: TextureAlignment) -> None:
        raise NotImplementedError

    @abstractmethod
    def two_color_gradient(self, style: GradientStyle, variant: GradientVariant) -> None:
        raise NotImplementedError
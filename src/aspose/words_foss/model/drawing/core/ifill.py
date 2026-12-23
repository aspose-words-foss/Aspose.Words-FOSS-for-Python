from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.core.gradientcolor import GradientColor
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.ifillable import IFillable


class IFill(ABC):
    @property
    @abstractmethod
    def angle(self) -> float:
        raise NotImplementedError

    @angle.setter
    @abstractmethod
    def angle(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def color_2_internal(self) -> DrColor:
        raise NotImplementedError

    @color_2_internal.setter
    @abstractmethod
    def color_2_internal(self, value: DrColor) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def color_internal(self) -> DrColor:
        raise NotImplementedError

    @color_internal.setter
    @abstractmethod
    def color_internal(self, value: DrColor) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def color_internal_unmodified(self) -> DrColor:
        raise NotImplementedError

    @property
    @abstractmethod
    def fill_type(self) -> FillTypeCore:
        raise NotImplementedError

    @fill_type.setter
    @abstractmethod
    def fill_type(self, value: FillTypeCore) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def focus(self) -> int:
        raise NotImplementedError

    @focus.setter
    @abstractmethod
    def focus(self, value: int) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def focus_left(self) -> float:
        raise NotImplementedError

    @focus_left.setter
    @abstractmethod
    def focus_left(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def focus_top(self) -> float:
        raise NotImplementedError

    @focus_top.setter
    @abstractmethod
    def focus_top(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def gradient_colors(self) -> list[GradientColor]:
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
    def image_bytes(self) -> list[int]:
        raise NotImplementedError

    @property
    @abstractmethod
    def lock_aspect_ratio(self) -> bool:
        raise NotImplementedError

    @lock_aspect_ratio.setter
    @abstractmethod
    def lock_aspect_ratio(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def on(self) -> bool:
        raise NotImplementedError

    @on.setter
    @abstractmethod
    def on(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def opacity(self) -> float:
        raise NotImplementedError

    @opacity.setter
    @abstractmethod
    def opacity(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def opacity_2(self) -> float:
        raise NotImplementedError

    @opacity_2.setter
    @abstractmethod
    def opacity_2(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def parent(self) -> "IFillable":
        raise NotImplementedError

    @parent.setter
    @abstractmethod
    def parent(self, value: "IFillable") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def rotate_with_shape(self) -> bool:
        raise NotImplementedError

    @rotate_with_shape.setter
    @abstractmethod
    def rotate_with_shape(self, value: bool) -> None:
        raise NotImplementedError

    @abstractmethod
    def set_image_bytes(self, imageBytes: list[int]) -> None:
        raise NotImplementedError
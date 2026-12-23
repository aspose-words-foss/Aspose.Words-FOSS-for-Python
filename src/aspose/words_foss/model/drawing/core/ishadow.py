from __future__ import annotations
from abc import ABC, abstractmethod

from dotnet.drawing import Color
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shadowtype import ShadowType


class IShadow(ABC):
    @abstractmethod
    def remove_shadow(self) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def shadow_colors(self) -> Color:
        raise NotImplementedError

    @shadow_colors.setter
    @abstractmethod
    def shadow_colors(self, value: Color) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def shadow_transparency(self) -> float:
        raise NotImplementedError

    @shadow_transparency.setter
    @abstractmethod
    def shadow_transparency(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def shadow_type(self) -> ShadowType:
        raise NotImplementedError

    @shadow_type.setter
    @abstractmethod
    def shadow_type(self, value: ShadowType) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def visible(self) -> bool:
        raise NotImplementedError
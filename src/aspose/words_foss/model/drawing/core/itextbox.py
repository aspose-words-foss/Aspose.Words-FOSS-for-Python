from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode


class ITextBox(ABC):

    @abstractmethod
    def get_horizontal_margins_i_text_box(self) -> float:
        raise NotImplementedError

    @property
    @abstractmethod
    def has_vertical_text_flow_i_text_box(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def markup_language_i_text_box(self) -> ShapeMarkupLanguage:
        raise NotImplementedError

    @property
    @abstractmethod
    def text_box_wrap_mode_i_text_box(self) -> TextBoxWrapMode:
        raise NotImplementedError

    @property
    @abstractmethod
    def textbox_layout_flow_i_text_box(self) -> LayoutFlow:
        raise NotImplementedError
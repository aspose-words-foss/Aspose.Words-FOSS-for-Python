from __future__ import annotations
from abc import ABC, abstractmethod

from dotnet.drawing import Color
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.adjustmentcollection import AdjustmentCollection
    from dotnet.drawing import Size
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.drawing.core.horizontalrule import HorizontalRule
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.drawing.ole.oleformat import OleFormat
    from aspose.words_foss.model.drawing.shadowtype import ShadowType
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.textboxanchor import TextBoxAnchor
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
    from aspose.words_foss.model.drawing.textpath import TextPath
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class Graphic(ABC):
    def __init__(self) -> None:
        self._shape: ShapeBase = None

    @property
    @abstractmethod
    def adjustments(self) -> AdjustmentCollection:
        raise NotImplementedError

    @property
    @abstractmethod
    def alternative_text(self) -> str:
        raise NotImplementedError

    @alternative_text.setter
    @abstractmethod
    def alternative_text(self, value: str) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def aspect_ratio_locked(self) -> bool:
        raise NotImplementedError

    @aspect_ratio_locked.setter
    @abstractmethod
    def aspect_ratio_locked(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def bi_level(self) -> bool:
        raise NotImplementedError

    @bi_level.setter
    @abstractmethod
    def bi_level(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def brightness(self) -> float:
        raise NotImplementedError

    @brightness.setter
    @abstractmethod
    def brightness(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def contrast(self) -> float:
        raise NotImplementedError

    @contrast.setter
    @abstractmethod
    def contrast(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def coord_origin_x(self) -> int:
        raise NotImplementedError

    @coord_origin_x.setter
    @abstractmethod
    def coord_origin_x(self, value: int) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def coord_origin_y(self) -> int:
        raise NotImplementedError

    @coord_origin_y.setter
    @abstractmethod
    def coord_origin_y(self, value: int) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def coord_size_height(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def coord_size_width(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def crop_bottom(self) -> float:
        raise NotImplementedError

    @crop_bottom.setter
    @abstractmethod
    def crop_bottom(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def crop_left(self) -> float:
        raise NotImplementedError

    @crop_left.setter
    @abstractmethod
    def crop_left(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def crop_right(self) -> float:
        raise NotImplementedError

    @crop_right.setter
    @abstractmethod
    def crop_right(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def crop_top(self) -> float:
        raise NotImplementedError

    @crop_top.setter
    @abstractmethod
    def crop_top(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def decorative(self) -> bool:
        raise NotImplementedError

    @decorative.setter
    @abstractmethod
    def decorative(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def extrusion_enabled(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def fit_shape_to_text(self) -> bool:
        raise NotImplementedError

    @fit_shape_to_text.setter
    @abstractmethod
    def fit_shape_to_text(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def flip_orientation(self) -> FlipOrientation:
        raise NotImplementedError

    @flip_orientation.setter
    @abstractmethod
    def flip_orientation(self, value: FlipOrientation) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def gray_scale(self) -> bool:
        raise NotImplementedError

    @gray_scale.setter
    @abstractmethod
    def gray_scale(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def hidden(self) -> bool:
        raise NotImplementedError

    @hidden.setter
    @abstractmethod
    def hidden(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def horizontal_rule(self) -> HorizontalRule:
        raise NotImplementedError

    @property
    @abstractmethod
    def internal_margin_bottom(self) -> float:
        raise NotImplementedError

    @internal_margin_bottom.setter
    @abstractmethod
    def internal_margin_bottom(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def internal_margin_left(self) -> float:
        raise NotImplementedError

    @internal_margin_left.setter
    @abstractmethod
    def internal_margin_left(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def internal_margin_right(self) -> float:
        raise NotImplementedError

    @internal_margin_right.setter
    @abstractmethod
    def internal_margin_right(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def internal_margin_top(self) -> float:
        raise NotImplementedError

    @internal_margin_top.setter
    @abstractmethod
    def internal_margin_top(self, value: float) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_horizontal_rule(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_word_art(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def layout_flow(self) -> LayoutFlow:
        raise NotImplementedError

    @layout_flow.setter
    @abstractmethod
    def layout_flow(self, value: LayoutFlow) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def name(self) -> str:
        raise NotImplementedError

    @name.setter
    @abstractmethod
    def name(self, value: str) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def ole_format(self) -> OleFormat:
        raise NotImplementedError

    @abstractmethod
    def remove_shadow(self) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def rotation(self) -> float:
        raise NotImplementedError

    @rotation.setter
    @abstractmethod
    def rotation(self, value: float) -> None:
        raise NotImplementedError

    @abstractmethod
    def set_coord_size_height_safe(self, height: int) -> None:
        raise NotImplementedError

    def set_coord_size_safe(self, value: Size) -> None:
        self.set_coord_size_width_safe(value.width)
        self.set_coord_size_height_safe(value.height)

    @abstractmethod
    def set_coord_size_width_safe(self, width: int) -> None:
        raise NotImplementedError

    def set_h_ref(self, href: str) -> None:
        if stringutil.has_chars(href):
            self._shape.set_shape_attr_internal(shapeattr.HyperlinkAddress, href)
        else:
            self._shape.remove_shape_attr_internal(shapeattr.HyperlinkAddress)

    @abstractmethod
    def set_height_core(self, value: float, isThrow: bool) -> None:
        raise NotImplementedError

    @abstractmethod
    def set_width_core(self, value: float, isThrow: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def shadow_color(self) -> Color:
        raise NotImplementedError

    @shadow_color.setter
    @abstractmethod
    def shadow_color(self, value: Color) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def shadow_enabled(self) -> bool:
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
    def shape_type(self) -> ShapeType:
        raise NotImplementedError

    @property
    @abstractmethod
    def text_box_anchor(self) -> TextBoxAnchor:
        raise NotImplementedError

    @text_box_anchor.setter
    @abstractmethod
    def text_box_anchor(self, value: TextBoxAnchor) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def text_box_no_text_rotation(self) -> bool:
        raise NotImplementedError

    @text_box_no_text_rotation.setter
    @abstractmethod
    def text_box_no_text_rotation(self, value: bool) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def text_box_wrap_mode(self) -> TextBoxWrapMode:
        raise NotImplementedError

    @text_box_wrap_mode.setter
    @abstractmethod
    def text_box_wrap_mode(self, value: TextBoxWrapMode) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def text_path(self) -> TextPath:
        raise NotImplementedError

    @property
    @abstractmethod
    def title(self) -> str:
        raise NotImplementedError

    @title.setter
    @abstractmethod
    def title(self, value: str) -> None:
        raise NotImplementedError
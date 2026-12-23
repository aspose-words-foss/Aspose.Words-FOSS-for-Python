from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation.base import debug
from dotnet.drawing import Color
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.drawing.shape import Shape


class Shape_partial_part_6:
    @staticmethod
    def create_horizontal_rule(doc: Document) -> Shape:
        from aspose.words_foss.model.drawing.core.horizontalrule import HorizontalRule
        from aspose.words_foss.model.drawing.shape import Shape
        from aspose.words_foss.model.drawing.shapetype import ShapeType
        from aspose.words_foss.model.drawing.wraptype import WrapType

        # This is how Microsoft Word creates a horizontal rule.
        shape = Shape(doc, ShapeType.Rectangle)
        shape.wrap_type = WrapType.Inline
        shape.filled = True
        shape.fill_color = HorizontalRule.DefaultColor.to_native_color()
        shape.stroked = False

        shape.horizontal_rule.on = True
        shape.horizontal_rule.standard = True

        shape.height = 1.5
        shape.set_width_safe(doc.first_section.page_setup.content_width)  # This is pretty simplistic, but okay.
        shape.horizontal_rule.percent = 100.0

        return shape

    @property
    def fill_color(self) -> Color:
        return self.filled_color

    @fill_color.setter
    def fill_color(self, value: Color) -> None:
        self.filled_color = value

    @property
    def filled(self) -> bool:
        return self.fill_core.on

    @filled.setter
    def filled(self, value: bool) -> None:
        self.fill_core.on = value

    def fix_zero_size(self, isFromDefault: bool) -> None:
        from aspose.words_foss.model.drawing.shapebase import ShapeBase

        if self.has_image:
            if isFromDefault:
                if mathutil.is_zero(self.width):
                    self.set_width_safe(ShapeBase.DefaultShapeSize)
                if mathutil.is_zero(self.height):
                    self.set_height_safe(ShapeBase.DefaultShapeSize)
            else:
                if self.has_image_bytes and mathutil.is_zero(self.width) and mathutil.is_zero(self.height):
                    self.set_width_safe(self.image_data.image_size.width_points)
                    self.set_height_safe(self.image_data.image_size.height_points)

    @property
    def has_image(self) -> bool:
        return self.can_have_image and self.image_data.has_image

    @staticmethod
    def is_visible_as_background(shape: Shape) -> bool:
        from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage

        return (shape is not None) and (
            shape.filled or shape.has_image or shape.markup_language == ShapeMarkupLanguage.Dml
        )

    def replace_vml_image_data_with_fill(self) -> None:
        from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
        from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage


        self.fill_core.set_image_bytes(self.image_data.image_bytes)
        self.fill_core.fill_type = FillTypeCore.Picture
        # WORDSNET-17052 Converted image data is not visible due to attribute "Filled" does not set.
        self.filled = True

        # Reset ImageBytes.
        self.image_data.image_bytes = None

    @property
    def stroke_base_fore_color(self) -> DrColor:
        return self.stroke_core.color_internal_unmodified

    @property
    def stroke_fore_color(self) -> DrColor:
        return self.stroke_core.color_internal

    @stroke_fore_color.setter
    def stroke_fore_color(self, value: DrColor) -> None:
        self.stroke_core.color_internal = value
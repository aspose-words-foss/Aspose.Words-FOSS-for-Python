from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.shapetype import ShapeType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    HeaderFooter = _lazy_import(globals(), 'HeaderFooter', 'aspose.words_foss.model.sections.headerfooter', 'HeaderFooter')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shapebase import ShapeBase


class ShapeBase_partial_part_1:

    @property
    def can_be_image_watermark(self) -> bool:
        return ("WordPictureWatermark" in self.name) and self.is_image

    @property
    def can_be_text_watermark(self) -> bool:
        return ("PowerPlusWaterMarkObject" in self.name) and self.is_word_art

    @property
    def can_have_fill_image(self) -> bool:
        return (
            (self.shape_type != ShapeType.Image)
            and (self.shape_type != ShapeType.CustomShape)
            and (self.shape_type != ShapeType.NonPrimitive)
            and not self.is_ole
        )

    def get_top_level_parent_shape(self) -> 'ShapeBase':
        shape = self
        while not shape.is_top_level:
            shape = shape.parent_node
        return shape

    @staticmethod
    def is_allowed_shape_types(shapeType: ShapeType) -> bool:
        # Let's block some shapes from user creation until we provide full API for them.
        if (
            shapeType == ShapeType.OleControl
            or shapeType == ShapeType.OleObject
            or shapeType == ShapeType.NonPrimitive
            or shapeType == ShapeType.CustomShape
        ):
            return False
        return True

    @property
    def is_custom_shape(self) -> bool:
        return self.shape_type == ShapeType.CustomShape

    def is_header_footer(self) -> bool:
        return self.get_story_ancestor(NodeType.HeaderFooter) is not None

    @property
    def is_image(self) -> bool:
        return self.shape_type == ShapeType.Image

    @property
    def is_ole(self) -> bool:
        return self.is_ole_object or self.is_ole_control

    @property
    def is_ole_control(self) -> bool:
        return self.shape_type == ShapeType.OleControl

    @property
    def is_ole_object(self) -> bool:
        return self.shape_type == ShapeType.OleObject

    @property
    def is_top_level(self) -> bool:
        parent = self.parent_node
        return parent is None or (
            (parent.node_type != NodeType.GroupShape)
            and (parent.node_type != NodeType.Shape)
        )

    @property
    def is_watermark(self) -> bool:
        if self.markup_language != ShapeMarkupLanguage.Vml:
            return False

        if self.can_be_text_watermark or self.can_be_image_watermark:
            header_footer = self.get_story_ancestor(NodeType.HeaderFooter)
            return isinstance(header_footer, HeaderFooter) and header_footer.is_header

        return False

    @property
    def is_word_art(self) -> bool:
        return self.graphic_data.is_word_art

    @property
    def name(self) -> str:
        name = self.graphic_data.name
        return name if stringutil.has_chars(name) else ""

    @name.setter
    def name(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.graphic_data.name = value

    @property
    def shape_type(self) -> ShapeType:
        return self.graphic_data.shape_type

    @property
    def title(self) -> str:
        title = self.graphic_data.title
        return title if stringutil.has_chars(title) else ""

    @title.setter
    def title(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.graphic_data.title = value
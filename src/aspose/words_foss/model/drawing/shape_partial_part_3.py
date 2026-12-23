from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.foundation.base import argumentutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.ole.core.oleobjecttype import OleObjectType
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    OleObjectType = _lazy_import(globals(), 'OleObjectType', 'aspose.words_foss.model.drawing.ole.core.oleobjecttype', 'OleObjectType')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.adjustmentcollection import AdjustmentCollection
    from aspose.words_foss.model.drawing.core.connectortype import ConnectorType
    from aspose.words_foss.model.drawing.core.formula import Formula
    from aspose.words_foss.model.drawing.core.horizontalrule import HorizontalRule
    from aspose.words_foss.model.drawing.horizontalruleformat import HorizontalRuleFormat
    from aspose.words_foss.model.drawing.imagedata import ImageData
    from aspose.words_foss.model.drawing.ole.oleformat import OleFormat
    from aspose.words_foss.model.drawing.core.pathinfo import PathInfo
    from aspose.words_foss.model.drawing.core.pathpoint import PathPoint
    from aspose.words_foss.model.drawing.signatureline import SignatureLine


class Shape_partial_part_3:
    @property
    def adjustments(self) -> AdjustmentCollection:
        return self.graphic_data.adjustments

    @property
    def connector_type(self) -> ConnectorType:
        from aspose.words_foss.model.drawing.shapebase import ShapeBase
        return ShapeBase.connector_type.fget(self)

    @connector_type.setter
    def connector_type(self, value: ConnectorType) -> None:
        from aspose.words_foss.model.drawing.shapebase import ShapeBase
        ShapeBase.connector_type.fset(self, value)

    @property
    def formulas(self) -> list[Formula]:
        return self.fetch_shape_attr_internal(shapeattr.GeometryFormulas)

    def get_adjust(self, index: int) -> int:
        adj_key = vmlutil.get_adjust_key(index)
        return int(self.fetch_shape_attr_internal(adj_key))

    @property
    def has_image_bytes(self) -> bool:
        return self.can_have_image and self.image_data.has_image_bytes

    @property
    def horizontal_rule(self) -> HorizontalRule:
        return self.graphic_data.horizontal_rule

    @property
    def horizontal_rule_format(self) -> 'HorizontalRuleFormat':
        if self.is_horizontal_rule:
            if self._Shape__horizontal_rule_format_cache is None:
                from aspose.words_foss.model.drawing.horizontalruleformat import HorizontalRuleFormat
                self._Shape__horizontal_rule_format_cache = HorizontalRuleFormat(self)
            return self._Shape__horizontal_rule_format_cache
        return None

    @property
    def image_data(self) -> ImageData:
        if not self.can_have_image:
            return None
        if self._Shape__image_data_cache is None:
            # That's not good to call FetchDocument because it throws inside the glossary.
            # Let's do the same "by hand".
            from aspose.words_foss.model.drawing.imagedata import ImageData
            self._Shape__image_data_cache = ImageData(self, self.document)
        return self._Shape__image_data_cache

    @property
    def image_recolor(self) -> DrColor:
        image_recolor_value = self.get_direct_shape_attr_internal(shapeattr.ImageRecolor)
        # 0xffffffff - is the default value for this attribute.
        if image_recolor_value is None or int(image_recolor_value) == -1:
            return DrColor.Empty

        # Color as int number has reversed order of color components.
        # Use temporary color to create correct one.
        color = DrColor(int(image_recolor_value) | -16777216)
        return DrColor(color.b, color.g, color.r)

    @property
    def is_fit_textbox_to_text(self) -> bool:
        return bool(self.fetch_shape_attr_internal(shapeattr.TextboxFitShapeToText))

    @is_fit_textbox_to_text.setter
    def is_fit_textbox_to_text(self, value: bool) -> None:
        self.set_shape_attr_internal(shapeattr.TextboxFitShapeToText, value)

    @property
    def is_ooxml_control(self) -> bool:
        from aspose.words_foss.model.drawing.ole.core.ooxmlobject import OoxmlObject
        return self.is_ole_control and isinstance(self.embedded_object, OoxmlObject)

    @property
    def limo_x(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.GeometryXLimo))

    @limo_x.setter
    def limo_x(self, value: int) -> None:
        self.set_shape_attr_internal(shapeattr.GeometryXLimo, value)

    @property
    def limo_y(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.GeometryYLimo))

    @limo_y.setter
    def limo_y(self, value: int) -> None:
        self.set_shape_attr_internal(shapeattr.GeometryYLimo, value)

    @property
    def ole_format(self) -> OleFormat:
        return self.graphic_data.ole_format

    @property
    def ole_object_type(self) -> OleObjectType:
        if self.is_ole_control:
            return OleObjectType.Control
        elif self.is_ole_object:
            return OleObjectType.Linked if self.ole_format.is_link else OleObjectType.Embedded
        else:
            return OleObjectType.None_

    @property
    def script_text(self) -> str:
        return self.fetch_shape_attr_internal(shapeattr.ScriptText)

    @script_text.setter
    def script_text(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_shape_attr_internal(shapeattr.ScriptText, value)

    @property
    def script_type(self) -> str:
        return self.fetch_shape_attr_internal(shapeattr.ScriptType)

    @script_type.setter
    def script_type(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_shape_attr_internal(shapeattr.ScriptType, value)

    @property
    def segment_info(self) -> list[PathInfo]:
        return self.fetch_shape_attr_internal(shapeattr.GeometrySegmentInfo)

    @property
    def shadow_offset_x(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowOffsetX))

    @property
    def shadow_offset_y(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowOffsetY))

    @property
    def shadow_opacity(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowOpacity))

    @property
    def shadow_scale_xto_x(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowScaleXtoX))

    @property
    def shadow_scale_xto_y(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowScaleXtoY))

    @property
    def shadow_scale_yto_x(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowScaleYtoX))

    @property
    def shadow_scale_yto_y(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowScaleYtoY))

    @property
    def shadow_second_offset_x(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowSecondOffsetX))

    @property
    def shadow_second_offset_y(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowSecondOffsetY))

    @property
    def signature_line(self) -> 'SignatureLine':
        if self.get_direct_shape_attr_internal(shapeattr.IsSignatureLine) is None:
            return None
        if self._Shape__signature_line_cache is None:
            from aspose.words_foss.model.drawing.signatureline import SignatureLine
            self._Shape__signature_line_cache = SignatureLine(self)
        return self._Shape__signature_line_cache

    @property
    def vertices(self) -> list[PathPoint]:
        return self.fetch_shape_attr_internal(shapeattr.GeometryVertices)
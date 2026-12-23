from __future__ import annotations

import math
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from dotnet.drawing import PointF
    from dotnet.drawing import RectangleF
    from dotnet.drawing import SizeF
    from aspose.words_foss.model.settings import mswordversioncore
    from aspose.words_foss.model.nodes import nodetype
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing import shapemarkuplanguage
    from aspose.words_foss.model.drawing import wraptype
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')
    SizeF = _lazy_import(globals(), 'SizeF', 'dotnet.drawing', 'SizeF')
    mswordversioncore = _lazy_import(globals(), 'mswordversioncore', 'aspose.words_foss.model.settings', 'mswordversioncore')
    nodetype = _lazy_import(globals(), 'nodetype', 'aspose.words_foss.model.nodes', 'nodetype')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    shapemarkuplanguage = _lazy_import(globals(), 'shapemarkuplanguage', 'aspose.words_foss.model.drawing', 'shapemarkuplanguage')
    wraptype = _lazy_import(globals(), 'wraptype', 'aspose.words_foss.model.drawing', 'wraptype')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.themes.theme import Theme


class ShapeBase_partial_part_7:
    def adjust_with_effects(self, source: RectangleF) -> RectangleF:
        left = source.left - self.fetch_emu_shape_attr_in_points(shapeattr.DmlEffectExtentLeft)
        right = source.right + self.fetch_emu_shape_attr_in_points(shapeattr.DmlEffectExtentRight)
        top = source.top - self.fetch_emu_shape_attr_in_points(shapeattr.DmlEffectExtentTop)
        bottom = source.bottom + self.fetch_emu_shape_attr_in_points(shapeattr.DmlEffectExtentBottom)
        return RectangleF.from_ltrb(left, top, right, bottom)

    @property
    def bounds_in_points(self) -> RectangleF:
        # Technically speaking, bounds of the shape are coordinates in the parent's coordinate space.
        return self.convert_local_to_topmost_anchor(self.bounds)

    @property
    def bounds_with_effects(self) -> RectangleF:
        return self.gets_bounds_with_effects()

    def convert_local_to_topmost_anchor(self, rect: RectangleF) -> RectangleF:
        from aspose.words_foss.model.drawing.shapebase import ShapeBase

        # WORDSNET-27303 If a child shape is rotated 90 degrees, parent Y scale is used to calculate X coordinated
        # and vice versa. Mimic Word's behavior when rotation is not a multiple of 90 degrees.
        # Just rotate the rect before scaling.
        # C# Math.Round(x, MidpointRounding.AwayFromZero), then (int), then % 2 == 1 (C# remainder keeps the sign).
        turns = self.rotation / 90
        magnitude = math.floor(abs(turns))
        if abs(turns) - magnitude >= 0.5:
            magnitude += 1
        quarter_turns = magnitude if turns >= 0 else -magnitude
        swap_xy = quarter_turns >= 0 and quarter_turns % 2 == 1
        if swap_xy:
            rect = self.rotate_90_degrees(rect)

        parent = self.parent_node
        top_left = PointF(rect.x, rect.y)
        bottom_right = PointF(rect.right, rect.bottom)

        parent_width_zero_size = False
        parent_height_zero_size = False
        while isinstance(parent, ShapeBase):
            parent_shape = parent

            top_left = parent_shape.local_to_parent(top_left)
            bottom_right = parent_shape.local_to_parent(bottom_right)

            parent_width_zero_size = (parent_shape.width == 0) or (
                (parent_shape.coord_size.width == 0) and (bottom_right.x - top_left.x > parent_shape.width))
            parent_height_zero_size = (parent_shape.height == 0) or (
                (parent_shape.coord_size.height == 0) and (bottom_right.y - top_left.y > parent_shape.height))

            parent = parent.parent_node

        width = bottom_right.x - top_left.x
        height = bottom_right.y - top_left.y

        # WORDSNET-28254, WORDSNET-28627 In case of a parent group with zero dimensions we shall convert
        # Width and Height from the local coordinate system, EMU in case of DML and Twip in case of VML.
        if parent_width_zero_size:
            if self.markup_language == shapemarkuplanguage.ShapeMarkupLanguage.Dml:
                width = float(convertutilcore.emu_to_point(bottom_right.x - top_left.x))
            else:
                width = float(convertutilcore.twip_to_point(bottom_right.x - top_left.x))

        if parent_height_zero_size:
            if self.markup_language == shapemarkuplanguage.ShapeMarkupLanguage.Dml:
                height = float(convertutilcore.emu_to_point(bottom_right.y - top_left.y))
            else:
                height = float(convertutilcore.twip_to_point(bottom_right.y - top_left.y))

        result = RectangleF(top_left.x, top_left.y, width, height)
        if swap_xy:
            # Unrotate the result rect back.
            result = self.rotate_90_degrees(result)

        return result

    @property
    def document_theme(self) -> Theme:
        return self.document.get_theme_internal()

    def fetch_emu_shape_attr_in_points(self, attr: int) -> float:
        return float(convertutilcore.emu_to_point(int(self.fetch_shape_attr_internal(attr))))

    def get_extent_effect_value(self, attr: int) -> float:
        value = float(convertutilcore.emu_to_point(int(self.fetch_shape_attr_internal(attr))))

        if self.is_inline:
            return value

        # If the shape is not inline, is placed in a table cell, wrapType is not TopBottom and compatibility version
        # is less the Word2013, the bottom value is ignored (see TestJira13608NestingInAlignedCell).
        if attr == shapeattr.DmlEffectExtentBottom:
            paragraph = self.parent_paragraph
            is_top_level_cell = (paragraph is not None) and (paragraph.parent_node is not None) and (
                paragraph.parent_node.node_type == nodetype.NodeType.Cell)
            is_wrap_top_bottom = (self.wrap_type == wraptype.WrapType.TopBottom)
            compat_options = self.document.doc_pr.CompatibilityOptions
            msw_version = compat_options.msw_version
            compat_version = (msw_version != mswordversioncore.MsWordVersionCore.Unspecified) and (
                msw_version < mswordversioncore.MsWordVersionCore.Word2013)
            value = 0.0 if (compat_version and not is_wrap_top_bottom and is_top_level_cell) else value

        # WORDSNET-9014 If shape is not inline, and value is less then 635 EMU (1 Twip) MS Word uses the zero value.
        # Checked for top and bottom values. Use the same logic for the left and right values.
        # This change in the right and left values does not affect the existing tests.
        return 0.0 if value < convertutilcore.PointsPerTwip else value

    def get_integer_number_of_twips(self, value: float) -> float:
        if (not self.is_top_level) or (self.dml_node is None):
            return value

        # Convert to EMU for greater accuracy.
        value_in_emus = float(convertutilcore.point_to_emu(value))
        result = float(math.floor(value_in_emus / convertutilcore.EmusPerTwip)) * convertutilcore.EmusPerTwip
        return float(convertutilcore.emu_to_point(result))

    def gets_bounds_with_effects(self) -> RectangleF:
        add_to_left = self.get_extent_effect_value(shapeattr.DmlEffectExtentLeft)
        add_to_right = self.get_extent_effect_value(shapeattr.DmlEffectExtentRight)
        add_to_top = self.get_extent_effect_value(shapeattr.DmlEffectExtentTop)
        add_to_bottom = self.get_extent_effect_value(shapeattr.DmlEffectExtentBottom)

        size_box = self.gets_size_box_for_bounds(self.rotation)

        return RectangleF(
            size_box.x - add_to_left,
            size_box.y - add_to_top,
            size_box.width + add_to_left + add_to_right,
            size_box.height + add_to_top + add_to_bottom)

    def gets_size_box_for_bounds(self, rotation: float) -> RectangleF:
        # WORDSNET-16661, WORDSNET-17515 MS Word uses height and width values
        # that are rounded to twips (see TestInlineDmlShapeWidth).
        height = self.get_integer_number_of_twips(float(self.height))
        width = self.get_integer_number_of_twips(float(self.width))

        size_box = RectangleF(0.0, 0.0, width, height)

        # FOSS

        return size_box

    @property
    def parent_paragraph(self) -> Paragraph:
        from aspose.words_foss.model.text.paragraph import Paragraph

        parent = self.parent_node
        return parent if isinstance(parent, Paragraph) else None

    @property
    def parent_paragraph_i_inline(self) -> Paragraph:
        return self.parent_paragraph

    @staticmethod
    def rotate_90_degrees(rect: RectangleF) -> RectangleF:
        center_x = rect.left + rect.width / 2.0
        center_y = rect.top + rect.height / 2.0
        left = float(center_x - rect.height / 2.0)
        top = float(center_y - rect.width / 2.0)
        return RectangleF(left, top, rect.height, rect.width)

    @property
    def size_in_points(self) -> SizeF:
        bounds = self.bounds_in_points
        return SizeF(bounds.width, bounds.height)

    @property
    def total_rotation(self) -> float:
        angle = self.rotation
        shape_node = self.parent_node
        while (shape_node is not None) and (shape_node.node_type == nodetype.NodeType.GroupShape):
            angle += shape_node.rotation
            shape_node = shape_node.parent_node
        return angle

    def update_fall_back_parent(self) -> None:
        fall_back = self.fall_back
        if (fall_back is not None) and (fall_back.document is not self.document):
            fall_back.set_parent(self.document.null_node)
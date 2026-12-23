from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.core.dml import dmlextensionuri
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.sections.pagesetup import PageSetup
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    dmlextensionuri = _lazy_import(globals(), 'dmlextensionuri', 'aspose.words_foss.model.drawing.core.dml', 'dmlextensionuri')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')


class ShapeBase_partial_part_11:
    def get_image_bytes_from_svg_blip(self) -> list[int]:
        if not self.has_svg_blip():
            return None
        picture = self.dml_node
        svg_extension = picture.blip_fill.blip.extensions[dmlextensionuri.SvgBlip]
        return svg_extension.svg_blip.get_image_bytes()

    def has_svg_blip(self) -> bool:
        from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture

        picture = self.dml_node
        if not isinstance(picture, DmlPicture):
            return False
        if picture.blip_fill is None or not picture.blip_fill.blip.has_extensions:
            return False
        svg_extension = picture.blip_fill.blip.extensions[dmlextensionuri.SvgBlip]
        if svg_extension is None or svg_extension.svg_blip is None:
            return False
        return True

    @property
    def parent_flip_orientation(self) -> FlipOrientation:
        from aspose.words_foss.model.drawing.groupshape import GroupShape

        parent_group = self.get_ancestor(NodeType.GroupShape)
        if not isinstance(parent_group, GroupShape):
            return FlipOrientation.None_
        return parent_group.flip_orientation

    @property
    def relative_horizontal_position(self) -> RelativeHorizontalPosition:
        return RelativeHorizontalPosition(
            self.fetch_shape_attr_internal(shapeattr.RelativeHorizontalPosition)
        )

    @relative_horizontal_position.setter
    def relative_horizontal_position(self, value: RelativeHorizontalPosition) -> None:
        self.set_shape_attr_internal(shapeattr.RelativeHorizontalPosition, value)

    @property
    def relative_vertical_position(self) -> RelativeVerticalPosition:
        return RelativeVerticalPosition(
            self.fetch_shape_attr_internal(shapeattr.RelativeVerticalPosition)
        )

    @relative_vertical_position.setter
    def relative_vertical_position(self, value: RelativeVerticalPosition) -> None:
        self.set_shape_attr_internal(shapeattr.RelativeVerticalPosition, value)

    def update_left_from_percent(self, ps: PageSetup) -> None:
        obj_left_percent = self.shape_pr[shapeattr.LeftPercent]
        if obj_left_percent is None or int(obj_left_percent) == self._ShapeBase__default_percent_value:
            return

        percent = int(obj_left_percent) / 1000.0
        position = self.relative_horizontal_position
        if position == RelativeHorizontalPosition.Margin:
            self.left = ps.content_width * percent
        elif position == RelativeHorizontalPosition.Page:
            self.left = ps.page_width * percent
        elif position in (RelativeHorizontalPosition.LeftMargin, RelativeHorizontalPosition.OutsideMargin):
            # In this simplistic algorithm outside margin is a left margin.
            self.left = ps.left_margin * percent
        elif position in (RelativeHorizontalPosition.RightMargin, RelativeHorizontalPosition.InsideMargin):
            # In this simplistic algorithm inside margin is a right margin.
            self.left = ps.right_margin * percent
        # All others are not valid for relative position.

        # WORDSNET-12639 Take effects size in account when calculate relative position of shape.
        if self.markup_language == ShapeMarkupLanguage.Dml:
            # Get left and right effect extent.
            effect_extent_left = convertutilcore.emu_to_point(
                int(self.fetch_shape_attr_internal(shapeattr.DmlEffectExtentLeft))
            )

            # Left position must be calculated from shapes edge, if there is effect at the left side
            # it is required to add its extent to left position calculated from relative.
            if not mathutil.is_zero(effect_extent_left):
                self.left += effect_extent_left

    def update_size_and_position_from_relative(self) -> None:
        # I think only top level shapes have relative positioning.
        if not self.is_top_level:
            return

        # In DrawingMl there are cases when size is not updated from relative. Do the same.
        if self.markup_language == ShapeMarkupLanguage.Dml and not self.dml_node.is_update_dimensions_from_relative:
            return

        section = self.get_ancestor(NodeType.Section)
        if section is None:
            return

        ps = section.page_setup
        self.update_left_from_percent(ps)
        self.update_top_from_percent(ps)
        self.update_width_from_percent(ps)
        self.update_height_from_percent(ps)

    def update_top_from_percent(self, ps: PageSetup) -> None:
        # WORDSNET-12671 Mimic MS Word behavior and ignore relative vertical position if shape is inside table.
        parent_table = self.get_ancestor(NodeType.Table)
        if parent_table is not None:
            return

        obj_top_percent = self.shape_pr[shapeattr.TopPercent]
        if obj_top_percent is None or int(obj_top_percent) == self._ShapeBase__default_percent_value:
            return

        percent = int(obj_top_percent) / 1000.0
        position = self.relative_vertical_position
        if position == RelativeVerticalPosition.Margin:
            self.top = ps.content_height * percent
        elif position == RelativeVerticalPosition.Page:
            self.top = ps.page_height * percent
        elif position in (
            RelativeVerticalPosition.TopMargin,
            RelativeVerticalPosition.OutsideMargin,
            RelativeVerticalPosition.InsideMargin,
        ):
            # We some reason MS Word calculates outside and inside margins as the top margin.
            self.top = ps.top_margin * percent
        elif position == RelativeVerticalPosition.BottomMargin:
            self.top = ps.bottom_margin * percent
        # All others are not valid for relative position.

        # WORDSNET-12639 Take effects size in account when calculate relative position of shape.
        if self.markup_language == ShapeMarkupLanguage.Dml:
            # Get left and right effect extent.
            effect_extent_top = convertutilcore.emu_to_point(
                int(self.fetch_shape_attr_internal(shapeattr.DmlEffectExtentTop))
            )

            # Top position must be calculated from shapes edge, if there is effect at the top side
            # it is required to add its extent to top position calculated from relative.
            if not mathutil.is_zero(effect_extent_top):
                self.top += effect_extent_top
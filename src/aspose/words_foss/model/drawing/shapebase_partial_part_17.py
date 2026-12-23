from __future__ import annotations
import math

from aspose.foundation.base import debug
from aspose.words_foss.model.drawing.core.dml.fills.dmlnofill import DmlNoFill
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlshade import DmlShade
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmltint import DmlTint
from dotnet.drawing import Color
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.dmlenum import has_vml_preset_geometry
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill import DmlGradientFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill import DmlPatternFill
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.model.drawing.core.pathpoint import PathPoint
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import officecolor
    from aspose.words_foss.model.drawing.core import shapeattr
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColor = _lazy_import(globals(), 'DmlColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolor', 'DmlColor')
    DmlGradientFill = _lazy_import(globals(), 'DmlGradientFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill', 'DmlGradientFill')
    DmlPatternFill = _lazy_import(globals(), 'DmlPatternFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill', 'DmlPatternFill')
    PathPoint = _lazy_import(globals(), 'PathPoint', 'aspose.words_foss.model.drawing.core.pathpoint', 'PathPoint')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    officecolor = _lazy_import(globals(), 'officecolor', 'aspose.words_foss.model.text', 'officecolor')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')


class ShapeBase_partial_part_17:
    @property
    def fillable_fore_color(self) -> Color:
        return self.fill_core.color_internal.to_color_fix_alpha().to_native_color()

    @fillable_fore_color.setter
    def fillable_fore_color(self, value: Color) -> None:
        self.fill_core.color_internal = DrColor.from_native_color(value)

    @property
    def fillable_transparency(self) -> float:
        return 1.0 - self.fill_core.opacity

    @fillable_transparency.setter
    def fillable_transparency(self, value: float) -> None:
        # Word VBA allows to set up opacity (transparency) for NoFill and
        # changes the type of fill to Solid implicitly.
        if isinstance(self.fill_core, DmlNoFill):
            self.set_fill(DmlPatternFill())

        self.fill_core.opacity = 1.0 - value

    @property
    def filled_color(self) -> Color:
        return self.fill_core.color_internal.to_native_color()

    @filled_color.setter
    def filled_color(self, value: Color) -> None:
        self.fill_core.color_internal = DrColor.from_native_color(value)
        # WORDSNET-5726 Alpha equal to 255 means color is fully opaque.
        # Hence, if it less then 255 we should convert it to the Opacity.
        if value.a < 255:
            self.fill_core.opacity = value.a / 255

    @property
    def gradient_style(self) -> GradientStyle:
        return self.fill_core.gradient_style

    @property
    def gradient_variant(self) -> GradientVariant:
        return self.fill_core.gradient_variant

    @property
    def old_opacity(self) -> float:
        return self.fill_core.opacity

    @old_opacity.setter
    def old_opacity(self, value: float) -> None:
        # WORDSNET-12980 If color was not initialized yet, then let's initialize it
        # with the new empty color, otherwise opacity will not be set.
        if self.filled_color.is_empty:
            self.filled_color = Color.empty

        self.fill_core.opacity = value

    def one_color_gradient(self, style: GradientStyle, variant: GradientVariant, degree: float) -> None:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            if self.shape_pr[shapeattr.FillColor] is None:
                self.fill_core.color_internal = DrColor.White

            color2 = DrColor(self.fill_core.color_internal.to_argb())
            if mathutil.are_equal(degree, 0.5):
                self.fill_core.color_2_internal = color2
            else:
                # The max value for TintAndShade is equal to 255. But we should additionally divide it onto two parts,
                # because when degree is less than 0.5, then this will be a Shade, otherwise this will be a Tint.
                max_tint_and_shade = 510  # (int)(255 / 0.5)
                if mathutil.is_less_or_equal(degree, 0.5):
                    shade = math.ceil(degree * max_tint_and_shade)
                    self.fill_core.color_2_internal = officecolor.shade(color2, shade)
                else:
                    # The Tint is not perfect for a moment and this should be investigated additionally.
                    tint = math.ceil((1 - degree) * max_tint_and_shade)
                    self.fill_core.color_2_internal = officecolor.tint(color2, tint)

            self.set_vml_gradient_fill(style, variant)
        else:
            cur_fill = self.fill_core
            if cur_fill.dml_color_internal is not None:
                color1 = cur_fill.dml_color_internal.clone()
            else:
                color1 = DmlColor.create_from_dr_color(DrColor.from_native_color(self.document_theme.colors.accent_1))

            color2 = color1.clone()
            # Check either we need Tint or Shade modifier.
            if not mathutil.are_equal(degree, 0.5):
                if mathutil.is_less_or_equal(degree, 0.5):
                    color2.color_modifiers.append(DmlShade(degree * 2))
                else:
                    color2.color_modifiers.append(DmlTint((1 - degree) * 2))

            gradient_fill = DmlGradientFill(color1, color2, style, variant, self.document_theme)
            self.set_fill(gradient_fill)

            # Reset fallback shape.
            self.run_pr.remove(fontattr.AlternateContent)

        self.fill_core.rotate_with_shape = True

    @property
    def rotate_with_object(self) -> bool:
        return self.fill_core.rotate_with_shape

    @rotate_with_object.setter
    def rotate_with_object(self, value: bool) -> None:
        self.fill_core.rotate_with_shape = value

    def set_shape_type(self, shapeType: ShapeType) -> None:
        # Some shape types can not be created with VML markup language.
        if self.markup_language == ShapeMarkupLanguage.Vml:
            pass

        self.set_shape_attr_internal(shapeattr.ShapeType, shapeType)

    def two_color_gradient(self, style: GradientStyle, variant: GradientVariant) -> None:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            if self.shape_pr[shapeattr.FillColor] is None:
                self.fill_core.color_internal = DrColor.Black
            if self.shape_pr[shapeattr.FillBackColor] is None:
                self.fill_core.color_2_internal = DrColor.White

            self.set_vml_gradient_fill(style, variant)
        else:
            cur_fill = self.fill_core
            if cur_fill.dml_color_internal is not None:
                color1 = cur_fill.dml_color_internal.clone()
            else:
                color1 = DmlColor.create_from_dr_color(DrColor.from_native_color(self.document_theme.colors.accent_1))

            if cur_fill.dml_color_2_internal is not None:
                color2 = cur_fill.dml_color_2_internal.clone()
            else:
                color2 = DmlColor.create_from_dr_color(DrColor.White)

            gradient_fill = DmlGradientFill(color1, color2, style, variant, self.document_theme)
            self.set_fill(gradient_fill)

            # Reset fallback shape.
            self.run_pr.remove(fontattr.AlternateContent)

        self.fill_core.rotate_with_shape = True

    def update_size_and_position(self) -> None:
        # Gets the bounding rectangle.
        bounding_rect = self.get_path_bounding_rect()
        # boundingRect.Size.IsEmpty: both sides are zero.
        if bounding_rect.width == 0 and bounding_rect.height == 0:
            return

        # Set new size and margins.
        width = convertutilcore.twip_to_point(bounding_rect.width)
        height = convertutilcore.twip_to_point(bounding_rect.height)

        self.set_width_safe(width)
        self.set_height_safe(height)

        self.left = convertutilcore.twip_to_point(bounding_rect.x)
        self.top = convertutilcore.twip_to_point(bounding_rect.y)

        # Position of path should be changed according to margins.
        path_points = self.shape_pr[shapeattr.GeometryVertices]
        for i in range(len(path_points)):
            path_points[i] = PathPoint(path_points[i].x.value - int(bounding_rect.x),
                                       path_points[i].y.value - int(bounding_rect.y))

        self.set_shape_attr_internal(shapeattr.GeometryVertices, path_points)
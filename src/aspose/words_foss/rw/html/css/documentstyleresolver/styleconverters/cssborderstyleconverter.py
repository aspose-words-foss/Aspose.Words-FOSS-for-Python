from __future__ import annotations

from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.core import shapeattr
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    CssBorder = _lazy_import(globals(), 'CssBorder', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder', 'CssBorder')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')


def to_dml_shape(declarations: CssDeclarationCollection, shape: Shape) -> None:

    # Border properties have no effect on DML shapes, so CSS borders are applied to the shape's stroke.
    # The top CSS border is used, as MS Word does for run borders.
    top_border = CssBorder.create_border(declarations, BorderType.Top, False)
    if not top_border.is_undefined:
        top_border.to_stroke(shape.stroke)

        # Need to correct effect extent in order to make all borders visible.
        if shape.stroke.on:
            shape_pr = shape.shape_pr

            current_extent_left = int(shape_pr.fetch_attr(shapeattr.DmlEffectExtentLeft))
            current_extent_right = int(shape_pr.fetch_attr(shapeattr.DmlEffectExtentRight))
            current_extent_top = int(shape_pr.fetch_attr(shapeattr.DmlEffectExtentTop))
            current_extent_bottom = int(shape_pr.fetch_attr(shapeattr.DmlEffectExtentBottom))

            stroke_extent = convertutilcore.point_to_emu(shape.stroke.weight)
            shape_pr.set_attr(shapeattr.DmlEffectExtentLeft, current_extent_left + stroke_extent)
            shape_pr.set_attr(shapeattr.DmlEffectExtentRight, current_extent_right + stroke_extent)
            shape_pr.set_attr(shapeattr.DmlEffectExtentTop, current_extent_top + stroke_extent)
            shape_pr.set_attr(shapeattr.DmlEffectExtentBottom, current_extent_bottom + stroke_extent)


def to_model_border(declarations: CssDeclarationCollection, borderType: BorderType, border: Border) -> None:

    css_border = CssBorder.create_border(declarations, borderType, False)
    if not css_border.is_undefined:
        css_border.to_model_border(border)


def to_paragraph_format(declarations: CssDeclarationCollection, paragraphFormat: ParagraphFormat) -> None:
    left_border = CssBorder.create_border(declarations, BorderType.Left, False)
    if not left_border.is_undefined:
        left_border.to_model_border(paragraphFormat.borders.left)

    right_border = CssBorder.create_border(declarations, BorderType.Right, False)
    if not right_border.is_undefined:
        right_border.to_model_border(paragraphFormat.borders.right)

    top_border = CssBorder.create_border(declarations, BorderType.Top, False)
    if not top_border.is_undefined:
        top_border.to_model_border(paragraphFormat.borders.top)

    bottom_border = CssBorder.create_border(declarations, BorderType.Bottom, False)
    if not bottom_border.is_undefined:
        bottom_border.to_model_border(paragraphFormat.borders.bottom)


def to_shape(declarations: CssDeclarationCollection, shape: Shape) -> None:
    if shape.markup_language == ShapeMarkupLanguage.Vml:
        to_vml_shape(declarations, shape)
    else:
        to_dml_shape(declarations, shape)


def to_vml_shape(declarations: CssDeclarationCollection, shape: Shape) -> None:

    to_vml_shape_border(declarations, shape, BorderType.Top, shapeattr.BorderTop)
    to_vml_shape_border(declarations, shape, BorderType.Right, shapeattr.BorderRight)
    to_vml_shape_border(declarations, shape, BorderType.Bottom, shapeattr.BorderBottom)
    to_vml_shape_border(declarations, shape, BorderType.Left, shapeattr.BorderLeft)


def to_vml_shape_border(declarations: CssDeclarationCollection, shape: Shape, borderType: BorderType, shapeBorderAttr: int) -> None:
    css_border = CssBorder.create_border(declarations, borderType, False)
    if not css_border.is_undefined:
        model_border = Border()
        css_border.to_model_border(model_border)

        shape.set_shape_attr_internal(shapeBorderAttr, model_border)
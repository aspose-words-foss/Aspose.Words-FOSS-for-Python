from __future__ import annotations
import math

from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientstop import DmlGradientStop
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlnulleffect import DmlNullEffect
    from aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment import DmlRectangleAlignment
    from aspose.words_foss.model.drawing.core.dml.text.dmltextanchoringtype import DmlTextAnchoringType
    from dotnet.drawing import PointF
    from aspose.words_foss.model.drawing.core.gradientcolor import GradientColor
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.drawing.shapetextorientation import ShapeTextOrientation
    from aspose.words_foss.model.drawing.textboxanchor import TextBoxAnchor
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlNullEffect = _lazy_import(globals(), 'DmlNullEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlnulleffect', 'DmlNullEffect')
    DmlRectangleAlignment = _lazy_import(globals(), 'DmlRectangleAlignment', 'aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment', 'DmlRectangleAlignment')
    DmlTextAnchoringType = _lazy_import(globals(), 'DmlTextAnchoringType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextanchoringtype', 'DmlTextAnchoringType')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')
    GradientColor = _lazy_import(globals(), 'GradientColor', 'aspose.words_foss.model.drawing.core.gradientcolor', 'GradientColor')
    LayoutFlow = _lazy_import(globals(), 'LayoutFlow', 'aspose.words_foss.model.drawing.layoutflow', 'LayoutFlow')
    ShapeTextOrientation = _lazy_import(globals(), 'ShapeTextOrientation', 'aspose.words_foss.model.drawing.shapetextorientation', 'ShapeTextOrientation')
    TextBoxAnchor = _lazy_import(globals(), 'TextBoxAnchor', 'aspose.words_foss.model.drawing.textboxanchor', 'TextBoxAnchor')

_INT32_MIN = -2147483648
_INT32_MAX = 2147483647


def _divide(numerator: float, denominator: float) -> float:
    # C# double division: a zero divisor gives an infinity or NaN and does not raise.
    try:
        return numerator / denominator
    except ZeroDivisionError:
        if numerator == 0 or math.isnan(numerator):
            return math.nan
        negative = (math.copysign(1.0, numerator) < 0) != (math.copysign(1.0, denominator) < 0)
        return -math.inf if negative else math.inf


def _round_to_int32(value: float) -> int:
    # (int)Math.Round(value): rounds halves to even, NaN gives 0, out of range saturates.
    if math.isnan(value):
        return 0
    if math.isinf(value):
        return _INT32_MAX if value > 0 else _INT32_MIN
    return min(max(round(value), _INT32_MIN), _INT32_MAX)


def convert_dml_null_effect(value: object) -> object:
    return None if isinstance(value, DmlNullEffect) else value


def dml_to_gradient_stops(list: list[DmlGradientStop], themeProvider: IThemeProvider) -> list[GradientColor]:
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil

    result = [None] * len(list)
    for i in range(len(list)):
        dml_gradient_stop = list[i]
        gradient_color = GradientColor()
        gradient_color.Color = dml_gradient_stop.color.create_dr_color(themeProvider, None)
        gradient_color.Start = mathutil.double_to_int(
            dmlpercentageutil.to_dml_percent(dml_gradient_stop.position) / 100000 * 0x10000
        )
        result[i] = gradient_color
    return result


def dml_to_text_vertical_type(textOrientation: ShapeTextOrientation, normalEastAsianFlow: bool) -> LayoutFlow:
    # According to specification attribute that specifies whether the text flow of the text contents of the shape
    # ignores the text flow value specified by the vert attribute of the bodyPr element.
    # MS Word seems to use LayoutFlow.HorizontalIdeographic to do the same.
    if normalEastAsianFlow:
        return LayoutFlow.HorizontalIdeographic

    if textOrientation == ShapeTextOrientation.Horizontal:
        return LayoutFlow.Horizontal
    if textOrientation in (ShapeTextOrientation.VerticalRotatedFarEast, ShapeTextOrientation.Downward):
        return LayoutFlow.Vertical
    if textOrientation in (
        ShapeTextOrientation.VerticalFarEast,
        ShapeTextOrientation.WordArtVertical,
        ShapeTextOrientation.WordArtVerticalRightToLeft,
    ):
        return LayoutFlow.TopToBottomIdeographic
    if textOrientation == ShapeTextOrientation.Upward:
        return LayoutFlow.BottomToTop
    return LayoutFlow.Horizontal


def dml_to_textbox_anchor(dmlTextAnchoringType: DmlTextAnchoringType) -> TextBoxAnchor:
    if dmlTextAnchoringType == DmlTextAnchoringType.Bottom:
        return TextBoxAnchor.Bottom
    if dmlTextAnchoringType == DmlTextAnchoringType.Top:
        return TextBoxAnchor.Top
    if dmlTextAnchoringType == DmlTextAnchoringType.Center:
        return TextBoxAnchor.Middle
    # Distributed, Justified and every other value
    return TextBoxAnchor.Top


def get_origin(alignment: DmlRectangleAlignment) -> PointF:
    if alignment == DmlRectangleAlignment.TopLeft:
        return PointF(-0.5, -0.5)
    if alignment == DmlRectangleAlignment.Top:
        return PointF(0.0, -0.5)
    if alignment == DmlRectangleAlignment.TopRight:
        return PointF(0.5, -0.5)
    if alignment == DmlRectangleAlignment.Left:
        return PointF(-0.5, 0.0)
    if alignment in (DmlRectangleAlignment.Center, DmlRectangleAlignment.None_):
        # None is for Dml Text Effects.
        return PointF(0.0, 0.0)
    if alignment == DmlRectangleAlignment.Right:
        return PointF(0.5, 0.0)
    if alignment == DmlRectangleAlignment.BottomLeft:
        return PointF(-0.5, 0.5)
    if alignment == DmlRectangleAlignment.Bottom:
        return PointF(0.0, 0.5)
    if alignment == DmlRectangleAlignment.BottomRight:
        return PointF(0.5, 0.5)
    return PointF.empty


def get_scaled_spread(width: float, height: float, spread: int) -> int:
    delta = 0
    if mathutil.are_equal(width, height):
        return delta

    if width > height:
        delta = _round_to_int32((1 - _divide(height, width)) * spread)
    else:
        delta = _round_to_int32((1 - _divide(width, height)) * -spread)

    return delta


def text_vertical_type_to_dml(layoutFlow: LayoutFlow) -> ShapeTextOrientation:
    if layoutFlow == LayoutFlow.Horizontal:
        return ShapeTextOrientation.Horizontal
    if layoutFlow in (LayoutFlow.Vertical, LayoutFlow.TopToBottom):
        return ShapeTextOrientation.Downward
    if layoutFlow == LayoutFlow.TopToBottomIdeographic:
        return ShapeTextOrientation.VerticalFarEast
    if layoutFlow == LayoutFlow.BottomToTop:
        return ShapeTextOrientation.Upward
    # HorizontalIdeographic and every other value
    return ShapeTextOrientation.Horizontal


def textbox_anchor_to_dml(textBoxAnchor: TextBoxAnchor) -> DmlTextAnchoringType:
    if textBoxAnchor == TextBoxAnchor.Bottom:
        return DmlTextAnchoringType.Bottom
    if textBoxAnchor == TextBoxAnchor.Top:
        return DmlTextAnchoringType.Top
    if textBoxAnchor == TextBoxAnchor.Middle:
        return DmlTextAnchoringType.Center
    # Every baseline and centered anchor, and every other value
    return DmlTextAnchoringType.Top
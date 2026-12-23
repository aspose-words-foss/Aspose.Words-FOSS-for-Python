from __future__ import annotations
from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder_partial_part_1 import CssBorder_partial_part_1
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.drawing.joinstyle import JoinStyle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.collections.auto.objtointdictionary import ObjToIntDictionary
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle
    from aspose.words_foss.model.drawing.stroke import Stroke
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ObjToIntDictionary = _lazy_import(globals(), 'ObjToIntDictionary', 'aspose.foundation.collections.auto.objtointdictionary', 'ObjToIntDictionary')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    DashStyle = _lazy_import(globals(), 'DashStyle', 'aspose.words_foss.model.drawing.dashstyle', 'DashStyle')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    ShapeLineStyle = _lazy_import(globals(), 'ShapeLineStyle', 'aspose.words_foss.model.drawing.shapelinestyle', 'ShapeLineStyle')


class CssBorder(CssBorder_partial_part_1):
    __css_value_to_line_style_map: ObjToIntDictionary[CssValue]
    __empty: 'CssBorder'

    @classmethod
    def _static_init(cls) -> None:
        cls.__empty = CssBorder(False)

        line_style_map = ObjToIntDictionary()
        cls.__css_value_to_line_style_map = line_style_map

        line_style_map.add(CssValue.none(), int(LineStyle.None_))
        line_style_map.add(CssValue.hidden(), int(LineStyle.None_))
        line_style_map.add(CssValue.dotted(), int(LineStyle.Dot))
        line_style_map.add(CssValue.dashed(), int(LineStyle.DashSmallGap))
        line_style_map.add(CssValue.double_id(), int(LineStyle.Double))
        line_style_map.add(CssValue.groove(), int(LineStyle.Emboss3D))
        line_style_map.add(CssValue.ridge(), int(LineStyle.Engrave3D))
        line_style_map.add(CssValue.solid(), int(LineStyle.Single))
        line_style_map.add(CssValue.inset(), int(LineStyle.Inset))
        line_style_map.add(CssValue.outset(), int(LineStyle.Outset))

        # The values below are custom AW border styles that are used to preserve
        # MS Word-specific border styles during HTML round-trip.
        line_style_map.add(CssValue.single(), int(LineStyle.Single))
        line_style_map.add(CssValue.thick(), int(LineStyle.Thick))
        line_style_map.add(CssValue.hairline(), int(LineStyle.Hairline))
        line_style_map.add(CssValue.dot(), int(LineStyle.Dot))
        line_style_map.add(CssValue.dash_large_gap(), int(LineStyle.DashLargeGap))
        line_style_map.add(CssValue.dot_dash(), int(LineStyle.DotDash))
        line_style_map.add(CssValue.dot_dot_dash(), int(LineStyle.DotDotDash))
        line_style_map.add(CssValue.triple(), int(LineStyle.Triple))
        line_style_map.add(CssValue.thin_thick_small_gap(), int(LineStyle.ThinThickSmallGap))
        line_style_map.add(CssValue.thick_thin_small_gap(), int(LineStyle.ThickThinSmallGap))
        line_style_map.add(CssValue.thin_thick_thin_small_gap(), int(LineStyle.ThinThickThinSmallGap))
        line_style_map.add(CssValue.thin_thick_medium_gap(), int(LineStyle.ThinThickMediumGap))
        line_style_map.add(CssValue.thick_thin_medium_gap(), int(LineStyle.ThickThinMediumGap))
        line_style_map.add(CssValue.thin_thick_thin_medium_gap(), int(LineStyle.ThinThickThinMediumGap))
        line_style_map.add(CssValue.thin_thick_large_gap(), int(LineStyle.ThinThickLargeGap))
        line_style_map.add(CssValue.thick_thin_large_gap(), int(LineStyle.ThickThinLargeGap))
        line_style_map.add(CssValue.thin_thick_thin_large_gap(), int(LineStyle.ThinThickThinLargeGap))
        line_style_map.add(CssValue.wave(), int(LineStyle.Wave))
        line_style_map.add(CssValue.double_wave(), int(LineStyle.DoubleWave))
        line_style_map.add(CssValue.dash_small_gap(), int(LineStyle.DashSmallGap))
        line_style_map.add(CssValue.dash_dot_stroker(), int(LineStyle.DashDotStroker))
        line_style_map.add(CssValue.emboss_3_d(), int(LineStyle.Emboss3D))
        line_style_map.add(CssValue.engrave_3_d(), int(LineStyle.Engrave3D))

    def __init__(self, isAwBorder: bool) -> None:
        self.__line_style: LineStyle = LineStyle.None_
        self.__css_line_style: str = ""
        self.__line_width: float = 0.0
        self.__css_line_width: float = 0.0
        self.__css_border_width: float = 0.0
        self.__color_internal: DrColor = DrColor.Empty
        self.__is_hidden: bool = False
        self.__is_undefined: bool = True
        self.is_nil = False
        self.is_aw_border = isAwBorder

    @property
    def color_internal(self) -> DrColor:
        return self.__color_internal

    def convert_border_width_to_line_width_after_import(self) -> None:
        coeff = Border.get_actual_width(self.__line_style, 1.0)
        if coeff > 1.0:
            self.__line_width /= coeff

    @property
    def css_border_width(self) -> float:
        return self.__css_border_width

    @property
    def css_line_style(self) -> str:
        return self.__css_line_style

    @property
    def css_line_width(self) -> float:
        return self.__css_line_width

    @staticmethod
    def get_border_width_value(cssValue: CssValue) -> float:
        from aspose.words_foss.rw.html.css import cssutil


        if cssValue.equals(CssValue.thin()):
            border_width = 1.5  # Looks like IE uses this width.
        elif cssValue.equals(CssValue.medium()):
            border_width = 3.0  # Looks like IE uses this width.
        elif cssValue.equals(CssValue.thick()):
            border_width = 4.5  # Looks like IE uses this width.
        else:
            length = cssutil.length_to_point(cssValue)
            border_width = length if not mathutil.is_min_value(length) else 0.0
        return border_width

    @staticmethod
    def get_style_priority(lineStyleName: str) -> int:
        # If several have the same 'border-width' then styles are preferred in this order: 'double', 'solid', 'dashed', 'dotted',
        # 'ridge', 'outset', 'groove', and the lowest: 'inset'.
        style = lineStyleName.lower()
        if style == "double":
            return 10
        if style == "solid":
            return 9
        if style == "dashed":
            return 8
        if style == "dotted":
            return 7
        if style == "ridge":
            return 6
        if style == "outset":
            return 5
        if style == "groove":
            return 4
        if style == "inset":
            return 3
        return 0

    @property
    def is_aw_border(self) -> bool:
        return self.__is_aw_border

    @is_aw_border.setter
    def is_aw_border(self, value: bool) -> None:
        self.__is_aw_border = value

    @property
    def is_hidden(self) -> bool:
        return self.__is_hidden

    @property
    def is_nil(self) -> bool:
        return self.__is_nil

    @is_nil.setter
    def is_nil(self, value: bool) -> None:
        self.__is_nil = value

    @property
    def is_none(self) -> bool:
        return self.__line_style == LineStyle.None_

    @property
    def is_visible(self) -> bool:
        return not (self.__is_undefined or self.__is_hidden or self.is_none)

    @property
    def line_style(self) -> LineStyle:
        return self.__line_style

    def set_border_line_style(self, cssValue: CssValue, invertInsetOutsetLineStyle: bool) -> None:
        line_style_value = CssBorder.__css_value_to_line_style_map[cssValue]
        if ObjToIntDictionary.is_null_substitute(line_style_value):
            line_style_value = int(LineStyle.None_)
        self.__line_style = LineStyle(line_style_value)

        # WORDSNET-24112 MS Word supports "inset" and "outset" border styles but renders them inverted
        # on table cell elements. That is, "inset" is rendered by MS Word as "outset" on table cells, and vice versa.
        # In HTML, however, each of these line styles is always rendered in the same way on all elements. In order to
        # compensate for this difference, MS Word explicitly inverts "inset" and "outset" styles on cell borders
        # when saving to HTML (for example, it writes "outset" instead of "inset") and inverts them back upon loading.
        # We do the same.
        if invertInsetOutsetLineStyle:
            if self.__line_style == LineStyle.Inset:
                self.__line_style = LineStyle.Outset
            elif self.__line_style == LineStyle.Outset:
                self.__line_style = LineStyle.Inset

        self.__css_line_style = (
            cssValue.value.lower() if self.__line_style != LineStyle.None_ else "none"
        )

    def set_border_line_width(self, cssValue: CssValue) -> None:
        border_width = CssBorder.get_border_width_value(cssValue)

        # We store the original border width in mCssLineWidth because mLineWidth can be corrected
        # in CorrectBorderWidthAfterImport() function.
        self.__css_line_width = border_width
        self.__line_width = border_width

    def set_css_border_width(self, cssValue: CssValue) -> None:
        self.__css_border_width = CssBorder.get_border_width_value(cssValue)

    def set_properties(
        self,
        lineStyleValue: CssPropertyValue,
        lineWidthValue: CssPropertyValue,
        color: DrColor,
        borderWidthValue: CssPropertyValue,
        convertBorderWidthToLineWidth: bool,
        preserveZeroWidthBorderStyle: bool,
        invertInsetOutsetLineStyle: bool,
    ) -> None:

        if lineStyleValue.count != 1 or lineWidthValue.count != 1 or color is None:
            return

        if lineStyleValue.first_value.equals(CssValue.hidden()):
            self.__is_hidden = True
            self.__is_undefined = False
        elif lineStyleValue.first_value.equals(CssValue.none()):
            self.__line_style = LineStyle.None_
            self.__is_undefined = False
        elif lineStyleValue.first_value.equals(CssValue.nil()):
            self.__line_style = LineStyle.None_
            self.is_nil = True
            self.__is_undefined = False
        else:
            self.set_border_line_style(lineStyleValue.first_value, invertInsetOutsetLineStyle)
            self.set_border_line_width(lineWidthValue.first_value)
            self.set_css_border_width(borderWidthValue.first_value)
            if self.__line_style != LineStyle.None_ and (
                not mathutil.is_zero(self.__line_width) or preserveZeroWidthBorderStyle
            ):
                # WORDSNET-15436 ExportImport: Roundtrip border width
                if convertBorderWidthToLineWidth:
                    self.convert_border_width_to_line_width_after_import()

                self.__is_undefined = False
                self.__color_internal = color
            else:
                self.__line_style = LineStyle.None_
                self.__line_width = 0.0

    def to_model_border(self, modelBorder: Border) -> None:
        modelBorder.line_style_internal = self.__line_style
        modelBorder.set_line_width_safe(self.__line_width)
        modelBorder.color_internal = self.__color_internal
        modelBorder.is_nil = self.is_nil

    def to_stroke(self, stroke: Stroke) -> None:
        if self.__is_hidden:
            stroke.on = False
            return

        style = self.__css_line_style
        if style in ("solid", "groove", "ridge", "inset", "outset"):
            # There are no stroke counterparts for "3D" border styles like "groove" or "inset", so we import such
            # borders as solid-color strokes.
            stroke.line_style = ShapeLineStyle.Single
            stroke.dash_style = DashStyle.Solid
        elif style == "double":
            stroke.line_style = ShapeLineStyle.Double
            stroke.dash_style = DashStyle.Solid
        elif style == "dotted":
            stroke.line_style = ShapeLineStyle.Single
            stroke.dash_style = DashStyle.ShortDot
        elif style == "dashed":
            stroke.line_style = ShapeLineStyle.Single
            stroke.dash_style = DashStyle.ShortDash
        else:
            # Unknown line styles are not supported.
            stroke.on = False
            return

        stroke.on = True
        stroke.weight = self.__css_line_width
        stroke.color_internal = self.__color_internal
        stroke.join_style = JoinStyle.Miter

    def wins(self, other: 'CssBorder') -> int:
        # Rule 1: Borders with the 'border-style' of 'hidden' take precedence over all other conflicting borders.
        # Any border with this value suppresses all borders at this location.
        if self.__is_hidden and not other.is_hidden:
            return 1
        if self.__is_hidden and other.is_hidden:
            return 0
        if not self.__is_hidden and other.is_hidden:
            return -1

        # Rule 2: Borders with a style of 'none' have the lowest priority. Only if the border properties of all the elements meeting at this
        # edge are 'none' will the border be omitted (but note that 'none' is the default value for the border style.)
        if not self.is_none and other.is_none:
            return 1
        if self.is_none and other.is_none:
            return 0
        if self.is_none and not other.is_none:
            return -1

        # Rule 3: If none of the styles are 'hidden' and at least one of them is not 'none', then narrow borders are discarded in favor of wider ones.
        # If several have the same 'border-width' then styles are preferred in this order: 'double', 'solid', 'dashed', 'dotted', 'ridge', 'outset', 'groove',
        # and the lowest: 'inset'.
        if self.__css_line_width > other.css_line_width:
            return 1
        if self.__css_line_width < other.css_line_width:
            return -1
        if self.__line_style != other.line_style:
            style_priority = CssBorder.get_style_priority(self.__css_line_style)
            other_style_priority = CssBorder.get_style_priority(other.css_line_style)
            if style_priority != other_style_priority:
                return -1 if style_priority < other_style_priority else 1

        # Rule 4 cannot be implemented in this class therefore we return zero.
        return 0


CssBorder._static_init()
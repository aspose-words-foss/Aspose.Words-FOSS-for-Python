from __future__ import annotations

from typing import overload

from aspose.words_foss.model.drawing.core.dml.themes import themecolorconverter
from aspose.foundation.base import debug
from aspose.words_foss.model.borders.border_partial_part_1 import Border_partial_part_1
from dotnet.drawing import Color
from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.formatting.intern.internablecomplexattr import InternableComplexAttr
from aspose.words_foss.model.themes.themecolor import ThemeColor
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.drawing.drcolor import DrColor
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.globalization import NumberFormatting
    from aspose.words_foss.model.formatting.iborderattrsource import IBorderAttrSource
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.borders.pageborderart import PageBorderArt
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    PageBorderArt = _lazy_import(globals(), 'PageBorderArt', 'aspose.words_foss.model.borders.pageborderart', 'PageBorderArt')


class Border(Border_partial_part_1, InternableComplexAttr, IComplexAttr):
    MaxLineWidth: int = 31
    MaxDistanceFromText: int = 31
    Empty: Border
    __dash_pattern_map: IntToObjDictionary[list[float]]
    __part_width_map: IntToObjDictionary[list[float]]

    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, lineStyle: LineStyle, rawLineWidth: int, color: DrColor, /) -> None: ...

    @overload
    def __init__(self, parent: IBorderAttrSource, key: int, /) -> None: ...

    def __init__(self, lineStyle: LineStyle | IBorderAttrSource = ..., rawLineWidth: int = ..., color: DrColor = ..., /) -> None:
        super().__init__()
        self.__parent: IBorderAttrSource = None
        self.__key: int = 0
        self.__line_style: LineStyle = LineStyle.None_
        self.__raw_line_width: int = 0
        self.__color: DrColor = DrColor.Empty
        self.__raw_distance_from_text: int = 0
        self.__shadow: bool = False
        self.__frame: bool = False
        self.__theme_color: str = None
        self.__theme_shade: str = None
        self.__theme_tint: str = None
        self.__is_nil: bool = False
        if color is ...:
            if lineStyle is ...:
                self.clear_formatting()
            else:
                self.__parent = lineStyle
                self.__key = rawLineWidth
        else:
            self.__line_style = lineStyle
            self.__raw_line_width = rawLineWidth
            self.__color = color

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @classmethod
    def _static_init(cls) -> None:
        cls.Empty = cls()

        cls.__dash_pattern_map = IntToObjDictionary()
        cls.__dash_pattern_map.add(int(LineStyle.Dot), [1.0, 1.0])
        cls.__dash_pattern_map.add(int(LineStyle.DashSmallGap), [4.0, 1.0])
        cls.__dash_pattern_map.add(int(LineStyle.DashLargeGap), [4.0, 4.0])
        cls.__dash_pattern_map.add(int(LineStyle.DotDash), [7.0, 3.0, 3.0, 3.0])
        cls.__dash_pattern_map.add(int(LineStyle.DotDotDash), [6.0, 2.0, 2.0, 2.0, 2.0, 2.0])

        cls.__part_width_map = IntToObjDictionary()
        cls.__part_width_map.add(int(LineStyle.Double), [1.0, 1.0, 1.0])
        cls.__part_width_map.add(int(LineStyle.Triple), [1.0, 1.0, 1.0, 1.0, 1.0])
        cls.__part_width_map.add(int(LineStyle.ThinThickSmallGap), [1.0, -0.75, -0.75])
        cls.__part_width_map.add(int(LineStyle.ThickThinSmallGap), [-0.75, -0.75, 1.0])
        cls.__part_width_map.add(int(LineStyle.ThinThickMediumGap), [1.0, 0.5, 0.5])
        cls.__part_width_map.add(int(LineStyle.ThickThinMediumGap), [0.5, 0.5, 1.0])
        cls.__part_width_map.add(int(LineStyle.ThinThickLargeGap), [-1.5, 1.0, -0.75])
        cls.__part_width_map.add(int(LineStyle.ThickThinLargeGap), [-0.75, 1.0, -1.5])
        cls.__part_width_map.add(int(LineStyle.ThinThickThinSmallGap), [-0.75, -0.75, 1.0, -0.75, -0.75])
        cls.__part_width_map.add(int(LineStyle.ThinThickThinMediumGap), [0.5, 0.5, 1.0, 0.5, 0.5])
        cls.__part_width_map.add(int(LineStyle.ThinThickThinLargeGap), [-0.75, 1.0, -1.5, 1.0, -0.75])
        # This is the trick used to draw 3D borders. Basically, these are the only borders that stand out for
        # the way of rendering. I have made them multipart and their parts have different colors (pens). Although
        # this is a rough approach, it works. Maybe I need to make it a bit sharper.
        cls.__part_width_map.add(int(LineStyle.Emboss3D), [0.25, 0.0, 1.0, 0.0, 0.25])
        cls.__part_width_map.add(int(LineStyle.Engrave3D), [0.25, 0.0, 1.0, 0.0, 0.25])

    def before_change(self) -> None:
        self.notify_changing()
        if self.is_inherited:
            # Copy all attrs from the inherited border.
            self.copy_from(self.inherited)
            self.__parent = None

    def clear_formatting(self) -> None:
        self.before_change()

        self.__parent = None
        self.__line_style = LineStyle.None_
        self.__raw_line_width = 0
        self.__color = DrColor.Empty
        self.__raw_distance_from_text = 0
        self.__shadow = False
        self.__frame = False
        self.__theme_color = None
        self.__theme_shade = None
        self.__theme_tint = None

    @property
    def color(self) -> Color:
        return self.color_internal.to_native_color()

    @color.setter
    def color(self, value: Color) -> None:
        self.color_internal = DrColor.from_native_color(value)

        # WORDSNET-15143 Reset theme color when RGB color is set.
        self.__theme_color = None
        self.__theme_shade = None
        self.__theme_tint = None

    @property
    def color_internal(self) -> DrColor:
        return self.inherited.color_internal if self.is_inherited else self.__color

    @color_internal.setter
    def color_internal(self, value: DrColor) -> None:
        self.before_change()
        self.__color = value

    def copy_from(self, src: Border) -> None:
        if src is None:
            raise ArgumentNullException("src")

        self.__key = src.__key
        self.__line_style = src.line_style
        self.__raw_line_width = src.raw_line_width
        self.__color = src.color_internal
        self.__raw_distance_from_text = src.raw_distance_from_text
        self.__shadow = src.shadow
        self.__frame = src.frame
        self.__theme_color = src.theme_color_internal
        self.__theme_shade = src.theme_shade
        self.__theme_tint = src.theme_tint
        self.__is_nil = src.__is_nil
        self.__parent = src.__parent

    @property
    def frame(self) -> bool:
        return self.inherited.frame if self.is_inherited else self.__frame

    @frame.setter
    def frame(self, value: bool) -> None:
        self.before_change()
        self.__frame = value

    @property
    def inherited(self) -> Border:
        return self.__parent.fetch_inherited_border_attr(self.__key)

    @property
    def is_inherited(self) -> bool:
        return self.__parent is not None

    @property
    def is_page_border_art(self) -> bool:
        return int(self.line_style) >= int(PageBorderArt.Apples)

    @property
    def line_style(self) -> LineStyle:
        return self.inherited.line_style if self.is_inherited else self.__line_style

    @line_style.setter
    def line_style(self, value: LineStyle) -> None:
        self.line_style_internal = value

        # andrnosk: WORDSNET-7706 Mimic MS Word behavior, assign minimal (1/4pt) width in case when border style is specified
        # and line widths equals zero.
        if value != LineStyle.None_ and mathutil.is_zero(self.line_width):
            self.line_width = 0.25

        # This setter is used by customer and always creates Nil border for LineStyle.None.
        self.__is_nil = (self.__line_style == LineStyle.None_)

    @property
    def line_style_internal(self) -> LineStyle:
        raise AttributeError("line_style_internal has no getter")

    @line_style_internal.setter
    def line_style_internal(self, value: LineStyle) -> None:
        self.before_change()
        self.__line_style = value
        # WORDSNET-1133 Setting Border.LineStyle to LineStyle.None without explicitly setting
        # Border.LineWidth to 0 creates documents that crash MS Word 2000 and MS Word 2002.
        if value == LineStyle.None_:
            self.line_width = 0.0

        self.__is_nil = False

    @property
    def line_width(self) -> float:
        if self.is_inherited:
            return self.inherited.line_width

        # When border is page border art, raw line width is in points already.
        # I don't like such logic, but have no better ideas at this stage.
        if self.is_page_border_art:
            return float(self.__raw_line_width)
        return convertutilcore.eights_point_to_point(self.__raw_line_width)

    @line_width.setter
    def line_width(self, value: float) -> None:
        self.set_line_width_core(value, True)

        self.validate_none_border()

    @property
    def raw_distance_from_text(self) -> int:
        return self.__raw_distance_from_text

    @raw_distance_from_text.setter
    def raw_distance_from_text(self, value: int) -> None:
        self.__raw_distance_from_text = value

    @property
    def raw_line_width(self) -> int:
        return self.__raw_line_width

    @raw_line_width.setter
    def raw_line_width(self, value: int) -> None:
        self.__raw_line_width = value

    def set_line_width_core(self, lineWidth: float, isThrow: bool) -> None:
        lineWidthSafe = mathutil.fit_to_range(lineWidth, 0.0, float(Border.MaxLineWidth))

        if (lineWidthSafe != lineWidth) and isThrow:
            raise ArgumentOutOfRangeException(
                "lineWidth",
                f"Must be non-negative and less than or equal to {NumberFormatting.int32(Border.MaxLineWidth, None, None)}.")

        self.before_change()

        # When border is page border art, raw line width is in points already.
        # TODO The problem here is that LineWidth property depends on LineStyle.
        # If we need to set both then we have to follow the order: first set Style then Set width.
        # But then if width > 0 and Style is None then Style gets changes to Single. Nasty!
        if self.is_page_border_art:
            self.raw_line_width = mathutil.double_to_int(lineWidthSafe)
        else:
            self.raw_line_width = convertutilcore.point_to_eights_point(lineWidthSafe)

    def set_line_width_safe(self, lineWidth: float) -> None:
        self.set_line_width_core(lineWidth, False)

    def set_parent(self, parent: IBorderAttrSource) -> None:
        self.__parent = parent

    @property
    def shadow(self) -> bool:
        return self.inherited.shadow if self.is_inherited else self.__shadow

    @shadow.setter
    def shadow(self, value: bool) -> None:
        self.before_change()
        self.__shadow = value

    @property
    def theme_color(self) -> ThemeColor:
        return themecolorconverter.from_string(self.__theme_color)

    @theme_color.setter
    def theme_color(self, value: ThemeColor) -> None:
        self.__theme_color = themecolorconverter.to_string(value)
        # WORDSNET-24325 Reset RGB color when theme color is set.
        self.__color = DrColor.Empty

    @property
    def theme_color_internal(self) -> str:
        return self.__theme_color

    @theme_color_internal.setter
    def theme_color_internal(self, value: str) -> None:
        self.__theme_color = value

    @property
    def theme_shade(self) -> str:
        return self.__theme_shade

    @theme_shade.setter
    def theme_shade(self, value: str) -> None:
        self.__theme_shade = value

    @property
    def theme_tint(self) -> str:
        return self.__theme_tint

    @theme_tint.setter
    def theme_tint(self, value: str) -> None:
        self.__theme_tint = value

    def validate_none_border(self) -> None:
        # WORDSNET-1133 Creating a border with non zero width but line style none crashes MS Word 2000.
        if (self.line_width > 0) and (self.line_style == LineStyle.None_):
            self.line_style_internal = LineStyle.Single


Border._static_init()


from inspect import getattr_static as _static

Border.__init__ = _api.keywords(_static(Border, '__init__'), False, [[], ['lineStyle', 'rawLineWidth', 'color'], ['parent', 'key']])

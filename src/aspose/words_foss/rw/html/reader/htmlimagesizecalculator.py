from __future__ import annotations
import math
import sys
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.cssutil import length_to_point
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.model.drawing.sized import SizeD
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    length_to_point = _lazy_import(globals(), 'length_to_point', 'aspose.words_foss.rw.html.css.cssutil', 'length_to_point')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    SizeD = _lazy_import(globals(), 'SizeD', 'aspose.words_foss.model.drawing.sized', 'SizeD')


def _c_div(a: float, b: float) -> float:
    # IEEE double division, as C# performs it: no exception on a zero divisor.
    if b == 0.0:
        if a == 0.0 or a != a:
            return math.nan
        return math.copysign(math.inf, a) * math.copysign(1.0, b)
    return a / b


def _math_max(a: float, b: float) -> float:
    # System.Math.Max for doubles.
    if a > b:
        return a
    if a < b:
        return b
    if a == b:
        return b if math.copysign(1.0, a) < 0 else a
    return math.nan


def _math_min(a: float, b: float) -> float:
    # System.Math.Min for doubles.
    if a < b:
        return a
    if a > b:
        return b
    if a == b:
        return a if math.copysign(1.0, a) < 0 else b
    return math.nan


class HtmlImageSizeCalculator:
    __width_property: str = "width"
    __min_width_property: str = "min-width"
    __max_width_property: str = "max-width"
    __height_property: str = "height"
    __min_height_property: str = "min-height"
    __max_height_property: str = "max-height"

    @overload
    def __init__(self, imageSize: SizeD, containerSize: SizeD, declarations: CssDeclarationCollection, preserveAspectRatio: bool, /) -> None: ...
    @overload
    def __init__(self, imageSize: SizeD, containerSize: SizeD, declarations: CssDeclarationCollection, /) -> None: ...
    def __init__(self, imageSize: SizeD, containerSize: SizeD, declarations: CssDeclarationCollection, preserveAspectRatio: bool = ..., /) -> None:
        if preserveAspectRatio is ...:
            preserveAspectRatio = True

        self.__image_size = SizeD(-1.0, -1.0) if imageSize is None else imageSize
        self.__container_size = containerSize
        self.__declarations = declarations
        self.__preserve_aspect_ratio = preserveAspectRatio

        self.__width = self.read_width(declarations[self.__width_property], -sys.float_info.max)
        self.__min_width = self.read_width(declarations[self.__min_width_property], -sys.float_info.max)
        self.__max_width = self.read_width(declarations[self.__max_width_property], sys.float_info.max)

        self.__height = self.read_height(declarations[self.__height_property], -sys.float_info.max)
        self.__min_height = self.read_height(declarations[self.__min_height_property], -sys.float_info.max)
        self.__max_height = self.read_height(declarations[self.__max_height_property], sys.float_info.max)

    def calculate(self, parentDisplayType: CssDisplayType) -> SizeD:
        width = self.__image_size.width
        height = self.__image_size.height

        ratio = _c_div(width, height)

        if ratio <= 0:
            return None

        if self.has_property(self.__width_property) and self.has_property(self.__height_property):
            width = self.__width
            height = self.__height
            ratio = _c_div(width, height)
        elif self.has_property(self.__width_property):
            width = self.__width
            height = _c_div(self.__width, ratio) if self.__preserve_aspect_ratio else self.__image_size.height
        elif self.has_property(self.__height_property):
            height = self.__height
            width = self.__height * ratio if self.__preserve_aspect_ratio else self.__image_size.width

        if ratio <= 0:
            return None

        if self.is_zero_width_container():
            return SizeD(width, height)

        if self.is_affected_only(width, height, self.__max_width_property):
            return SizeD(self.__max_width, _math_max(_c_div(self.__max_width, ratio), self.__min_height))

        # WORDSNET-26855 If a container containing an image has the `display: table` property,
        # then it's not the image that will adopt the size of the container,
        # but the container will adopt the size of the image.
        # The `min-width` property does not work in this case.
        if parentDisplayType != CssDisplayType.Table and self.is_affected_only(width, height, self.__min_width_property):
            return SizeD(self.__min_width, _math_min(_c_div(self.__min_width, ratio), self.__max_height))

        if self.is_affected_only(width, height, self.__max_height_property):
            return SizeD(_math_max(self.__max_height * ratio, self.__min_width), self.__max_height)

        if self.is_affected_only(width, height, self.__min_height_property):
            return SizeD(_math_min(self.__min_height * ratio, self.__max_width), self.__min_height)

        if (self.is_affected_only(width, height, self.__max_width_property, self.__max_height_property)
                and _c_div(self.__max_width, width) <= _c_div(self.__max_height, height)):
            return SizeD(self.__max_width, _math_max(self.__min_height, _c_div(self.__max_width, ratio)))

        if (self.is_affected_only(width, height, self.__max_width_property, self.__max_height_property)
                and _c_div(self.__max_width, width) > _c_div(self.__max_height, height)):
            return SizeD(_math_max(self.__min_width, self.__max_height * ratio), self.__max_height)

        if (self.is_affected_only(width, height, self.__min_width_property, self.__min_height_property)
                and _c_div(self.__min_width, width) <= _c_div(self.__min_height, height)):
            return SizeD(_math_min(self.__max_width, self.__min_height * ratio), self.__min_height)

        if (self.is_affected_only(width, height, self.__min_width_property, self.__min_height_property)
                and _c_div(self.__min_width, width) > _c_div(self.__min_height, height)):
            return SizeD(self.__min_width, _math_min(self.__max_height, _c_div(self.__min_width, ratio)))

        if self.is_affected_only(width, height, self.__min_width_property, self.__max_height_property):
            return SizeD(self.__min_width, self.__max_height)

        if self.is_affected_only(width, height, self.__max_width_property, self.__min_height_property):
            return SizeD(self.__max_width, self.__min_height)

        if self.has_size_properties():
            return SizeD(width, height)

        return None

    @property
    def css_height(self) -> float:
        height = self.gets_css_height()
        return -1.0 if mathutil.is_min_value(height) else height

    @property
    def css_width(self) -> float:
        width = self.gets_css_width()
        return -1.0 if mathutil.is_min_value(width) else width

    def gets_css_height(self) -> float:
        height = self.__height if self.__height > 0 else self.__image_size.height

        if self.__min_height > 0 and height < self.__min_height:
            return self.__min_height
        if self.__max_height > 0 and height > self.__max_height:
            return self.__max_height

        return self.__height

    def gets_css_width(self) -> float:
        width = self.__width if self.__width > 0 else self.__image_size.width

        if self.__min_width > 0 and width < self.__min_width:
            return self.__min_width
        if self.__max_width > 0 and width > self.__max_width:
            return self.__max_width

        return self.__width

    def has_any_css_size_properties(self) -> bool:
        return (self.has_size_properties()
                or self.has_property(self.__min_width_property)
                or self.has_property(self.__min_height_property)
                or self.has_property(self.__max_width_property)
                or self.has_property(self.__max_height_property))

    def has_property(self, propName: str) -> bool:
        declaration = self.__declarations[propName]
        if declaration is None:
            return False
        return (declaration.has_single_value_of_type(CssValueType.Number)
                or declaration.has_single_value_of_type(CssValueType.Length)
                or declaration.has_single_value_of_type(CssValueType.Percentage))

    def has_size_properties(self) -> bool:
        return self.has_property(self.__width_property) or self.has_property(self.__height_property)

    def is_affected(self, property: str, width: float, height: float) -> bool:
        if self.__declarations[property] is None:
            return False

        if property == self.__max_width_property:
            return width > self.__max_width
        if property == self.__max_height_property:
            return height > self.__max_height
        if property == self.__min_width_property:
            return width < self.__min_width
        if property == self.__min_height_property:
            return height < self.__min_height

        return False

    def is_affected_only(self, width: float, height: float, *propertiesThatAffect: str) -> bool:
        all_properties = [
            self.__max_width_property,
            self.__max_height_property,
            self.__min_width_property,
            self.__min_height_property,
        ]
        for prop in all_properties:
            affects = self.is_affected(prop, width, height)
            should_affect = arrayutil.contains(list(propertiesThatAffect), prop)

            if affects != should_affect:
                return False

        return True

    @staticmethod
    def is_null_or_none(cssDeclaration: CssDeclaration) -> bool:
        return (cssDeclaration is None) or cssDeclaration.value.equals(CssValue.none())

    def is_zero_width_container(self) -> bool:
        if self.__container_size is None or self.__container_size.width > 0:
            return False

        declaration = self.__declarations[self.__max_width_property]
        return declaration is not None and declaration.has_single_value_of_type(CssValueType.Percentage)

    def read_height(self, cssDeclaration: CssDeclaration, defaultValue: float) -> float:
        # WORDSNET-28510 When an image has 'min-height:none' or 'max-height:none', it should not be resized.
        if self.is_null_or_none(cssDeclaration):
            return defaultValue

        return self.read_value(
            cssDeclaration,
            self.__container_size.height if self.__container_size is not None else 0.0)

    @staticmethod
    def read_value(cssDeclaration: CssDeclaration, containerSize: float) -> float:
        if cssDeclaration.has_single_value_of_type(CssValueType.Percentage):
            return containerSize / 100 * cssDeclaration.value.first_value.double_value

        return length_to_point(cssDeclaration.value)

    def read_width(self, cssDeclaration: CssDeclaration, defaultValue: float) -> float:
        # WORDSNET-28510 When an image has 'min-width:none' or 'max-width:none', it should not be resized.
        if self.is_null_or_none(cssDeclaration):
            return defaultValue

        return self.read_value(
            cssDeclaration,
            self.__container_size.width if self.__container_size is not None else 0.0)
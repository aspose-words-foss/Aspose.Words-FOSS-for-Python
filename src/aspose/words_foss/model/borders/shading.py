from __future__ import annotations

import copy
from typing import overload

from dotnet.drawing import Color
from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.formatting.intern.internablecomplexattr import InternableComplexAttr
from aspose.words_foss.model.themes.themecolor import ThemeColor
from aspose.words_foss.model.drawing.core.dml.themes import themecolorconverter
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.formatting.ishadingattrsource import IShadingAttrSource
    from aspose.words_foss.model.borders.textureindex import TextureIndex
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    TextureIndex = _lazy_import(globals(), 'TextureIndex', 'aspose.words_foss.model.borders.textureindex', 'TextureIndex')


def _wrap_int32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _mix_hash(result: int, value: int) -> int:
    # (result * 397) ^ value, in unchecked 32-bit arithmetic as C# does it
    return _wrap_int32(_wrap_int32(result * 397) ^ _wrap_int32(value))


class Shading(InternableComplexAttr, IComplexAttr):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, parent: IShadingAttrSource, key: int, /) -> None: ...
    def __init__(self, parent: IShadingAttrSource = ..., key: int = ..., /) -> None:
        super().__init__()
        self.__parent = None
        self.__key = 0
        self.__texture = TextureIndex(0)
        self.__foreground_pattern_color = None
        self.__background_pattern_color = None
        self.__theme_color = None
        self.__theme_shade = None
        self.__theme_tint = None
        self.__theme_fill = None
        self.__theme_fill_shade = None
        self.__theme_fill_tint = None
        if parent is ... and key is ...:
            self.clear_formatting()
        else:
            self.__parent = parent
            self.__key = key

    @property
    def background_pattern_color(self) -> Color:
        return self.background_pattern_color_internal.to_native_color()

    @background_pattern_color.setter
    def background_pattern_color(self, value: Color) -> None:
        self.background_pattern_color_internal = DrColor.from_native_color(value)

        # WORDSNET-15143 Reset theme color when RGB color is set.
        self.__theme_fill = None
        self.__theme_fill_shade = None
        self.__theme_fill_tint = None

    @property
    def background_pattern_color_internal(self) -> DrColor:
        if self.is_inherited:
            return self.inherited.background_pattern_color_internal
        return self.__background_pattern_color

    @background_pattern_color_internal.setter
    def background_pattern_color_internal(self, value: DrColor) -> None:
        self.before_change()
        self.__background_pattern_color = value

    @property
    def background_pattern_theme_color(self) -> ThemeColor:
        return themecolorconverter.from_string(self.__theme_fill)

    @background_pattern_theme_color.setter
    def background_pattern_theme_color(self, value: ThemeColor) -> None:
        self.__theme_fill = themecolorconverter.to_string(value)
        self.__background_pattern_color = DrColor.Empty

    @property
    def background_tint_and_shade(self) -> float:
        # Note, Word stores inverted values (1 - tint) and (1 + shade) in the document.
        if stringutil.has_chars(self.__theme_fill_tint):
            return 1.0 - (formatterpal.parse_hex(self.__theme_fill_tint) / 255)
        if stringutil.has_chars(self.__theme_fill_shade):
            return -1.0 - (formatterpal.parse_hex(self.__theme_fill_shade) / -255)
        return 0.0

    @background_tint_and_shade.setter
    def background_tint_and_shade(self, value: float) -> None:
        # BackgroundTintAndShade does not work for non-theme colors.
        if not stringutil.has_chars(self.theme_fill):
            raise InvalidOperationException("BackgroundTintAndShade cannot be applied to a non-theme color.")

        argumentutil.check_range_inclusive(value, -1.0, 1.0, "BackgroundTintAndShade")

        self.theme_fill_tint = None
        self.theme_fill_shade = None
        # Note, Word stores inverted value (1 - tint) in the document.
        if value > 0:
            self.theme_fill_tint = formatterpal.int_to_str_x_2(int((1 - value) * 255))
        # Note, Word stores inverted value (1 + shade) in the document.
        if value < 0:
            self.theme_fill_shade = formatterpal.int_to_str_x_2(int((-1 - value) * -255))

    def before_change(self) -> None:
        self.notify_changing()
        if self.is_inherited:
            # Copy all attrs from the inherited border.
            self.copy_from(self.inherited)
            self.__parent = None

    def clear_formatting(self) -> None:
        self.__parent = None
        self.__texture = TextureIndex.TextureNone
        self.__foreground_pattern_color = DrColor.Empty
        self.__background_pattern_color = DrColor.Empty
        self.__theme_color = None
        self.__theme_shade = None
        self.__theme_tint = None
        self.__theme_fill = None
        self.__theme_fill_shade = None
        self.__theme_fill_tint = None

    def clone(self) -> Shading:
        # Not expected to create copies of inherited borders because inherited borders
        # are essentially presentation objects only and created on demand.
        if self.is_inherited:
            raise InvalidOperationException("Cannot clone an inherited attribute.")
        return copy.copy(self)

    def copy_from(self, src: Shading) -> None:
        if src is None:
            raise ArgumentNullException("src")

        # There is no sense in assigning mParent here in the code because this method is called
        # from StopInherit which resets mParent to null right after the call.
        self.__parent = src.__parent
        self.__key = src.__key
        self.__texture = src.texture
        self.__foreground_pattern_color = src.foreground_pattern_color_internal
        self.__background_pattern_color = src.background_pattern_color_internal
        self.__theme_color = src.theme_color
        self.__theme_shade = src.theme_shade
        self.__theme_tint = src.theme_tint
        self.__theme_fill = src.theme_fill
        self.__theme_fill_shade = src.theme_fill_shade
        self.__theme_fill_tint = src.theme_fill_tint

    def deep_clone_complex_attr(self) -> IComplexAttr:
        if self.is_inherited:
            raise InvalidOperationException("Cannot clone an inherited attribute.")
        return copy.copy(self)

    @overload
    def equals(self, rhs: Shading, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, rhs: Shading | object, /) -> bool:
        if rhs is None:
            return False
        if self is rhs:
            return True
        if not isinstance(rhs, Shading):
            return False
        return (
            self.texture == rhs.texture
            and self.foreground_pattern_color_internal == rhs.foreground_pattern_color_internal
            and self.background_pattern_color_internal == rhs.background_pattern_color_internal
            and self.theme_color == rhs.theme_color
            and self.theme_shade == rhs.theme_shade
            and self.theme_tint == rhs.theme_tint
            and self.theme_fill == rhs.theme_fill
            and self.theme_fill_shade == rhs.theme_fill_shade
            and self.theme_fill_tint == rhs.theme_fill_tint
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @property
    def foreground_pattern_color(self) -> Color:
        return self.foreground_pattern_color_internal.to_native_color()

    @foreground_pattern_color.setter
    def foreground_pattern_color(self, value: Color) -> None:
        self.foreground_pattern_color_internal = DrColor.from_native_color(value)

        # WORDSNET-15143 Reset theme color when RGB color is set.
        self.__theme_color = None
        self.__theme_shade = None
        self.__theme_tint = None

    @property
    def foreground_pattern_color_internal(self) -> DrColor:
        if self.is_inherited:
            return self.inherited.foreground_pattern_color_internal
        return self.__foreground_pattern_color

    @foreground_pattern_color_internal.setter
    def foreground_pattern_color_internal(self, value: DrColor) -> None:
        self.before_change()
        self.__foreground_pattern_color = value

    @property
    def foreground_pattern_theme_color(self) -> ThemeColor:
        return themecolorconverter.from_string(self.__theme_color)

    @foreground_pattern_theme_color.setter
    def foreground_pattern_theme_color(self, value: ThemeColor) -> None:
        self.__theme_color = themecolorconverter.to_string(value)
        self.__foreground_pattern_color = DrColor.Empty

    @property
    def foreground_tint_and_shade(self) -> float:
        # Note, Word stores inverted values (1 - tint) and (1 + shade) in the document.
        if stringutil.has_chars(self.__theme_tint):
            return 1.0 - (formatterpal.parse_hex(self.__theme_tint) / 255)
        if stringutil.has_chars(self.__theme_shade):
            return -1.0 - (formatterpal.parse_hex(self.__theme_shade) / -255)
        return 0.0

    @foreground_tint_and_shade.setter
    def foreground_tint_and_shade(self, value: float) -> None:
        # ForegroundTintAndShade does not work for non-theme colors.
        if not stringutil.has_chars(self.theme_color):
            raise InvalidOperationException("ForegroundTintAndShade cannot be applied to a non-theme color.")

        argumentutil.check_range_inclusive(value, -1.0, 1.0, "ForegroundTintAndShade")

        self.theme_tint = None
        self.theme_shade = None
        # Note, Word stores inverted value (1 - tint) in the document.
        if value > 0:
            self.theme_tint = formatterpal.int_to_str_x_2(int((1 - value) * 255))
        # Note, Word stores inverted value (1 + shade) in the document.
        if value < 0:
            self.theme_shade = formatterpal.int_to_str_x_2(int((-1 - value) * -255))

    def get_hash_code(self) -> int:
        result = int(self.__texture)
        fp = self.__foreground_pattern_color
        result = _mix_hash(result, 0 if fp is None else fp.get_hash_code())
        bp = self.__background_pattern_color
        result = _mix_hash(result, 0 if bp is None else bp.get_hash_code())
        result = _mix_hash(result, 0 if self.__theme_color is None else hash(self.__theme_color))
        result = _mix_hash(result, 0 if self.__theme_shade is None else hash(self.__theme_shade))
        result = _mix_hash(result, 0 if self.__theme_tint is None else hash(self.__theme_tint))
        result = _mix_hash(result, 0 if self.__theme_fill is None else hash(self.__theme_fill))
        result = _mix_hash(result, 0 if self.__theme_fill_shade is None else hash(self.__theme_fill_shade))
        result = _mix_hash(result, 0 if self.__theme_fill_tint is None else hash(self.__theme_fill_tint))
        return result

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def inherited(self) -> Shading:
        return self.__parent.fetch_inherited_shading_attr(self.__key)

    @property
    def is_inherited(self) -> bool:
        return self.__parent is not None

    @property
    def is_inherited_complex_attr(self) -> bool:
        return self.is_inherited

    @property
    def is_visible(self) -> bool:
        # WORDSNET-17402 Word does not render shading with "nil" pattern type,
        # even if background color is specified.
        return (self.texture != TextureIndex.TextureNil) and (
            (self.texture != TextureIndex.TextureNone)
            or not self.background_pattern_color_internal.is_empty
        )

    @property
    def texture(self) -> TextureIndex:
        if self.is_inherited:
            return self.inherited.texture
        return self.__texture

    @texture.setter
    def texture(self, value: TextureIndex) -> None:
        self.before_change()
        self.__texture = value

    @property
    def theme_color(self) -> str:
        return self.__theme_color

    @theme_color.setter
    def theme_color(self, value: str) -> None:
        self.__theme_color = value

    @property
    def theme_fill(self) -> str:
        return self.__theme_fill

    @theme_fill.setter
    def theme_fill(self, value: str) -> None:
        self.__theme_fill = value

    @property
    def theme_fill_shade(self) -> str:
        return self.__theme_fill_shade

    @theme_fill_shade.setter
    def theme_fill_shade(self, value: str) -> None:
        self.__theme_fill_shade = value

    @property
    def theme_fill_tint(self) -> str:
        return self.__theme_fill_tint

    @theme_fill_tint.setter
    def theme_fill_tint(self, value: str) -> None:
        self.__theme_fill_tint = value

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


from inspect import getattr_static as _static

Shading.__init__ = _api.keywords(_static(Shading, '__init__'), False, [[], ['parent', 'key']])
Shading.equals = _api.keywords(_static(Shading, 'equals'), False, [['rhs'], ['obj']])

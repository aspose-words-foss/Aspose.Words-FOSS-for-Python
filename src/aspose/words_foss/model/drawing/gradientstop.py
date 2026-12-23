from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientstop import DmlGradientStop
from dotnet.drawing import Color
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColor = _lazy_import(globals(), 'DmlColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolor', 'DmlColor')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.gradientstopcollection import GradientStopCollection


def _double_to_text(value: float) -> str:
    # The shortest round-trip text of a double, as .NET 10 writes it:
    # no ".0" on a whole number, and an exponent as "E+16" or "E-05".
    if value != value:
        return "NaN"
    if value == float("inf"):
        return "Infinity"
    if value == float("-inf"):
        return "-Infinity"
    text = repr(float(value))
    if text.endswith(".0"):
        text = text[:-2]
    if "e" in text:
        mantissa, exponent = text.split("e")
        sign = "-" if exponent.startswith("-") else "+"
        text = mantissa + "E" + sign + exponent.lstrip("+-").zfill(2)
    return text


class GradientStop:
    @overload
    def __init__(self, color: Color, position: float, /) -> None: ...
    @overload
    def __init__(self, color: Color, position: float, transparency: float, /) -> None: ...
    @overload
    def __init__(self, dmlGradientStop: DmlGradientStop, themeProvider: IThemeProvider, parentCollection: GradientStopCollection, /) -> None: ...
    def __init__(self, color: Color | DmlGradientStop, position: float | IThemeProvider, transparency: float | GradientStopCollection = ..., /) -> None:
        self.__parent_collection: GradientStopCollection | None = None
        self.__theme_provider: IThemeProvider | None = None
        if transparency is Ellipsis or isinstance(transparency, (int, float)):
            # GradientStop(Color, double) and GradientStop(Color, double, double)
            argumentutil.check_not_null(color, "Color")
            argumentutil.check_range_inclusive(position, 0.0, 1.0, "Position")
            dml_color = DmlColor.create_from_dr_color(DrColor.from_native_color(color))
            self.__dml_gradient_stop = DmlGradientStop(position, dml_color)
            if transparency is not Ellipsis:
                self.transparency = transparency
            return
        # Internal GradientStop(DmlGradientStop, IThemeProvider, GradientStopCollection)
        argumentutil.check_not_null(color, "dmlGradientStop")
        self.__dml_gradient_stop = color
        self.__theme_provider = position
        self.__parent_collection = transparency

    @property
    def base_color(self) -> Color:
        return self.dml_color.create_unmodified_dr_color(self.__theme_provider).to_color_fix_alpha().to_native_color()

    @property
    def color(self) -> Color:
        return self.dr_color.to_color_fix_alpha().to_native_color()

    @color.setter
    def color(self, value: Color) -> None:
        argumentutil.check_not_null(value, "Color")
        self.dml_gradient_stop.color = DmlColor.create_from_dr_color(DrColor.from_native_color(value))

    @property
    def dml_color(self) -> DmlColor:
        return self.dml_gradient_stop.color

    @property
    def dml_gradient_stop(self) -> DmlGradientStop:
        return self.__dml_gradient_stop

    @property
    def dr_color(self) -> DrColor:
        return self.dml_color.create_dr_color(self.__theme_provider, None)

    def equals(self, obj: object) -> bool:
        if (obj is None) or (type(obj) is not GradientStop):
            return False
        other = obj
        return self.dml_gradient_stop.equals(other.dml_gradient_stop)

    @property
    def parent_collection(self) -> GradientStopCollection:
        return self.__parent_collection

    @parent_collection.setter
    def parent_collection(self, value: GradientStopCollection) -> None:
        self.__parent_collection = value
        # After the parent is set, we should recalculate transparency,
        # as it should be stored inverted for non-font fills.
        from aspose.words_foss.model.text.font import Font

        if (self.__parent_collection is not None) and (self.dml_color.alpha is not None) and not isinstance(self.__parent_collection.parent_fill.parent, Font):
            self.dml_color.update_alpha(1 - self.dml_color.alpha.value)

    @property
    def position(self) -> float:
        return self.dml_gradient_stop.position

    @position.setter
    def position(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, 0.0, 1.0, "Position")
        self.dml_gradient_stop.position = value

    def remove(self) -> None:
        if self.parent_collection is None:
            raise InvalidOperationException("The gradient stop doesn't belong to any collection.")
        self.parent_collection.remove(self)

    def to_string(self) -> str:
        dml_color = self.dml_color
        dml_text = "" if dml_color is None else str(dml_color)
        return f"[{_double_to_text(self.position)} : {dml_text}; Transparency = {_double_to_text(self.transparency)}]"

    @property
    def transparency(self) -> float:
        if self.parent_collection is not None:
            return self.parent_collection.parent_fill.parent.get_transparency(self.dml_color)
        return 0.0 if self.dml_color.alpha is None else self.dml_color.alpha.value

    @transparency.setter
    def transparency(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, 0.0, 1.0, "Transparency")
        if self.parent_collection is None:
            self.dml_color.update_alpha(value)
        else:
            self.parent_collection.parent_fill.parent.set_transparency(self.dml_color, value)

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)


from inspect import getattr_static as _static

GradientStop.__init__ = _api.keywords(_static(GradientStop, '__init__'), False, [['color', 'position'], ['color', 'position', 'transparency'], ['dmlGradientStop', 'themeProvider', 'parentCollection']])

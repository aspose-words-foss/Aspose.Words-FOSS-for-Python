from __future__ import annotations

import struct
from typing import TYPE_CHECKING, overload

from dotnet.drawing import Color

if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor


class DrColor_partial_part_1:
    @property
    def a(self) -> int:
        from aspose.foundation.drawing.drcolor import DrColor
        return (self._DrColor__argb >> DrColor._DrColor__shift_a) & 0xFF

    @staticmethod
    def build_standard_color_names() -> dict[DrColor, str]:
        from aspose.foundation.drawing.drcolor import DrColor
        result: dict[DrColor, str] = {}
        for name, value in vars(DrColor).items():
            if name.startswith("_") or not isinstance(value, DrColor):
                continue
            result[value] = name
        return result

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(a: DrColor, b: DrColor, /) -> bool: ...
    def equals(self, obj: object | DrColor, b: DrColor = ..., /) -> bool:
        from aspose.foundation.drawing.drcolor import DrColor
        # Instance call x.equals(obj): self is the instance, obj the other value.
        # Static call DrColor.equals(a, b): self is a, obj is b.
        if self is None:
            return obj is None
        if not isinstance(obj, DrColor):
            return False
        if self is obj:
            return True
        return self._DrColor__argb == obj._DrColor__argb

    @overload
    @staticmethod
    def from_argb(r: int, g: int, b: int, /) -> DrColor: ...
    @overload
    @staticmethod
    def from_argb(a: int, r: int, g: int, b: int, /) -> DrColor: ...
    @staticmethod
    def from_argb(r: int, g: int, b: int, b_4: int = ..., /) -> DrColor:
        from aspose.foundation.drawing.drcolor import DrColor
        if b_4 is ...:
            return DrColor(r, g, b)
        return DrColor(r, g, b, b_4)

    @staticmethod
    def from_native_color(color: Color) -> DrColor:
        from aspose.foundation.drawing import colorpal
        return colorpal.from_native_color(color)

    def get_hash_code(self) -> int:
        return self._DrColor__argb

    def get_luminance(self) -> float:
        total = (299 * self.r) + (587 * self.g) + (114 * self.b)
        value = float(total) / 255000.0
        return struct.unpack("f", struct.pack("f", value))[0]

    @staticmethod
    def get_system_color(systemColorName: str) -> DrColor:
        from aspose.foundation.drawing import colorpal
        return colorpal.get_system_color(systemColorName)

    @property
    def is_empty(self) -> bool:
        from aspose.foundation.drawing import drargb
        return self._DrColor__argb == drargb.Empty

    @property
    def is_gray(self) -> bool:
        return self.r == self.g and self.g == self.b

    def to_argb(self) -> int:
        return self._DrColor__argb

    def to_color_fix_alpha(self) -> DrColor:
        from aspose.foundation.drawing.drcolor import DrColor
        if self.is_empty:
            return self
        return DrColor(self.r, self.g, self.b)

    def to_native_color(self) -> Color:
        from aspose.foundation.drawing import colorpal
        return colorpal.to_native_color(self)

    def to_string(self) -> str:
        from aspose.foundation.common import formatterpal
        from aspose.foundation.drawing.drcolor import DrColor
        name = formatterpal.int_to_str_x_8(self._DrColor__argb)
        standard_names = DrColor._DrColor__standard_color_names
        if self in standard_names:
            name = standard_names[self]
        return f"DrColor [{name}]"

    @staticmethod
    def op_equality(a: DrColor, b: DrColor) -> bool:
        from aspose.foundation.drawing.drcolor import DrColor
        return DrColor.equals(a, b)

    @staticmethod
    def op_inequality(a: DrColor, b: DrColor) -> bool:
        from aspose.foundation.drawing.drcolor import DrColor
        return not DrColor.equals(a, b)
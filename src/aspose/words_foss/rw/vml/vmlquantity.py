from __future__ import annotations
import math
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.core.pathvalue import PathValue
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    PathValue = _lazy_import(globals(), 'PathValue', 'aspose.words_foss.model.drawing.core.pathvalue', 'PathValue')


class VmlQuantity:
    PixelUnits: str = "px"
    PointUnits: str = "pt"

    @overload
    def __init__(self, value: str, /) -> None: ...

    @overload
    def __init__(self, value: str, defaultUnits: str, /) -> None: ...

    def __init__(self, value: str, defaultUnits: str = ..., /) -> None:
        if defaultUnits is ...:
            defaultUnits = ""
        self.__source: str = value
        self.__number: float = 0.0
        self.__units: str = ""
        self.__is_valid: bool = False

        if value != "":
            # The index of a character where number part ends and units part starts.
            split_index = len(value) - 1
            while split_index >= 0 and not ("0" <= value[split_index] <= "9"):
                split_index -= 1

            number = value[:split_index + 1]
            self.__number = formatterpal.try_parse_double_invariant(number)
            self.__is_valid = not math.isnan(self.__number)

            self.__units = value[split_index + 1:].strip()

            if not stringutil.has_chars(self.__units):
                self.__units = defaultUnits

    def degrees_to_fixed(self) -> int:

        # WORDSNET-19749 Support the postfix "f".
        if self.__units in ("fd", "f"):
            return mathutil.double_to_int(self.__number)
        elif self.__units == "":
            return mathutil.double_to_int(self.__number * 0x10000)
        else:
            return 0

    def distance_to_emus(self) -> int:
        return mathutil.double_to_int(self.distance_to_points() * 12700)

    def distance_to_path_value(self) -> PathValue:
        # andrnosk: WORDSNET-4576 PathValue should be in Twips.
        return PathValue(convertutilcore.point_to_twip(self.distance_to_points()), False)

    def distance_to_points(self) -> float:

        units = self.__units
        if units == "":
            return self.__number
        elif units == "px":
            # andrnosk: WORDSNET-7525 According to specification ECMA 376 possible units designators are
            # cm, mm, in, pt, pc, or px. That is why px is added.
            return convertutilcore.pixel_to_point(self.__number)
        elif units == "pt":
            return self.__number
        elif units == "in":
            return convertutilcore.inch_to_point(self.__number)
        elif units == "mm":
            return convertutilcore.mm_to_point(self.__number)
        elif units == "cm":
            # WORDSNET-11683 The problem occurred because size of shape in the document is specified in cm units.
            return convertutilcore.cm_to_point(self.__number)
        else:
            # If the unit is not known then just return numeric part.
            # Other options are to return 0 or throw, but I do not feel inclined to them.
            # It is up to the caller to check if this instance IsDistance before calling ToPoints.
            return 0.0

    @property
    def is_degrees(self) -> bool:
        return self.__is_valid and (self.__units in ("fd", "f") or self.is_without_units)

    @property
    def is_dimensionless(self) -> bool:
        return self.__is_valid and self.is_without_units

    @property
    def is_distance(self) -> bool:
        return self.__is_valid and (self.is_distance_units or self.is_without_units or self.is_zero)

    @property
    def is_distance_units(self) -> bool:
        return self.__units in ("in", "px", "pt", "mm", "cm")

    @property
    def is_fixed(self) -> bool:
        return self.__is_valid and (self.__units == "f" or self.is_without_units)

    @property
    def is_percent(self) -> bool:
        return self.__is_valid and (self.__units == "%" or self.is_zero)

    @property
    def is_without_units(self) -> bool:
        return self.__units == ""

    @property
    def is_zero(self) -> bool:
        return self.__number == 0 and self.is_without_units

    def percent_to_int(self) -> int:

        if self.is_percent:
            return mathutil.double_to_int(self.__number)
        else:
            return 0

    def to_fixed(self) -> int:

        if self.is_fixed:
            if self.is_dimensionless:
                return mathutil.double_to_int(self.__number * 0x10000)
            else:
                return mathutil.double_to_int(self.__number)
        else:
            return 0
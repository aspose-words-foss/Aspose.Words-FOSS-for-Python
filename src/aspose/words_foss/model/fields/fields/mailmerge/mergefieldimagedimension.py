from __future__ import annotations

import copy
import math
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.fields.mailmerge.mergefieldimagedimensionunit import MergeFieldImageDimensionUnit
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MergeFieldImageDimensionUnit = _lazy_import(globals(), 'MergeFieldImageDimensionUnit', 'aspose.words_foss.model.fields.fields.mailmerge.mergefieldimagedimensionunit', 'MergeFieldImageDimensionUnit')


class MergeFieldImageDimension:
    __unit_name_to_value_map: StringToIntDictionary

    @overload
    def __init__(self, value: float, /) -> None: ...
    @overload
    def __init__(self, value: float, unit: MergeFieldImageDimensionUnit, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, value: float = ..., unit: MergeFieldImageDimensionUnit = ..., /) -> None:
        self.__unit: MergeFieldImageDimensionUnit = MergeFieldImageDimensionUnit.Point
        self.__value: float = 0.0
        if value is ...:
            # The parameterless constructor: Value = -1.0, Unit stays Point.
            self.value = -1.0
            return
        # Assign through the properties to perform value checks.
        self.value = value
        if unit is not ...:
            self.unit = unit

    @classmethod
    def _static_init(cls) -> None:
        cls.__unit_name_to_value_map = cls.build_unit_name_to_value_map()

    @staticmethod
    def build_unit_name_to_value_map() -> StringToIntDictionary:
        unit_name_to_value_map = StringToIntDictionary(False)
        unit_name_to_value_map.add("pt", int(MergeFieldImageDimensionUnit.Point))
        unit_name_to_value_map.add("%", int(MergeFieldImageDimensionUnit.Percent))
        return unit_name_to_value_map

    def clone(self) -> MergeFieldImageDimension:
        # A shallow copy is equal to a deep copy in this case, as all member variables of this class are of value types.
        return copy.copy(self)

    @staticmethod
    def has_value(imageDimension: MergeFieldImageDimension) -> bool:
        return (imageDimension is not None) and (imageDimension.value >= 0)

    @staticmethod
    def to_points(imageDimension: MergeFieldImageDimension, originalValueInPoints: float) -> float:
        # Return the original value of the corresponding image dimension if the given instance does not provide
        # a positive value.
        if not MergeFieldImageDimension.has_value(imageDimension):
            return originalValueInPoints

        unit = imageDimension.__unit
        if unit == MergeFieldImageDimensionUnit.Point:
            return imageDimension.value
        if unit == MergeFieldImageDimensionUnit.Percent:
            return originalValueInPoints * imageDimension.value / 100.0
        # Throw the exception for the compiler. This code is to be unreachable.
        raise InvalidOperationException("Undefined MergeFieldImageDimensionUnit has been encountered.")

    @staticmethod
    def try_parse(valueString: str, unitString: str) -> MergeFieldImageDimension:
        value = formatterpal.try_parse_double_invariant(valueString)
        if math.isnan(value):
            return None

        # The empty unit string corresponds to the Point unit.
        unit = MergeFieldImageDimensionUnit.Point
        if stringutil.has_chars(unitString):
            unit_int = MergeFieldImageDimension.__unit_name_to_value_map[unitString]
            if StringToIntDictionary.is_null_substitute(unit_int):
                return None
            unit = MergeFieldImageDimensionUnit(unit_int)

        dimension = MergeFieldImageDimension()
        dimension.value = value
        dimension.__unit = unit
        return dimension

    @property
    def unit(self) -> MergeFieldImageDimensionUnit:
        return self.__unit

    @unit.setter
    def unit(self, value: MergeFieldImageDimensionUnit) -> None:
        if value == MergeFieldImageDimensionUnit.Point or value == MergeFieldImageDimensionUnit.Percent:
            self.__unit = value
        else:
            raise ArgumentOutOfRangeException("value")

    @property
    def value(self) -> float:
        return self.__value

    @value.setter
    def value(self, value: float) -> None:
        self.__value = value


MergeFieldImageDimension._static_init()


from inspect import getattr_static as _static

MergeFieldImageDimension.__init__ = _api.keywords(_static(MergeFieldImageDimension, '__init__'), False, [['value'], ['value', 'unit'], []])

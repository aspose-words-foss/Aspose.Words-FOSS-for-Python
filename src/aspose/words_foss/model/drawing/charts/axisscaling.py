from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.idmlextensionlistsource import IDmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.charts.axisbound import AxisBound
    from aspose.words_foss.model.drawing.charts.axisorientation import AxisOrientation
    from aspose.words_foss.model.drawing.charts.axisscaletype import AxisScaleType
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic import DoubleOrAutomatic
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    AxisBound = _lazy_import(globals(), 'AxisBound', 'aspose.words_foss.model.drawing.charts.axisbound', 'AxisBound')
    AxisOrientation = _lazy_import(globals(), 'AxisOrientation', 'aspose.words_foss.model.drawing.charts.axisorientation', 'AxisOrientation')
    AxisScaleType = _lazy_import(globals(), 'AxisScaleType', 'aspose.words_foss.model.drawing.charts.axisscaletype', 'AxisScaleType')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    DoubleOrAutomatic = _lazy_import(globals(), 'DoubleOrAutomatic', 'aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic', 'DoubleOrAutomatic')


class AxisScaling(IDmlExtensionListSource):
    def __init__(self) -> None:
        self.__type: AxisScaleType = AxisScaleType.Linear
        self.__log_base: float = 10.0
        self.__minimum: AxisBound = None
        self.__maximum: AxisBound = None
        self.__gap_width: DoubleOrAutomatic = DoubleOrAutomatic.as_null(0.0)
        self.__orientation: AxisOrientation = AxisOrientation.MinMax
        self.__extensions: StringToObjDictionary[DmlExtension] = None

    def clone(self) -> AxisScaling:
        lhs = copy.copy(self)
        lhs.__gap_width = self.__gap_width.clone()
        lhs.__extensions = DmlExtensionListSource.clone_extensions(self.__extensions)
        return lhs

    @property
    def extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.__extensions

    @extensions.setter
    def extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.__extensions = value

    @property
    def gap_width(self) -> DoubleOrAutomatic:
        return self.__gap_width

    @gap_width.setter
    def gap_width(self, value: DoubleOrAutomatic) -> None:
        self.__gap_width = value

    @property
    def log_base(self) -> float:
        return self.__log_base

    @log_base.setter
    def log_base(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, 2.0, 1000.0, "value")
        self.__log_base = value
        self.__type = AxisScaleType.Logarithmic

    @property
    def maximum(self) -> AxisBound:
        return self.__maximum if self.__maximum is not None else AxisBound.Auto

    @maximum.setter
    def maximum(self, value: AxisBound) -> None:
        argumentutil.check_not_null(value, "value")
        self.__maximum = value

    @property
    def maximum_is_defined(self) -> bool:
        return self.__maximum is not None

    @property
    def minimum(self) -> AxisBound:
        return self.__minimum if self.__minimum is not None else AxisBound.Auto

    @minimum.setter
    def minimum(self, value: AxisBound) -> None:
        argumentutil.check_not_null(value, "value")
        self.__minimum = value

    @property
    def minimum_is_defined(self) -> bool:
        return self.__minimum is not None

    @property
    def orientation(self) -> AxisOrientation:
        return self.__orientation

    @orientation.setter
    def orientation(self, value: AxisOrientation) -> None:
        self.__orientation = value

    def set_log_base_without_check(self, value: float) -> None:
        self.__log_base = value
        self.__type = AxisScaleType.Logarithmic

    @property
    def type_(self) -> AxisScaleType:
        return self.__type

    @type_.setter
    def type_(self, value: AxisScaleType) -> None:
        self.__type = value

    type = type_

from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.charts.core.simpletypes.dimensiontype import DimensionType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartformula import DmlChartFormula
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DimensionType = _lazy_import(globals(), 'DimensionType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.dimensiontype', 'DimensionType')
    DmlChartFormula = _lazy_import(globals(), 'DmlChartFormula', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartformula', 'DmlChartFormula')
    DmlChartValueCollection = _lazy_import(globals(), 'DmlChartValueCollection', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection', 'DmlChartValueCollection')


class DmlChartValueRef(DmlExtensionListSource):
    @overload
    def __init__(self, refType: DmlChartValueType, /) -> None: ...
    @overload
    def __init__(self, values: DmlChartValueCollection, /) -> None: ...
    def __init__(self, refType: DmlChartValueType | DmlChartValueCollection, /) -> None:
        super().__init__()
        self.__formula = None
        self.__name_formula = None
        self.__dimension_type = DimensionType(0)
        if isinstance(refType, DmlChartValueCollection):
            self.__values = refType
        else:
            self.__values = DmlChartValueCollection(refType)

    def clone(self) -> DmlChartValueRef:
        lhs = copy.copy(self)
        lhs.__values = self.__values.clone()

        if self.__formula is not None:
            lhs.__formula = self.__formula.clone()

        if self.__name_formula is not None:
            lhs.__name_formula = self.__name_formula.clone()

        lhs.extensions = self.clone_extensions()

        return lhs

    @property
    def dimension_type(self) -> DimensionType:
        return self.__dimension_type

    @dimension_type.setter
    def dimension_type(self, value: DimensionType) -> None:
        self.__dimension_type = value

    @property
    def formula(self) -> DmlChartFormula:
        if self.__formula is None:
            self.__formula = DmlChartFormula()

        return self.__formula

    @property
    def is_literal_data(self) -> bool:
        return self.__formula is None or not stringutil.has_chars(self.__formula.value)

    def mark_as_literal_data(self) -> None:
        if self.is_literal_data:
            return

        self.__formula = None

        # Clear extensions because they may be incorrect for a numLit/strLit element.
        if self.extensions is not None:
            self.extensions.clear()

    @property
    def name_formula(self) -> DmlChartFormula:
        if self.__name_formula is None:
            self.__name_formula = DmlChartFormula()
        return self.__name_formula

    @property
    def values(self) -> DmlChartValueCollection:
        return self.__values
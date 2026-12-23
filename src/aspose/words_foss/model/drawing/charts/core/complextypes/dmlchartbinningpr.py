from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningattr import DmlChartBinningAttr
    from aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic import DoubleOrAutomatic
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
else:
    DmlChartBinningAttr = _lazy_import(globals(), 'DmlChartBinningAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningattr', 'DmlChartBinningAttr')
    DoubleOrAutomatic = _lazy_import(globals(), 'DoubleOrAutomatic', 'aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic', 'DoubleOrAutomatic')
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')


class DmlChartBinningPr:
    __defaults: DmlChartBinningPr = None

    def __init__(self) -> None:
        self.__property_bag: IDmlHierarchicalPropertyBag = DmlHierarchicalPropertyBag()
        self.set_parent(DmlChartBinningPr.__defaults)
        self.set_property(DmlChartBinningAttr.Underflow, DoubleOrAutomatic.as_null(0.0))
        self.set_property(DmlChartBinningAttr.Overflow, DoubleOrAutomatic.as_null(0.0))

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = DmlChartBinningPr()
        cls.__defaults.set_property(DmlChartBinningAttr.BinSize, float("nan"))
        cls.__defaults.set_property(DmlChartBinningAttr.BinCount, -1)
        cls.__defaults.set_property(DmlChartBinningAttr.IntervalClosed, None)

    @property
    def bin_count(self) -> int:
        return int(self.get_property(DmlChartBinningAttr.BinCount))

    @bin_count.setter
    def bin_count(self, value: int) -> None:
        self.set_property(DmlChartBinningAttr.BinCount, value)

    @property
    def bin_size(self) -> float:
        return float(self.get_property(DmlChartBinningAttr.BinSize))

    @bin_size.setter
    def bin_size(self, value: float) -> None:
        self.set_property(DmlChartBinningAttr.BinSize, value)

    def clone(self) -> DmlChartBinningPr:
        lhs = copy.copy(self)
        lhs.__property_bag = self.__property_bag.clone()

        underflow = self.get_property(DmlChartBinningAttr.Underflow)
        lhs.set_property(DmlChartBinningAttr.Underflow, underflow.clone())
        overflow = self.get_property(DmlChartBinningAttr.Overflow)
        lhs.set_property(DmlChartBinningAttr.Overflow, overflow.clone())

        return lhs

    @property
    def count(self) -> int:
        return self.__property_bag.count

    def get_direct_property(self, attr: DmlChartBinningAttr) -> object:
        return self.__property_bag.get_direct_property(int(attr))

    def get_property(self, attr: DmlChartBinningAttr) -> object:
        return self.__property_bag.get_property(int(attr))

    def is_property_specified(self, attr: DmlChartBinningAttr) -> bool:
        return self.__property_bag.is_property_specified(int(attr))

    @property
    def overflow(self) -> DoubleOrAutomatic:
        return self.get_property(DmlChartBinningAttr.Overflow)

    @overflow.setter
    def overflow(self, value: DoubleOrAutomatic) -> None:
        self.set_property(DmlChartBinningAttr.Overflow, value)

    def set_parent(self, parentBag: DmlChartBinningPr) -> None:
        self.__property_bag.parent_bag_provider = DmlChartBinningPr.DmlChartBinningPrParentBagProvider(parentBag)

    def set_property(self, attr: DmlChartBinningAttr, value: object) -> None:
        self.__property_bag.set_property(int(attr), value)

    @property
    def underflow(self) -> DoubleOrAutomatic:
        return self.get_property(DmlChartBinningAttr.Underflow)

    @underflow.setter
    def underflow(self, value: DoubleOrAutomatic) -> None:
        self.set_property(DmlChartBinningAttr.Underflow, value)

    class DmlChartBinningPrParentBagProvider(IDmlHierarchicalPropertyBagParentProvider):
        def __init__(self, parentPr: DmlChartBinningPr) -> None:
            self.__parent_pr: DmlChartBinningPr = parentPr

        def clone(self) -> IDmlHierarchicalPropertyBagParentProvider:
            clone = copy.copy(self)
            if self.__parent_pr is not None:
                clone.__parent_pr = self.__parent_pr.clone()
            return clone

        @property
        def parent_bag(self) -> IDmlHierarchicalPropertyBag:
            if self.__parent_pr is None:
                return None
            return self.__parent_pr._DmlChartBinningPr__property_bag


DmlChartBinningPr._static_init()
from __future__ import annotations

import copy
import math
from typing import overload

from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlineattr import DmlChartTrendlineAttr
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.charts.core.simpletypes.trendlinetype import TrendlineType
else:
    DmlChartTrendlineAttr = _lazy_import(globals(), 'DmlChartTrendlineAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlineattr', 'DmlChartTrendlineAttr')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')
    TrendlineType = _lazy_import(globals(), 'TrendlineType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.trendlinetype', 'TrendlineType')


class DmlChartTrendlinePr:
    __defaults: DmlChartTrendlinePr = None

    class DmlChartTrendlinePrParentBagProvider(IDmlHierarchicalPropertyBagParentProvider):
        def __init__(self, parentPr: DmlChartTrendlinePr) -> None:
            self.__parent_pr: DmlChartTrendlinePr = parentPr

        def clone(self) -> IDmlHierarchicalPropertyBagParentProvider:
            clone = copy.copy(self)
            if self.__parent_pr is not None:
                clone.__parent_pr = self.__parent_pr.clone()
            return clone

        @property
        def parent_bag(self) -> IDmlHierarchicalPropertyBag:
            if self.__parent_pr is None:
                return None
            return self.__parent_pr._DmlChartTrendlinePr__property_bag

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, parentBag: DmlChartTrendlinePr, /) -> None: ...
    def __init__(self, parentBag: DmlChartTrendlinePr = ..., /) -> None:
        if parentBag is ... or parentBag is None:
            parentBag = DmlChartTrendlinePr.__defaults
        self.__property_bag: IDmlHierarchicalPropertyBag = DmlHierarchicalPropertyBag()
        self.__property_bag.parent_bag_provider = DmlChartTrendlinePr.DmlChartTrendlinePrParentBagProvider(parentBag)

    def clone(self) -> DmlChartTrendlinePr:
        lhs = copy.copy(self)
        lhs.__property_bag = self.__property_bag.clone()

        sp_pr = self.get_direct_property(DmlChartTrendlineAttr.SpPr)
        if sp_pr is not None:
            lhs.set_property(DmlChartTrendlineAttr.SpPr, sp_pr.clone())

        label = self.get_direct_property(DmlChartTrendlineAttr.TrendlineLbl)
        if label is not None:
            lhs.set_property(DmlChartTrendlineAttr.TrendlineLbl, label.clone())

        extensions = self.get_direct_property(DmlChartTrendlineAttr.Extensions)
        if extensions is not None:
            lhs.set_property(
                DmlChartTrendlineAttr.Extensions,
                DmlExtensionListSource.clone_extensions(extensions),
            )
        return lhs

    def get_direct_property(self, attr: DmlChartTrendlineAttr) -> object:
        return self.__property_bag.get_direct_property(int(attr))

    def get_property(self, attr: DmlChartTrendlineAttr) -> object:
        return self.__property_bag.get_property(int(attr))

    def is_property_specified(self, attr: DmlChartTrendlineAttr) -> bool:
        return self.__property_bag.is_property_specified(int(attr))

    def set_property(self, attr: DmlChartTrendlineAttr, value: object) -> None:
        self.__property_bag.set_property(int(attr), value)

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = cls()
        defaults = cls.__defaults
        defaults.set_property(DmlChartTrendlineAttr.Backward, 0.0)
        defaults.set_property(DmlChartTrendlineAttr.DispEq, False)
        defaults.set_property(DmlChartTrendlineAttr.DispRSqr, False)
        defaults.set_property(DmlChartTrendlineAttr.Forward, 0.0)
        defaults.set_property(DmlChartTrendlineAttr.Intercept, math.nan)
        defaults.set_property(DmlChartTrendlineAttr.Name, None)
        defaults.set_property(DmlChartTrendlineAttr.Order, 2)
        defaults.set_property(DmlChartTrendlineAttr.Period, 2)
        defaults.set_property(DmlChartTrendlineAttr.TrendlineLbl, None)
        defaults.set_property(DmlChartTrendlineAttr.TrendlineType, TrendlineType.Linear)


DmlChartTrendlinePr._static_init()
from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningpr import DmlChartBinningPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutattr import DmlChartSeriesLayoutAttr
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.charts.core.simpletypes.parentlabellayout import ParentLabelLayout
    from aspose.words_foss.model.drawing.charts.core.simpletypes.quartilemethod import QuartileMethod
    from aspose.words_foss.model.drawing.charts.core.simpletypes.regionlabellayout import RegionLabelLayout
else:
    DmlChartSeriesLayoutAttr = _lazy_import(globals(), 'DmlChartSeriesLayoutAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutattr', 'DmlChartSeriesLayoutAttr')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')
    ParentLabelLayout = _lazy_import(globals(), 'ParentLabelLayout', 'aspose.words_foss.model.drawing.charts.core.simpletypes.parentlabellayout', 'ParentLabelLayout')
    QuartileMethod = _lazy_import(globals(), 'QuartileMethod', 'aspose.words_foss.model.drawing.charts.core.simpletypes.quartilemethod', 'QuartileMethod')
    RegionLabelLayout = _lazy_import(globals(), 'RegionLabelLayout', 'aspose.words_foss.model.drawing.charts.core.simpletypes.regionlabellayout', 'RegionLabelLayout')


class DmlChartSeriesLayoutPr:
    __defaults: DmlChartSeriesLayoutPr

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = None
        cls.__defaults = DmlChartSeriesLayoutPr()
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.ParentLabelLayout, ParentLabelLayout.None_)
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.RegionLabelLayout, RegionLabelLayout.None_)
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.IsConnectorLinesVisible, True)
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.IsMeanLineVisible, False)
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.IsMeanMarkerVisible, True)
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.IsNonOutliersVisible, True)
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.IsOutliersVisible, True)
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.IsAggregation, False)
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.Binning, None)
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.Geography, None)
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.QuartileMethod, QuartileMethod.ExclusiveMedian)
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.Subtotals, None)
        cls.__defaults.set_property(DmlChartSeriesLayoutAttr.Extensions, None)

    def __init__(self) -> None:
        self.__property_bag: IDmlHierarchicalPropertyBag = DmlHierarchicalPropertyBag()
        self.set_parent(DmlChartSeriesLayoutPr.__defaults)

    @property
    def binning(self) -> DmlChartBinningPr:
        return self.get_property(DmlChartSeriesLayoutAttr.Binning)

    @binning.setter
    def binning(self, value: DmlChartBinningPr) -> None:
        self.set_property(DmlChartSeriesLayoutAttr.Binning, value)

    def clone(self) -> DmlChartSeriesLayoutPr:
        lhs = copy.copy(self)
        lhs.__property_bag = self.__property_bag.clone()

        binning = self.get_direct_property(DmlChartSeriesLayoutAttr.Binning)
        if binning is not None:
            self.set_property(DmlChartSeriesLayoutAttr.Binning, binning.clone())

        subtotals = self.get_direct_property(DmlChartSeriesLayoutAttr.Subtotals)
        if subtotals is not None:
            cloned_subtotals = []
            for index in subtotals:
                cloned_subtotals.append(index)
            self.set_property(DmlChartSeriesLayoutAttr.Subtotals, cloned_subtotals)

        extensions = self.get_direct_property(DmlChartSeriesLayoutAttr.Extensions)
        if extensions is not None:
            self.set_property(
                DmlChartSeriesLayoutAttr.Extensions,
                DmlExtensionListSource.clone_extensions(extensions),
            )

        return lhs

    @property
    def count(self) -> int:
        return self.__property_bag.count

    def get_direct_property(self, attr: DmlChartSeriesLayoutAttr) -> object:
        return self.__property_bag.get_direct_property(int(attr))

    def get_property(self, attr: DmlChartSeriesLayoutAttr) -> object:
        return self.__property_bag.get_property(int(attr))

    @property
    def is_aggregation(self) -> bool:
        return self.get_property(DmlChartSeriesLayoutAttr.IsAggregation)

    @is_aggregation.setter
    def is_aggregation(self, value: bool) -> None:
        self.set_property(DmlChartSeriesLayoutAttr.IsAggregation, value)

    @property
    def is_connector_lines_visible(self) -> bool:
        return self.get_property(DmlChartSeriesLayoutAttr.IsConnectorLinesVisible)

    @is_connector_lines_visible.setter
    def is_connector_lines_visible(self, value: bool) -> None:
        self.set_property(DmlChartSeriesLayoutAttr.IsConnectorLinesVisible, value)

    @property
    def is_mean_line_visible(self) -> bool:
        return self.get_property(DmlChartSeriesLayoutAttr.IsMeanLineVisible)

    @is_mean_line_visible.setter
    def is_mean_line_visible(self, value: bool) -> None:
        self.set_property(DmlChartSeriesLayoutAttr.IsMeanLineVisible, value)

    @property
    def is_mean_marker_visible(self) -> bool:
        return self.get_property(DmlChartSeriesLayoutAttr.IsMeanMarkerVisible)

    @is_mean_marker_visible.setter
    def is_mean_marker_visible(self, value: bool) -> None:
        self.set_property(DmlChartSeriesLayoutAttr.IsMeanMarkerVisible, value)

    @property
    def is_non_outliers_visible(self) -> bool:
        return self.get_property(DmlChartSeriesLayoutAttr.IsNonOutliersVisible)

    @is_non_outliers_visible.setter
    def is_non_outliers_visible(self, value: bool) -> None:
        self.set_property(DmlChartSeriesLayoutAttr.IsNonOutliersVisible, value)

    @property
    def is_outliers_visible(self) -> bool:
        return self.get_property(DmlChartSeriesLayoutAttr.IsOutliersVisible)

    @is_outliers_visible.setter
    def is_outliers_visible(self, value: bool) -> None:
        self.set_property(DmlChartSeriesLayoutAttr.IsOutliersVisible, value)

    def is_property_specified(self, attr: DmlChartSeriesLayoutAttr) -> bool:
        return self.__property_bag.is_property_specified(int(attr))

    @property
    def quartile_method(self) -> QuartileMethod:
        return self.get_property(DmlChartSeriesLayoutAttr.QuartileMethod)

    @quartile_method.setter
    def quartile_method(self, value: QuartileMethod) -> None:
        self.set_property(DmlChartSeriesLayoutAttr.QuartileMethod, value)

    def set_parent(self, parentBag: DmlChartSeriesLayoutPr) -> None:
        self.__property_bag.parent_bag_provider = DmlChartSeriesLayoutPr.DmlChartSeriesLayoutPrParentBagProvider(parentBag)

    def set_property(self, attr: DmlChartSeriesLayoutAttr, value: object) -> None:
        self.__property_bag.set_property(int(attr), value)

    @property
    def sub_totals(self) -> list[int]:
        return self.get_direct_property(DmlChartSeriesLayoutAttr.Subtotals)

    @sub_totals.setter
    def sub_totals(self, value: list[int]) -> None:
        self.set_property(DmlChartSeriesLayoutAttr.Subtotals, value)

    class DmlChartSeriesLayoutPrParentBagProvider(IDmlHierarchicalPropertyBagParentProvider):
        def __init__(self, parentPr: DmlChartSeriesLayoutPr) -> None:
            self.__parent_pr: DmlChartSeriesLayoutPr = parentPr

        def clone(self) -> IDmlHierarchicalPropertyBagParentProvider:
            result = copy.copy(self)
            if self.__parent_pr is not None:
                result.__parent_pr = self.__parent_pr.clone()
            return result

        @property
        def parent_bag(self) -> IDmlHierarchicalPropertyBag:
            if self.__parent_pr is not None:
                return self.__parent_pr._DmlChartSeriesLayoutPr__property_bag
            return None


DmlChartSeriesLayoutPr._static_init()
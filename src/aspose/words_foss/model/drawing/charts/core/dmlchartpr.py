from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core import dmlchartutil
    from aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection import BarDirection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.barshape import BarShape
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbandformats import DmlChartBandFormats
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.charts.core.simpletypes.ofpietype import OfPieType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.radarstyle import RadarStyle
    from aspose.words_foss.model.drawing.charts.core.simpletypes.scatterstyle import ScatterStyle
    from aspose.words_foss.model.drawing.charts.core.simpletypes.sizerepresents import SizeRepresents
    from aspose.words_foss.model.drawing.charts.core.simpletypes.splittype import SplitType
else:
    dmlchartutil = _lazy_import(globals(), 'dmlchartutil', 'aspose.words_foss.model.drawing.charts.core', 'dmlchartutil')
    BarDirection = _lazy_import(globals(), 'BarDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection', 'BarDirection')
    BarShape = _lazy_import(globals(), 'BarShape', 'aspose.words_foss.model.drawing.charts.core.simpletypes.barshape', 'BarShape')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartBandFormats = _lazy_import(globals(), 'DmlChartBandFormats', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbandformats', 'DmlChartBandFormats')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')
    OfPieType = _lazy_import(globals(), 'OfPieType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.ofpietype', 'OfPieType')
    RadarStyle = _lazy_import(globals(), 'RadarStyle', 'aspose.words_foss.model.drawing.charts.core.simpletypes.radarstyle', 'RadarStyle')
    ScatterStyle = _lazy_import(globals(), 'ScatterStyle', 'aspose.words_foss.model.drawing.charts.core.simpletypes.scatterstyle', 'ScatterStyle')
    SizeRepresents = _lazy_import(globals(), 'SizeRepresents', 'aspose.words_foss.model.drawing.charts.core.simpletypes.sizerepresents', 'SizeRepresents')
    SplitType = _lazy_import(globals(), 'SplitType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.splittype', 'SplitType')


class DmlChartPr:
    __default_pr: DmlChartPr = None
    __default_pr_after_2007: DmlChartPr = None

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, /) -> None: ...
    def __init__(self, doc: DocumentBase = ..., /) -> None:
        if doc is ...:
            doc = None
        # Field initializer: new DmlHierarchicalPropertyBag()
        self.__pr_bag: IDmlHierarchicalPropertyBag = DmlHierarchicalPropertyBag()
        # WORDSNET-20872 The defaults depend on the document version
        # (7.2.2.2 AppVersion (Application Version)).
        # The version in CompatibilityOptions does not affect the defaults.
        defaults = (
            DmlChartPr.__default_pr
            if dmlchartutil.is_ms_word_2007_or_lower(doc)
            else DmlChartPr.__default_pr_after_2007
        )
        self.__pr_bag.parent_bag_provider = DmlChartPr.DmlChartPrParentBagProvider(defaults)
        # Collection of series must be present in properties directly.
        self.__pr_bag.set_property(int(DmlChartAttrs.Series), [])
        # Also all complex types must be present in properties directly.
        self.__pr_bag.set_property(int(DmlChartAttrs.DropLines), DmlChartSpPr())
        self.__pr_bag.set_property(int(DmlChartAttrs.HiLowLines), DmlChartSpPr())
        self.__pr_bag.set_property(int(DmlChartAttrs.SerLines), DmlChartSpPr())
        self.__pr_bag.set_property(int(DmlChartAttrs.BandFmts), DmlChartBandFormats())

    @property
    def bar_direction(self) -> BarDirection:
        return BarDirection(self.get_property(DmlChartAttrs.BarDir))

    @bar_direction.setter
    def bar_direction(self, value: BarDirection) -> None:
        self.set_property(DmlChartAttrs.BarDir, value)

    def clone(self) -> DmlChartPr:
        lhs = copy.copy(self)
        lhs.__pr_bag = self.__pr_bag.clone()

        cloning_series = self.get_direct_property(DmlChartAttrs.Series)
        if cloning_series is not None:
            cloned_series = []
            for series in cloning_series:
                cloned = series.clone()
                cloned_series.append(cloned)
            lhs.set_property(DmlChartAttrs.Series, cloned_series)

            # Assign owner
            for i in range(len(cloning_series)):
                series = cloning_series[i]
                if series.owner is not None:
                    owner = series.owner
                    owner_index = cloning_series.index(owner) if owner in cloning_series else -1
                    if not 0 <= owner_index < len(cloned_series):
                        raise IndexError(
                            "Index was out of range. Must be non-negative and "
                            "less than the size of the collection."
                        )
                    cloned_series[i].owner = cloned_series[owner_index]

        labels = self.get_direct_property(DmlChartAttrs.DLbls)
        if labels is not None:
            lhs.set_property(DmlChartAttrs.DLbls, labels.clone())

        drop_lines = self.get_direct_property(DmlChartAttrs.DropLines)
        if drop_lines is not None:
            lhs.set_property(DmlChartAttrs.DropLines, drop_lines.clone())

        hi_low_lines = self.get_direct_property(DmlChartAttrs.HiLowLines)
        if hi_low_lines is not None:
            lhs.set_property(DmlChartAttrs.HiLowLines, hi_low_lines.clone())

        ser_lines = self.get_direct_property(DmlChartAttrs.SerLines)
        if ser_lines is not None:
            lhs.set_property(DmlChartAttrs.SerLines, ser_lines.clone())

        up_down_bars = self.get_direct_property(DmlChartAttrs.UpDownBars)
        if up_down_bars is not None:
            lhs.set_property(DmlChartAttrs.UpDownBars, up_down_bars.clone())

        split = self.get_direct_property(DmlChartAttrs.CustSplit)
        if split is not None:
            lhs.set_property(DmlChartAttrs.CustSplit, list(split))

        band_formats = self.get_direct_property(DmlChartAttrs.BandFmts)
        if band_formats is not None:
            lhs.set_property(DmlChartAttrs.BandFmts, band_formats.clone())

        extensions = self.get_direct_property(DmlChartAttrs.Extensions)
        if extensions is not None:
            lhs.set_property(
                DmlChartAttrs.Extensions,
                DmlExtensionListSource.clone_extensions(extensions),
            )

        return lhs

    @staticmethod
    def get_defaults() -> DmlChartPr:
        defaults = DmlChartPr()
        defaults.set_property(DmlChartAttrs.AxIdX, 0)
        defaults.set_property(DmlChartAttrs.AxIdY, 1)
        defaults.set_property(DmlChartAttrs.AxIdZ, 2)
        defaults.set_property(DmlChartAttrs.DLbls, None)
        defaults.set_property(DmlChartAttrs.IsDropLinesVisible, False)
        defaults.set_property(DmlChartAttrs.IsHiLowLinesVisible, False)
        defaults.set_property(DmlChartAttrs.GapDepth, 150)
        defaults.set_property(DmlChartAttrs.GapWidth, 150)
        defaults.set_property(DmlChartAttrs.Grouping, Grouping.Standard)
        defaults.set_property(DmlChartAttrs.VaryColors, False)
        defaults.set_property(DmlChartAttrs.BarDir, BarDirection.Bar)
        defaults.set_property(DmlChartAttrs.Shape, BarShape.Box)
        defaults.set_property(DmlChartAttrs.Overlap, 0)
        defaults.set_property(DmlChartAttrs.BubbleScale, 0)
        defaults.set_property(DmlChartAttrs.ShowNegBubbles, False)
        defaults.set_property(DmlChartAttrs.ShowSerLine, False)
        defaults.set_property(DmlChartAttrs.SizeRepresents, SizeRepresents.Area)
        defaults.set_property(DmlChartAttrs.FirstSliceAng, 0)
        defaults.set_property(DmlChartAttrs.HoleSize, 10)
        defaults.set_property(DmlChartAttrs.ShowMarker, False)
        defaults.set_property(DmlChartAttrs.Smooth, False)
        defaults.set_property(DmlChartAttrs.CustSplit, [])
        defaults.set_property(DmlChartAttrs.OfPieType, OfPieType.Pie)
        defaults.set_property(DmlChartAttrs.SecondPieSize, 75)
        defaults.set_property(DmlChartAttrs.SplitPos, float("nan"))
        defaults.set_property(DmlChartAttrs.SplitType, SplitType.Auto)
        defaults.set_property(DmlChartAttrs.RadarStyle, RadarStyle.Standard)
        defaults.set_property(DmlChartAttrs.ScatterStyle, ScatterStyle.None_)
        defaults.set_property(DmlChartAttrs.Wireframe, False)
        defaults.set_property(DmlChartAttrs.Extensions, None)

        return defaults

    @staticmethod
    def get_defaults_after_2007() -> DmlChartPr:
        defaults = DmlChartPr.get_defaults()
        defaults.set_property(DmlChartAttrs.VaryColors, True)

        return defaults

    def get_direct_property(self, attr: DmlChartAttrs) -> object:
        return self.__pr_bag.get_direct_property(int(attr))

    def get_property(self, attr: DmlChartAttrs) -> object:
        return self.__pr_bag.get_property(int(attr))

    @property
    def grouping(self) -> Grouping:
        return Grouping(self.get_property(DmlChartAttrs.Grouping))

    @grouping.setter
    def grouping(self, value: Grouping) -> None:
        self.set_property(DmlChartAttrs.Grouping, value)

    def is_property_specified(self, attr: DmlChartAttrs) -> bool:
        return self.__pr_bag.is_property_specified(int(attr))

    @property
    def of_pie_type(self) -> OfPieType:
        return OfPieType(self.get_property(DmlChartAttrs.OfPieType))

    @of_pie_type.setter
    def of_pie_type(self, value: OfPieType) -> None:
        self.set_property(DmlChartAttrs.OfPieType, value)

    def set_property(self, attr: DmlChartAttrs, value: object) -> None:
        self.__pr_bag.set_property(int(attr), value)

    @classmethod
    def _static_init(cls) -> None:
        cls.__default_pr = cls.get_defaults()
        cls.__default_pr_after_2007 = cls.get_defaults_after_2007()

    class DmlChartPrParentBagProvider(IDmlHierarchicalPropertyBagParentProvider):
        def __init__(self, parentPr: DmlChartPr) -> None:
            self.__parent_pr: DmlChartPr = parentPr

        def clone(self) -> IDmlHierarchicalPropertyBagParentProvider:
            lhs = copy.copy(self)
            if self.__parent_pr is not None:
                lhs.__parent_pr = self.__parent_pr.clone()
            return lhs

        @property
        def parent_bag(self) -> IDmlHierarchicalPropertyBag:
            if self.__parent_pr is not None:
                return self.__parent_pr._DmlChartPr__pr_bag
            return None


DmlChartPr._static_init()
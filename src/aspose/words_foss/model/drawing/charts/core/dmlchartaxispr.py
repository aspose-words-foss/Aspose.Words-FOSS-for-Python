from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.axiscrosses import AxisCrosses
    from aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition import AxisPosition
    from aspose.words_foss.model.drawing.charts.axisscaling import AxisScaling
    from aspose.words_foss.model.drawing.charts.axistickmark import AxisTickMark
    from aspose.words_foss.model.drawing.charts.axistimeunit import AxisTimeUnit
    from aspose.words_foss.model.drawing.charts.axisticklabelposition import AxisTickLabelPosition
    from aspose.words_foss.model.drawing.charts.core.simpletypes.crossbetween import CrossBetween
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs import DmlChartAxisAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.charts.core.dmlchartutil import is_ms_word_2007_or_lower
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic import DoubleOrAutomatic
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.charts.core.simpletypes.labelalignment import LabelAlignment
else:
    AxisCrosses = _lazy_import(globals(), 'AxisCrosses', 'aspose.words_foss.model.drawing.charts.axiscrosses', 'AxisCrosses')
    AxisPosition = _lazy_import(globals(), 'AxisPosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition', 'AxisPosition')
    AxisScaling = _lazy_import(globals(), 'AxisScaling', 'aspose.words_foss.model.drawing.charts.axisscaling', 'AxisScaling')
    AxisTickMark = _lazy_import(globals(), 'AxisTickMark', 'aspose.words_foss.model.drawing.charts.axistickmark', 'AxisTickMark')
    AxisTimeUnit = _lazy_import(globals(), 'AxisTimeUnit', 'aspose.words_foss.model.drawing.charts.axistimeunit', 'AxisTimeUnit')
    AxisTickLabelPosition = _lazy_import(globals(), 'AxisTickLabelPosition', 'aspose.words_foss.model.drawing.charts.axisticklabelposition', 'AxisTickLabelPosition')
    CrossBetween = _lazy_import(globals(), 'CrossBetween', 'aspose.words_foss.model.drawing.charts.core.simpletypes.crossbetween', 'CrossBetween')
    DmlChartAxisAttrs = _lazy_import(globals(), 'DmlChartAxisAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs', 'DmlChartAxisAttrs')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')
    is_ms_word_2007_or_lower = _lazy_import(globals(), 'is_ms_word_2007_or_lower', 'aspose.words_foss.model.drawing.charts.core.dmlchartutil', 'is_ms_word_2007_or_lower')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')
    DoubleOrAutomatic = _lazy_import(globals(), 'DoubleOrAutomatic', 'aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic', 'DoubleOrAutomatic')
    LabelAlignment = _lazy_import(globals(), 'LabelAlignment', 'aspose.words_foss.model.drawing.charts.core.simpletypes.labelalignment', 'LabelAlignment')


class DmlChartAxisPr:
    __default_pr: DmlChartAxisPr
    __default_pr_after_2007: DmlChartAxisPr
    __chart_ex_default_pr: DmlChartAxisPr

    @overload
    def __init__(self, document: DocumentBase, isChartEx: bool, /) -> None: ...

    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, defaults: DmlChartAxisPr, /) -> None: ...

    def __init__(self, document: DocumentBase | DmlChartAxisPr = ..., isChartEx: bool = ..., /) -> None:
        self.__pr_bag: IDmlHierarchicalPropertyBag = DmlHierarchicalPropertyBag()

        if document is Ellipsis:
            defaults = None
        elif isinstance(document, DmlChartAxisPr):
            defaults = document
        else:
            defaults = DmlChartAxisPr.get_defaults(document, isChartEx)

        if defaults is not None:
            self.__pr_bag.parent_bag_provider = DmlChartAxisPr.DmlChartAxisPrParentBagProvider(defaults)

        # Also all complex types must be present in properties directly.
        self.set_property(DmlChartAxisAttrs.SpPr, DmlChartSpPr())
        self.set_property(DmlChartAxisAttrs.TxPr, DmlChartTxPr())
        # MajorUnit and MinorUnit allows only positive values, let's set default values as in renderer.
        self.set_property(DmlChartAxisAttrs.MajorUnit, DoubleOrAutomatic.as_null(1.0))
        self.set_property(DmlChartAxisAttrs.MinorUnit, DoubleOrAutomatic.as_null(0.5))
        self.set_property(DmlChartAxisAttrs.Scaling, AxisScaling())

    def clone(self) -> DmlChartAxisPr:
        lhs = copy.copy(self)
        lhs.__pr_bag = self.__pr_bag.clone()

        sp_pr = self.get_property(DmlChartAxisAttrs.SpPr)
        lhs.set_property(DmlChartAxisAttrs.SpPr, sp_pr.clone())

        tx_pr = self.get_property(DmlChartAxisAttrs.TxPr)
        lhs.set_property(DmlChartAxisAttrs.TxPr, tx_pr.clone())

        major_unit = self.get_property(DmlChartAxisAttrs.MajorUnit)
        lhs.set_property(DmlChartAxisAttrs.MajorUnit, major_unit.clone())

        minor_unit = self.get_property(DmlChartAxisAttrs.MinorUnit)
        lhs.set_property(DmlChartAxisAttrs.MinorUnit, minor_unit.clone())

        scaling = self.get_property(DmlChartAxisAttrs.Scaling)
        lhs.set_property(DmlChartAxisAttrs.Scaling, scaling.clone())

        major_gridlines = self.get_direct_property(DmlChartAxisAttrs.MajorGridlines)
        if major_gridlines is not None:
            lhs.set_property(DmlChartAxisAttrs.MajorGridlines, major_gridlines.clone())

        minor_gridlines = self.get_direct_property(DmlChartAxisAttrs.MinorGridlines)
        if minor_gridlines is not None:
            lhs.set_property(DmlChartAxisAttrs.MinorGridlines, minor_gridlines.clone())

        self.clone_extensions_attribute(DmlChartAxisAttrs.TickLblExtensions, lhs)
        self.clone_extensions_attribute(DmlChartAxisAttrs.MajorTickMarkExtensions, lhs)
        self.clone_extensions_attribute(DmlChartAxisAttrs.MinorTickMarkExtensions, lhs)

        display_unit = self.get_direct_property(DmlChartAxisAttrs.DisplayUnit)
        if display_unit is not None:
            lhs.set_property(DmlChartAxisAttrs.DisplayUnit, display_unit.clone())

        num_fmt = self.get_direct_property(DmlChartAxisAttrs.NumFmt)
        if num_fmt is not None:
            lhs.set_property(DmlChartAxisAttrs.NumFmt, num_fmt.clone())

        return lhs

    def clone_extensions_attribute(self, attribute: DmlChartAxisAttrs, destination: DmlChartAxisPr) -> None:
        extensions = self.get_direct_property(attribute)
        if extensions is not None:
            destination.set_property(attribute, DmlExtensionListSource.clone_extensions(extensions))

    @staticmethod
    def get_defaults(document: DocumentBase, isChartEx: bool) -> DmlChartAxisPr:
        if isChartEx:
            return DmlChartAxisPr.__chart_ex_default_pr
        return DmlChartAxisPr.__default_pr if is_ms_word_2007_or_lower(document) else DmlChartAxisPr.__default_pr_after_2007

    def get_direct_property(self, attr: DmlChartAxisAttrs) -> object:
        return self.__pr_bag.get_direct_property(int(attr))

    def get_property(self, attr: DmlChartAxisAttrs) -> object:
        return self.__pr_bag.get_property(int(attr))

    def is_property_specified(self, attr: DmlChartAxisAttrs) -> bool:
        return self.__pr_bag.is_property_specified(int(attr))

    @staticmethod
    def set_chart_ex_defaults() -> DmlChartAxisPr:
        defaults = DmlChartAxisPr.set_defaults()
        # Tick marks are None as default in Word 2016 charts.
        defaults.set_property(DmlChartAxisAttrs.MajorTickMark, AxisTickMark.None_)
        defaults.set_property(DmlChartAxisAttrs.MinorTickMark, AxisTickMark.None_)
        return defaults

    @staticmethod
    def set_defaults() -> DmlChartAxisPr:
        defaults = DmlChartAxisPr()
        # No default value.
        defaults.set_property(DmlChartAxisAttrs.AxId, 0)
        defaults.set_property(DmlChartAxisAttrs.IsAutoCategoryType, False)
        defaults.set_property(DmlChartAxisAttrs.IsDateCategoryAxis, False)
        # No default value. Attribute is required and cannot be omitted.
        defaults.set_property(DmlChartAxisAttrs.AxPos, AxisPosition.Bottom)
        defaults.set_property(DmlChartAxisAttrs.BaseTimeUnit, AxisTimeUnit.Automatic)
        # It seems MS Word always uses autoZero (Automatic) value. So lets use it as default.
        defaults.set_property(DmlChartAxisAttrs.Crosses, AxisCrosses.Automatic)
        # The property is public, so set it to 0 by default.
        defaults.set_property(DmlChartAxisAttrs.CrossesAt, 0.0)
        # No default value. Attribute is required.
        defaults.set_property(DmlChartAxisAttrs.CrossAx, 0)
        defaults.set_property(DmlChartAxisAttrs.CrossBetween, CrossBetween.Between)
        # By default this is false. Is true if 'delete' element is present.
        defaults.set_property(DmlChartAxisAttrs.LblAlgn, LabelAlignment.Default)
        # Default is 100.
        defaults.set_property(DmlChartAxisAttrs.TickLabelOffset, 100)
        # Default is days.
        defaults.set_property(DmlChartAxisAttrs.MajorUnitScale, AxisTimeUnit.Automatic)
        # Default is days.
        defaults.set_property(DmlChartAxisAttrs.MinorUnitScale, AxisTimeUnit.Automatic)
        # Tick marks are Cross as default in MS Office starting from the 2010 version.
        defaults.set_property(DmlChartAxisAttrs.MajorTickMark, AxisTickMark.Outside)
        defaults.set_property(DmlChartAxisAttrs.MinorTickMark, AxisTickMark.None_)
        defaults.set_property(DmlChartAxisAttrs.NoMultiLvlLbl, False)
        defaults.set_property(DmlChartAxisAttrs.TickLblPos, AxisTickLabelPosition.Default)
        defaults.set_property(DmlChartAxisAttrs.TickLabelSpacing, 1)
        defaults.set_property(DmlChartAxisAttrs.TickLabelSpacingIsAuto, True)
        defaults.set_property(DmlChartAxisAttrs.TickMarkSpacing, 1)
        defaults.set_property(DmlChartAxisAttrs.Hidden, False)
        return defaults

    @staticmethod
    def set_defaults_after_2007() -> DmlChartAxisPr:
        defaults = DmlChartAxisPr.set_defaults()
        # Tick marks are Cross as default in MS Office starting from the 2010 version.
        defaults.set_property(DmlChartAxisAttrs.MajorTickMark, AxisTickMark.Cross)
        defaults.set_property(DmlChartAxisAttrs.MinorTickMark, AxisTickMark.Cross)
        return defaults

    def set_property(self, attr: DmlChartAxisAttrs, value: object) -> None:
        self.__pr_bag.set_property(int(attr), value)

    @classmethod
    def _static_init(cls) -> None:
        DmlChartAxisPr.__default_pr = DmlChartAxisPr.set_defaults()
        DmlChartAxisPr.__default_pr_after_2007 = DmlChartAxisPr.set_defaults_after_2007()
        DmlChartAxisPr.__chart_ex_default_pr = DmlChartAxisPr.set_chart_ex_defaults()

    class DmlChartAxisPrParentBagProvider(IDmlHierarchicalPropertyBagParentProvider):
        def __init__(self, parentPr: DmlChartAxisPr) -> None:
            self.__parent_pr: DmlChartAxisPr = parentPr

        def clone(self) -> IDmlHierarchicalPropertyBagParentProvider:
            lhs = copy.copy(self)
            if self.__parent_pr is not None:
                lhs.__parent_pr = self.__parent_pr.clone()
            return lhs

        @property
        def parent_bag(self) -> IDmlHierarchicalPropertyBag:
            if self.__parent_pr is None:
                return None
            return self.__parent_pr._DmlChartAxisPr__pr_bag


DmlChartAxisPr._static_init()
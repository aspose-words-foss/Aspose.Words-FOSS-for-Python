from __future__ import annotations

import copy
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.drawing.charts.chartdatalabelposition import ChartDataLabelPosition
from aspose.words_foss.model.text.controlchar import CrLf
from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr_partial_part_1 import DmlChartDataLabelPr_partial_part_1
from aspose.words_foss.model.drawing.core.dml.dmlextensionuri import DataLabels
from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.drawing.charts.core.dmlchartutil import is_ms_word_2007_or_lower
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
else:
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    is_ms_word_2007_or_lower = _lazy_import(globals(), 'is_ms_word_2007_or_lower', 'aspose.words_foss.model.drawing.charts.core.dmlchartutil', 'is_ms_word_2007_or_lower')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlExtension = _lazy_import(globals(), 'DmlExtension', 'aspose.words_foss.model.drawing.core.dml.dmlextension', 'DmlExtension')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag


class DmlChartDataLabelPr(DmlChartDataLabelPr_partial_part_1):
    __defaults_after_2007: DmlChartDataLabelPr = None
    __chart_ex_defaults: DmlChartDataLabelPr = None
    __defaults: DmlChartDataLabelPr = None
    __extension_attributes_to_ignore: list[int] = [int(DmlChartDataLabelAttrs.XForSave)]
    DefaultPosition: ChartDataLabelPosition = ChartDataLabelPosition(-1)
    __cell_range_field_type: str = "CELLRANGE"
    __cell_range_field_code: str = "[CELLRANGE]"
    __series_field_type: str = "SERIESNAME"
    __series_field_code: str = "[SERIES NAME]"
    __category_field_type: str = "CATEGORYNAME"
    __category_field_code: str = "[CATEGORY NAME]"
    __x_value_field_type: str = "XVALUE"
    __x_value_field_code: str = "[X VALUE]"
    __value_field_type: str = "VALUE"
    __value_field_code: str = "[VALUE]"
    __bubble_size_field_type: str = "BUBBLESIZE"
    __bubble_size_field_code: str = "[BUBBLESIZE]"
    __percentage_field_type: str = "PERCENTAGE"
    __percentage_field_code: str = "[PERCENTAGE]"

    class DmlChartDataLabelPrParentBagProvider(IDmlHierarchicalPropertyBagParentProvider):
        def __init__(self, parentPr: DmlChartDataLabelPr) -> None:
            self.__parent_pr: DmlChartDataLabelPr = parentPr

        def clone(self) -> IDmlHierarchicalPropertyBagParentProvider:
            clone_provider = copy.copy(self)
            if self.__parent_pr is not None:
                clone_provider.__parent_pr = self.__parent_pr.clone()
            return clone_provider

        @property
        def parent_bag(self) -> IDmlHierarchicalPropertyBag:
            if self.__parent_pr is None:
                return None
            return self.__parent_pr._DmlChartDataLabelPr__property_bag

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = cls.get_defaults()
        cls.__defaults_after_2007 = cls.get_defaults_after_2007()
        cls.__chart_ex_defaults = cls.get_chart_ex_defaults()

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, chart: DmlChart, /) -> None: ...
    @overload
    def __init__(self, parentBag: DmlChartDataLabelPr, chart: DmlChart, /) -> None: ...
    @overload
    def __init__(self, parentBag: DmlChartDataLabelPr, doc: DocumentBase, isChartEx: bool, /) -> None: ...
    def __init__(self, chart: DmlChart | DmlChartDataLabelPr = ..., doc: DmlChart | DocumentBase = ..., isChartEx: bool = ..., /) -> None:
        self.__property_bag: IDmlHierarchicalPropertyBag = DmlHierarchicalPropertyBag()
        if isChartEx is not ...:
            # (parentBag, doc, isChartEx)
            parent_bag = chart
            source_doc = doc
            is_chart_ex = isChartEx
        else:
            if doc is not ...:
                # (parentBag, chart)
                parent_bag = chart
                source_chart = doc
            else:
                # () or (chart)
                parent_bag = None
                source_chart = None if chart is ... else chart
            source_doc = None if source_chart is None else source_chart.document
            is_chart_ex = source_chart is not None and source_chart.chart_type == DmlChartType.ChartExChart
        if parent_bag is not None:
            parent_pr = parent_bag
        else:
            parent_pr = DmlChartDataLabelPr.get_defaults(source_doc, is_chart_ex)
        self.__property_bag.parent_bag_provider = DmlChartDataLabelPr.DmlChartDataLabelPrParentBagProvider(parent_pr)

    def clear(self) -> None:
        self.__property_bag.remove_all()
        self.__property_bag.extension_properties = None

    def clone(self) -> DmlChartDataLabelPr:
        lhs = copy.copy(self)
        lhs.__property_bag = self.__property_bag.clone()

        layout = self.get_direct_property(DmlChartDataLabelAttrs.Layout)
        if layout is not None:
            lhs.set_property(DmlChartDataLabelAttrs.Layout, layout.clone())

        num_format = self.get_direct_property(DmlChartDataLabelAttrs.NumFmt)
        if num_format is not None:
            lhs.set_property(DmlChartDataLabelAttrs.NumFmt, num_format.clone())

        sp_pr = self.get_direct_property(DmlChartDataLabelAttrs.SpPr)
        if sp_pr is not None:
            lhs.set_property(DmlChartDataLabelAttrs.SpPr, sp_pr.clone())

        tx = self.get_direct_property(DmlChartDataLabelAttrs.Tx)
        if tx is not None:
            lhs.set_property(DmlChartDataLabelAttrs.Tx, tx.clone())

        tx_pr = self.get_direct_property(DmlChartDataLabelAttrs.TxPr)
        if tx_pr is not None:
            lhs.set_property(DmlChartDataLabelAttrs.TxPr, tx_pr.clone())

        leader_lines = self.get_direct_property(DmlChartDataLabelAttrs.LeaderLines)
        if leader_lines is not None:
            lhs.set_property(DmlChartDataLabelAttrs.LeaderLines, leader_lines.clone())

        extensions = self.get_direct_property(DmlChartDataLabelAttrs.Extensions)
        if extensions is not None:
            lhs.set_property(
                DmlChartDataLabelAttrs.Extensions,
                DmlExtensionListSource.clone_extensions(extensions),
            )

        return lhs

    def collapse_parent_properties(self, attributes: list[DmlChartDataLabelAttrs]) -> None:
        for attribute in attributes:
            value = self.get_direct_property(attribute)
            if value is not None:
                parent_value = self.__property_bag.parent_bag_provider.parent_bag.get_property(int(attribute))
                if parent_value is not None and parent_value == value:
                    self.__property_bag.remove(int(attribute))

    @property
    def count(self) -> int:
        return self.__property_bag.count

    def create_extension_property_bag_if_none(self) -> None:
        if self.__property_bag.extension_properties is not None:
            return

        extensions = self.get_or_create_extensions()

        extension = DmlExtension(DataLabels, None)
        extensions[DataLabels] = extension
        extension.data_label_pr = DmlChartDataLabelPr()
        self.__property_bag.extension_properties = extension.data_label_pr._DmlChartDataLabelPr__property_bag

    def expand_parent_properties(self, attributes: list[DmlChartDataLabelAttrs]) -> None:
        for attribute in attributes:
            if self.get_direct_property(attribute) is None:
                self.set_property(attribute, self.get_property(attribute))

    @staticmethod
    def get_chart_ex_defaults() -> DmlChartDataLabelPr:
        defaults = DmlChartDataLabelPr.get_defaults()
        defaults.set_property(DmlChartDataLabelAttrs.ShowVal, True)
        return defaults

    @overload
    @staticmethod
    def get_defaults(doc: DocumentBase, isChartEx: bool, /) -> DmlChartDataLabelPr: ...
    @overload
    @staticmethod
    def get_defaults() -> DmlChartDataLabelPr: ...
    @staticmethod
    def get_defaults(doc: DocumentBase = ..., isChartEx: bool = ..., /) -> DmlChartDataLabelPr:
        if doc is ... and isChartEx is ...:
            defaults = DmlChartDataLabelPr()
            defaults.set_property(DmlChartDataLabelAttrs.Delete, False)
            defaults.set_property(DmlChartDataLabelAttrs.DLblPos, DmlChartDataLabelPr.DefaultPosition)
            defaults.set_property(DmlChartDataLabelAttrs.Idx, 0)
            defaults.set_property(DmlChartDataLabelAttrs.Layout, None)
            defaults.set_property(DmlChartDataLabelAttrs.NumFmt, None)
            defaults.set_property(DmlChartDataLabelAttrs.Separator, ",")
            defaults.set_property(DmlChartDataLabelAttrs.ShowBubbleSize, False)
            defaults.set_property(DmlChartDataLabelAttrs.ShowCatName, False)
            defaults.set_property(DmlChartDataLabelAttrs.ShowLegendKey, False)
            defaults.set_property(DmlChartDataLabelAttrs.ShowPercent, False)
            defaults.set_property(DmlChartDataLabelAttrs.ShowSerName, False)
            defaults.set_property(DmlChartDataLabelAttrs.ShowVal, False)
            defaults.set_property(DmlChartDataLabelAttrs.ShowLeaderLines, False)
            defaults.set_property(DmlChartDataLabelAttrs.ShowDataLabelsRange, False)
            defaults.set_property(DmlChartDataLabelAttrs.SpPr, None)
            defaults.set_property(DmlChartDataLabelAttrs.Tx, None)
            defaults.set_property(DmlChartDataLabelAttrs.TxPr, None)
            defaults.set_property(DmlChartDataLabelAttrs.LeaderLines, None)
            defaults.set_property(DmlChartDataLabelAttrs.XForSave, False)
            defaults.set_property(DmlChartDataLabelAttrs.Extensions, None)
            return defaults

        if isChartEx:
            return DmlChartDataLabelPr.__chart_ex_defaults

        # WORDSNET-20873 The defaults depend on the document version (7.2.2.2 AppVersion (Application Version)).
        # The version in CompatibilityOptions does not affect the defaults.
        if is_ms_word_2007_or_lower(doc):
            return DmlChartDataLabelPr.__defaults
        return DmlChartDataLabelPr.__defaults_after_2007

    @staticmethod
    def get_defaults_after_2007() -> DmlChartDataLabelPr:
        defaults = DmlChartDataLabelPr.get_defaults()
        defaults.set_property(DmlChartDataLabelAttrs.ShowBubbleSize, True)
        defaults.set_property(DmlChartDataLabelAttrs.ShowCatName, True)
        defaults.set_property(DmlChartDataLabelAttrs.ShowLegendKey, True)
        defaults.set_property(DmlChartDataLabelAttrs.ShowPercent, True)
        defaults.set_property(DmlChartDataLabelAttrs.ShowSerName, True)
        defaults.set_property(DmlChartDataLabelAttrs.ShowVal, True)
        return defaults

    def get_direct_property(self, attr: DmlChartDataLabelAttrs) -> object:
        return self.__property_bag.get_direct_property(int(attr))

    def get_or_create_extensions(self) -> StringToObjDictionary[DmlExtension]:
        extensions = self.get_direct_property(DmlChartDataLabelAttrs.Extensions)
        if extensions is None:
            extensions = StringToObjDictionary()
            self.__property_bag.set_property(int(DmlChartDataLabelAttrs.Extensions), extensions)
        return extensions

    def get_property(self, attr: DmlChartDataLabelAttrs) -> object:
        return self.__property_bag.get_property(int(attr))

    def get_separator(self, isPieChart: bool) -> str:
        # WORDSNET-12467 According to specification there is an exception, when in pie chart
        # category name and percentage value are displayed, new line is used as default separator,
        # in all other cases coma is used.
        # WORDSNET-16520 If a pie chart is used, and a separator is directly specified, the specified separator
        # must be used. The separator can be specified in the dLbls element or directly in the data label.
        if (isPieChart
                and self.show_category_and_percentage_only
                and not self.is_property_specified(DmlChartDataLabelAttrs.Separator)
                and not self.is_parent_property_specified(DmlChartDataLabelAttrs.Separator)):
            return CrLf

        return self.get_property(DmlChartDataLabelAttrs.Separator)

    def is_parent_property_specified(self, attr: DmlChartDataLabelAttrs) -> bool:
        if self.__property_bag.parent_bag_provider is None:
            return False

        if self.is_property_specified(attr):
            return True

        return self.__property_bag.parent_bag_provider.parent_bag.is_property_specified(int(attr))

    def is_property_specified(self, attr: DmlChartDataLabelAttrs) -> bool:
        return self.__property_bag.is_property_specified(int(attr))

    def remove_extension_property(self, attr: DmlChartDataLabelAttrs) -> None:
        if self.__property_bag.extension_properties is not None:
            self.__property_bag.extension_properties.remove(int(attr))

    def remove_property(self, attr: DmlChartDataLabelAttrs) -> None:
        self.__property_bag.remove(int(attr))

    def set_property(self, attr: DmlChartDataLabelAttrs, value: object) -> None:
        self.__property_bag.set_property(int(attr), value)

        # Set extension properties.
        if attr == DmlChartDataLabelAttrs.Extensions and value is not None:
            extension = value[DataLabels]
            if extension is not None and extension.data_label_pr is not None:
                self.__property_bag.extension_properties = extension.data_label_pr._DmlChartDataLabelPr__property_bag

    def set_property_if_not_defined(self, attribute: DmlChartDataLabelAttrs, value: object) -> None:
        if not self.__property_bag.is_property_specified(int(attribute)):
            self.set_property(attribute, value)

    @property
    def show_category_and_percentage_only(self) -> bool:
        return (
            bool(self.get_property(DmlChartDataLabelAttrs.ShowCatName))
            and bool(self.get_property(DmlChartDataLabelAttrs.ShowPercent))
            and not bool(self.get_property(DmlChartDataLabelAttrs.ShowBubbleSize))
            and not bool(self.get_property(DmlChartDataLabelAttrs.ShowSerName))
            and not bool(self.get_property(DmlChartDataLabelAttrs.ShowVal))
        )


DmlChartDataLabelPr._static_init()
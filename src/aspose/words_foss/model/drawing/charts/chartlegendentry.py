from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.charts.core.ichartitemtextproperties import IChartItemTextProperties
from aspose.words_foss.model.drawing.core.dml.idmlextensionlistsource import IDmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.drawing.charts.core.chartitemdmlrunpropertiessource import ChartItemDmlRunPropertiesSource
    from aspose.words_foss.model.drawing.charts.core.dmlchartformat import DmlChartFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.text.font import Font
else:
    ChartItemDmlRunPropertiesSource = _lazy_import(globals(), 'ChartItemDmlRunPropertiesSource', 'aspose.words_foss.model.drawing.charts.core.chartitemdmlrunpropertiessource', 'ChartItemDmlRunPropertiesSource')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')


class ChartLegendEntry(IDmlExtensionListSource, IChartItemTextProperties):
    def __init__(self) -> None:
        self.__is_hidden: bool = False
        self.__index: int = 0
        self.__tx_pr: DmlChartTxPr = None
        self.__font: Font = None
        self.__extensions: StringToObjDictionary[DmlExtension] = None
        self.__chart_format: DmlChartFormat = None

    def clone(self) -> ChartLegendEntry:
        lhs = copy.copy(self)
        if self.__tx_pr is not None:
            lhs.__tx_pr = self.__tx_pr.clone()

        if self.__extensions is not None:
            lhs.__extensions = DmlExtensionListSource.clone_extensions(self.__extensions)

        lhs.__font = None

        return lhs

    @property
    def collection_tx_pr(self) -> DmlChartTxPr:
        return self.__chart_format.legend.tx_pr

    @property
    def extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.__extensions

    @extensions.setter
    def extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.__extensions = value

    def fetch_special_default_run_property_value(self, key: int) -> object:
        return None  # No special default values.

    @property
    def font(self) -> Font:
        if self.__font is None:
            run_attr_source = ChartItemDmlRunPropertiesSource(self, self.__chart_format.dml_chart_space)
            self.__font = Font.make_font(run_attr_source, self.__chart_format.document)

        return self.__font

    def generate_item_text(self) -> str:
        return None  # Not used for a legend entry.

    def get_relative_property_value(self, key: int, value: object) -> object:
        return value

    @property
    def has_non_default_formatting(self) -> bool:
        return (
            self.is_hidden
            or (self.__tx_pr is not None and not self.__tx_pr.is_empty)
            or (self.__extensions is not None and self.__extensions.count > 0)
        )

    @property
    def index(self) -> int:
        return self.__index

    @index.setter
    def index(self, value: int) -> None:
        self.__index = value

    @property
    def is_hidden(self) -> bool:
        return self.__is_hidden

    @is_hidden.setter
    def is_hidden(self, value: bool) -> None:
        self.__is_hidden = value

    @property
    def item_sp_pr(self) -> DmlChartSpPr:
        return None

    @property
    def item_tx(self) -> DmlChartTx:
        return None

    @property
    def item_tx_pr(self) -> DmlChartTxPr:
        return self.tx_pr

    @item_tx_pr.setter
    def item_tx_pr(self, value: DmlChartTxPr) -> None:
        self.__tx_pr = value

    def set_parent_dml_chart_format(self, chartFormat: DmlChartFormat) -> None:
        self.__chart_format = chartFormat

    @property
    def tx_pr(self) -> DmlChartTxPr:
        if self.__tx_pr is None:
            self.__tx_pr = DmlChartTxPr()

        return self.__tx_pr
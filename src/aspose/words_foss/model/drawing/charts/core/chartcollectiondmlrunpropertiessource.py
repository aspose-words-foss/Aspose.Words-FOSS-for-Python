from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.chartdmlrunpropertiessourcebase import ChartDmlRunPropertiesSourceBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.drawing.charts.core.dmlrunpropertiesenumerable import DmlRunPropertiesEnumerable
    from aspose.words_foss.model.drawing.core.dml.text import runprconverter
else:
    DmlRunPropertiesEnumerable = _lazy_import(globals(), 'DmlRunPropertiesEnumerable', 'aspose.words_foss.model.drawing.charts.core.dmlrunpropertiesenumerable', 'DmlRunPropertiesEnumerable')
    runprconverter = _lazy_import(globals(), 'runprconverter', 'aspose.words_foss.model.drawing.core.dml.text', 'runprconverter')


class ChartCollectionDmlRunPropertiesSource(ChartDmlRunPropertiesSourceBase):
    def __init__(self, txPr: DmlChartTxPr, chartSpace: DmlChartSpace) -> None:
        super().__init__(chartSpace)
        self.__tx_pr: DmlChartTxPr = txPr

    def ensure_general_run_properties_exist(self, toSetProperty: bool) -> None:
        self.__tx_pr.ensure_paragraph_exists()

    def fetch_inherited_run_property_value(self, key: int) -> object:
        if self.is_chart_ex:
            # Get the value from the parent paragraph.
            # For pre-Word 2016 charts, GetDirectRunAttr uses default run properties of the parent paragraph
            # itself to get the value. So it's omitted for pre-Word 2016 charts.
            if runprconverter.is_property_specified(self.__tx_pr.run_pr, key):
                return self.get_value_from_parent_run_properties(key, self.__tx_pr.run_pr)
        else:
            # Get the value from the chart space. A chart space is not used in Word 2016 charts.
            if runprconverter.is_property_specified(self.chart_space_tx_pr.run_pr, key):
                return self.get_value_from_parent_run_properties(key, self.chart_space_tx_pr.run_pr)

        return None

    @property
    def general_run_properties(self) -> DmlRunProperties:
        # In Word 2016 charts, text properties are taken from paragraph break properties, but from paragraph
        # default run properties in the older chart types.
        return self.__tx_pr.first_paragraph.end_paragraph_run_properties if self.is_chart_ex else self.__tx_pr.run_pr

    def get_paragraph_enumerable(self) -> list[DmlParagraph]:
        return self.__tx_pr.paragraphs

    def get_run_properties_enumerable(self) -> list[DmlRunProperties]:
        # Text properties of Word 2016 chart collection are located in paragraph break properties: enumerate them too.
        return DmlRunPropertiesEnumerable(self.__tx_pr.paragraphs, self.is_chart_ex)
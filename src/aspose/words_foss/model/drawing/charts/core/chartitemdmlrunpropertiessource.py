from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.chartdmlrunpropertiessourcebase import ChartDmlRunPropertiesSourceBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.core.dml.text.dmlrun import DmlRun
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.drawing.charts.core.dmlrunpropertiesenumerable import DmlRunPropertiesEnumerable
    from aspose.words_foss.model.drawing.charts.core.ichartitemtextproperties import IChartItemTextProperties
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.core.dml.text.runprconverter import is_property_specified
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')
    DmlParagraph = _lazy_import(globals(), 'DmlParagraph', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraph', 'DmlParagraph')
    DmlRun = _lazy_import(globals(), 'DmlRun', 'aspose.words_foss.model.drawing.core.dml.text.dmlrun', 'DmlRun')
    DmlRunPropertiesEnumerable = _lazy_import(globals(), 'DmlRunPropertiesEnumerable', 'aspose.words_foss.model.drawing.charts.core.dmlrunpropertiesenumerable', 'DmlRunPropertiesEnumerable')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    is_property_specified = _lazy_import(globals(), 'is_property_specified', 'aspose.words_foss.model.drawing.core.dml.text.runprconverter', 'is_property_specified')


class ChartItemDmlRunPropertiesSource(ChartDmlRunPropertiesSourceBase):
    def __init__(self, chartItemTextProperties: IChartItemTextProperties, chartSpace: DmlChartSpace) -> None:
        super().__init__(chartSpace)
        self.__chart_item_text_properties: IChartItemTextProperties = chartItemTextProperties

    @property
    def are_item_tx_run_properties_used(self) -> bool:
        return (self.item_tx is not None) and (self.item_tx.rich_text is not None)

    def clear_all_run_properties(self) -> None:
        # IRunAttrSource.ClearRunAttrs/Font.ClearFormatting must make the run properties have default values,
        # that is, values defined in the parent collection.
        super().clear_all_run_properties()

        # Don't do anything else for a single (non-collection) item.
        if self.collection_tx_pr is None:
            return

        # Clear the flag indicating that run properties of the paragraphs are not empty.
        for paragraph in self.get_paragraph_enumerable():
            paragraph.properties.has_default_run_properties = False

        # For pre-Word 2016 charts, if ItemTxPr has no non-run properties defined, we can just clear it so that
        # CollectionTxPr will be used. But if ItemTxPr, for example, contains some paragraph properties or ItemSpPr
        # exists, we have to copy run properties from CollectionTxPr to ItemTxPr because MS Word doesn't look into
        # CollectionTxPr at this case.
        if self.has_item_tx_pr_or_sp_pr and not self.is_chart_ex:
            self.ensure_general_run_properties_exist(False)

            for run_properties in self.get_run_properties_enumerable():
                self.collection_tx_pr.run_pr.copy_to(run_properties)

            for paragraph in self.get_paragraph_enumerable():
                paragraph.properties.has_default_run_properties = True

    @property
    def collection_tx_pr(self) -> DmlChartTxPr:
        return self.__chart_item_text_properties.collection_tx_pr

    def ensure_general_run_properties_exist(self, toSetProperty: bool) -> None:
        if self.are_item_tx_run_properties_used:
            return

        if self.is_chart_ex:
            if self.item_tx_pr is None:
                self.item_tx_pr = DmlChartTxPr()

            self.item_tx_pr.ensure_paragraph_exists()

            if len(self.item_tx_pr.first_paragraph.elements) > 0:
                return

            # Let's generate TxPr in the similar way as MS Word does.
            if self.collection_tx_pr is not None:
                paragraph = self.collection_tx_pr.first_paragraph
            else:
                paragraph = self.item_tx_pr.first_paragraph

            run_properties = paragraph.end_paragraph_run_properties.clone()
            run = DmlRun(run_properties)
            run.text = self.__chart_item_text_properties.generate_item_text()

            self.item_tx_pr.first_paragraph.add_element(run)
        else:
            if (self.item_tx_pr is None) or (
                self.item_tx_pr.is_empty
                and (self.collection_tx_pr is not None)
                and not self.collection_tx_pr.is_empty
            ):
                # Since ItemTxPr is empty, need to clone the parent properties, which are defaults for items:
                # when ItemTxPr is not empty, CollectionTxPr is not used by MS Word to resolve a property value.
                if self.collection_tx_pr is not None:
                    self.item_tx_pr = self.collection_tx_pr.clone()
                else:
                    self.item_tx_pr = DmlChartTxPr()

            if toSetProperty:
                self.item_tx_pr.ensure_paragraph_exists()

    def fetch_default_run_property_value(self, key: int) -> object:
        # If ItemTx is not null, has no property value and has no default run properties ('defRPr' does not exist),
        # if ItemTxPr is non-empty or ItemSpPr exists, they aren't used, and neither CollectionTxPr nor ChartSpaceTxPr
        # is used to resolve property value, but "strange" default values are used.
        if (self.are_item_tx_run_properties_used
                and ((len(self.item_tx.rich_text.paragraphs) == 0)
                     or not self.item_tx.rich_text.paragraphs[0].properties.has_default_run_properties)
                and self.has_item_tx_pr_or_sp_pr):
            return self.fetch_default_tx_run_property_value(key)

        value = self.__chart_item_text_properties.fetch_special_default_run_property_value(key)
        if value is not None:
            return value

        return super().fetch_default_run_property_value(key)

    @staticmethod
    def fetch_default_tx_run_property_value(key: int) -> object:
        if key == fontattr.NameAscii:
            return ComplexFontName.from_name("Arial")
        if key == fontattr.Size:
            return convertutilcore.point_to_half_point(18)
        return RunPr.fetch_default_attr(key)

    def fetch_inherited_run_property_value(self, key: int) -> object:
        # If ItemTx is not null and has no a property value, if ItemTxPr or ItemSpPr exists, they are not used,
        # and neither CollectionTxPr nor ChartSpaceTxPr is used to resolve property value (it seems this is a
        # bug of MS Word).
        if self.are_item_tx_run_properties_used and self.has_item_tx_pr_or_sp_pr:
            run_properties = self.item_tx.first_paragraph.properties.default_run_properties
            if run_properties is None:
                return None

            if is_property_specified(run_properties, key):
                return self.get_property_value(key, run_properties)
            return None

        parent_properties = None

        # Get value from parent paragraph in Word 2016 chart.
        if self.is_chart_ex and (self.item_tx_pr is not None) and is_property_specified(self.item_tx_pr.run_pr, key):
            parent_properties = self.item_tx_pr.run_pr

        # Get value from the parent collection. In pre-Word 2016 charts, if ItemTxPr is non empty or ItemSpPr
        # exists, CollectionTxPr is not used to get property value (MS Word behaviour).
        if ((parent_properties is None)
                and (self.collection_tx_pr is not None)
                and ((not self.has_item_tx_pr_or_sp_pr) or self.is_chart_ex)):
            # EndParagraphRunProperties has priority over DefaultRunPr in Word 2016 charts.
            paragraph_end_properties = self.collection_tx_pr.first_paragraph.end_paragraph_run_properties
            if self.is_chart_ex and is_property_specified(paragraph_end_properties, key):
                parent_properties = paragraph_end_properties
            elif is_property_specified(self.collection_tx_pr.run_pr, key):
                parent_properties = self.collection_tx_pr.run_pr

        # Get value from the chart space. MS Word doesn't get a value from a chart space in Word 2016 charts.
        if ((parent_properties is None)
                and (not self.is_chart_ex)
                and is_property_specified(self.chart_space_tx_pr.run_pr, key)):
            parent_properties = self.chart_space_tx_pr.run_pr

        if parent_properties is not None:
            value = self.get_value_from_parent_run_properties(key, parent_properties)
            return self.__chart_item_text_properties.get_relative_property_value(key, value)

        return None

    @property
    def general_run_properties(self) -> DmlRunProperties:
        # In Word 2016 chart, the first (single) run of a ItemTxPr paragraph is used to get the general run
        # properties.
        # In pre-Word 2016 chart, if ItemTx is defined, its first field or run is used as a general run
        # properties source. If ItemTx is null, ItemTxPr is used, which contains a single empty paragraph;
        # the general run properties are the default run properties of that paragraph.
        if (self.item_tx is None) or (self.item_tx.rich_text is None):
            if self.item_tx_pr is None:
                return None
            first_paragraph = self.item_tx_pr.first_paragraph
        else:
            if self.item_tx.first_paragraph is None:
                self.item_tx.rich_text.paragraphs.append(DmlParagraph())
            first_paragraph = self.item_tx.first_paragraph

        if first_paragraph.first_element is not None:
            return first_paragraph.first_element.run_properties
        return first_paragraph.properties.default_run_properties

    def get_paragraph_enumerable(self) -> list[DmlParagraph]:
        paragraphs = self.get_paragraphs()
        return paragraphs if paragraphs is not None else []

    def get_paragraphs(self) -> list[DmlParagraph]:
        if self.are_item_tx_run_properties_used:
            return self.item_tx.rich_text.paragraphs
        return self.item_tx_pr.paragraphs if self.item_tx_pr is not None else None

    def get_run_properties_enumerable(self) -> list[DmlRunProperties]:
        return DmlRunPropertiesEnumerable(self.get_paragraphs(), self.is_chart_ex)

    @property
    def has_item_tx_pr_or_sp_pr(self) -> bool:
        return ((self.item_tx_pr is not None) and not self.item_tx_pr.is_empty) or (self.item_sp_pr is not None)

    @property
    def item_sp_pr(self) -> DmlChartSpPr:
        return self.__chart_item_text_properties.item_sp_pr

    @property
    def item_tx(self) -> DmlChartTx:
        return self.__chart_item_text_properties.item_tx

    @property
    def item_tx_pr(self) -> DmlChartTxPr:
        return self.__chart_item_text_properties.item_tx_pr

    @item_tx_pr.setter
    def item_tx_pr(self, value: DmlChartTxPr) -> None:
        self.__chart_item_text_properties.item_tx_pr = value
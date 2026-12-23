from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartformula import DmlChartFormula
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxtype import DmlChartTxType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalueref import DmlChartValueRef
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbody import DmlTextBody
    from dotnet.encoding import StringBuilder
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DmlChartTxType = _lazy_import(globals(), 'DmlChartTxType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxtype', 'DmlChartTxType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class DmlChartTx(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__tx_type: DmlChartTxType = DmlChartTxType.SeriesText
        self.__str_ref: DmlChartValueRef = None
        self.__plain_text: str = None
        self.__source_plain_text: str = None
        self.__rich_text: DmlTextBody = None
        self.__formula: DmlChartFormula = None

    def clone(self) -> DmlChartTx:
        lhs: DmlChartTx = copy.copy(self)
        if self.__str_ref is not None:
            lhs.__str_ref = self.__str_ref.clone()

        if self.__rich_text is not None:
            lhs.__rich_text = self.__rich_text.clone()

        if self.__formula is not None:
            lhs.__formula = self.__formula.clone()

        lhs.extensions = self.clone_extensions()

        return lhs

    @property
    def first_paragraph(self) -> DmlParagraph:
        # WORDSNET-21691, WORDSNET-21478 Check the number of paragraphs before taking the first one.
        if (self.rich_text is not None) and (len(self.rich_text.paragraphs) > 0) and (self.rich_text.paragraphs[0] is not None):
            return self.rich_text.paragraphs[0]

        return None

    @property
    def formula(self) -> DmlChartFormula:
        return self.__formula

    @formula.setter
    def formula(self, value: DmlChartFormula) -> None:
        self.__formula = value
        # If formula is set consider tx as text data reference.
        if self.__formula is not None:
            self.__tx_type = DmlChartTxType.TextData

    def get_first_paragraph_font_size_in_emu(self) -> float:
        font_size_in_emu = float("nan")

        first = self.first_paragraph
        if (first is not None) and first.properties.has_default_run_properties:
            font_size_in_emu = float(first.properties.default_run_properties.font_size.value_in_emus)

        return font_size_in_emu

    def get_text(self) -> str:
        if self.rich_text is not None:
            reach_str_builder = StringBuilder()

            for paragraph in self.rich_text.paragraphs:
                reach_str_builder.append(paragraph.get_run_text())

            return reach_str_builder.to_string()
        else:
            return self.plain_text

    @property
    def has_default_run_pr(self) -> bool:
        first = self.first_paragraph
        return (first is not None) and first.properties.has_default_run_properties

    @property
    def plain_text(self) -> str:
        if not stringutil.has_chars(self.__plain_text) and self.__str_ref is not None:
            # It seems when there is string ref, plain text must return concatenated string of all points,
            # instead of the first one only.
            builder = StringBuilder()
            for i in range(self.__str_ref.values.value_count):
                value = self.__str_ref.values[i]
                if value is not None:
                    builder.append(value.string_value)
                    builder.append(" ")

            # Trim redundant whitespace at the end.
            self.__plain_text = builder.to_string().strip()

        return self.__plain_text

    @plain_text.setter
    def plain_text(self, value: str) -> None:
        # If plain text property is set consider tx as series text.
        self.__tx_type = DmlChartTxType.SeriesText
        self.__source_plain_text = value
        self.__plain_text = value
        self.__str_ref = None

    @property
    def rich_text(self) -> DmlTextBody:
        return self.__rich_text

    @rich_text.setter
    def rich_text(self, value: DmlTextBody) -> None:
        # If reach text property is set consider tx as chart text.
        self.__tx_type = DmlChartTxType.ChartText
        self.__rich_text = value

    @property
    def source_plain_text(self) -> str:
        return self.__source_plain_text

    @property
    def str_ref(self) -> DmlChartValueRef:
        return self.__str_ref

    @str_ref.setter
    def str_ref(self, value: DmlChartValueRef) -> None:
        self.__str_ref = value

    @property
    def tx_type(self) -> DmlChartTxType:
        return self.__tx_type
from __future__ import annotations
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumformat import DmlChartNumFormat
    from aspose.words_foss.model.drawing.charts.core.inumberformatprovider import INumberFormatProvider
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DmlChartNumFormat = _lazy_import(globals(), 'DmlChartNumFormat', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumformat', 'DmlChartNumFormat')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class ChartNumberFormat:
    GeneralFormatCode: str = "General"
    DefaultDateFormatCode: str = "m/d/yyyy"
    DefaultTimeFormatCode: str = "h:mm"

    def __init__(self, numFmtProvider: INumberFormatProvider, chart: "DmlChart") -> None:
        self.__num_fmt_provider: INumberFormatProvider = numFmtProvider
        self.__chart: "DmlChart" = chart

    @property
    def format_code(self) -> str:
        nf = self.num_fmt
        return nf.source_format_code if nf is not None else ""

    @format_code.setter
    def format_code(self, value: str) -> None:
        self.unlink_from_parent()

        # Mimic MSW behavior and set NumberFormatIsLinkedToSource = false when any custom number format is set.
        self.is_linked_to_source = False

        if stringutil.has_chars(value):
            self.num_fmt.format_code = value
        else:
            self.num_fmt.format_code = ChartNumberFormat.GeneralFormatCode
            self.warn(WarningType.Hint, "An empty string is incorrect NumberFormat, changed to General.")

    @property
    def is_linked_to_source(self) -> bool:
        return self.linked_to_source()

    @is_linked_to_source.setter
    def is_linked_to_source(self, value: bool) -> None:
        if self.linked_to_source() == value:
            return

        self.unlink_from_parent()

        if self.num_fmt is None:
            self.num_fmt = DmlChartNumFormat()

        self.num_fmt.source_linked = value
        self.num_fmt.format_code = "" if value else ChartNumberFormat.GeneralFormatCode

    def linked_to_source(self) -> bool:
        nf = self.num_fmt
        return (nf is None) or nf.source_linked

    @property
    def num_fmt(self) -> DmlChartNumFormat:
        return self.__num_fmt_provider.num_fmt_i_number_format_provider

    @num_fmt.setter
    def num_fmt(self, value: DmlChartNumFormat) -> None:
        self.__num_fmt_provider.num_fmt_i_number_format_provider = value

    def unlink_from_parent(self) -> None:
        if self.__num_fmt_provider.is_inherited:
            self.num_fmt = DmlChartNumFormat()

    def warn(self, warningType: WarningType, message: str) -> None:
        if self.__chart is not None:
            self.__chart.warn(warningType, message)


from inspect import getattr_static as _static

ChartNumberFormat.__init__ = _api.keywords(_static(ChartNumberFormat, '__init__'), False, [['numFmtProvider', 'chart']])

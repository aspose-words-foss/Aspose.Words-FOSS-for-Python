from __future__ import annotations
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
    from aspose.words_foss.model.drawing.charts.core.dmlcharttitle import DmlChartTitle
    from aspose.words_foss.model.drawing.charts.core import dmlchartutil
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.drawing.charts.core.idmlcharttitleholder import IDmlChartTitleHolder
    from aspose.words_foss.model.drawing.shapetextorientation import ShapeTextOrientation
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DmlChartTitle = _lazy_import(globals(), 'DmlChartTitle', 'aspose.words_foss.model.drawing.charts.core.dmlcharttitle', 'DmlChartTitle')
    dmlchartutil = _lazy_import(globals(), 'dmlchartutil', 'aspose.words_foss.model.drawing.charts.core', 'dmlchartutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class ChartAxisTitle:
    def __init__(self, chartTitleHolder: IDmlChartTitleHolder) -> None:
        self.__title_holder: IDmlChartTitleHolder = chartTitleHolder

    @property
    def dml_title(self) -> DmlChartTitle:
        if self.__title_holder.dc_title is None:
            self.__title_holder.dc_title = DmlChartTitle(self.__title_holder)
            # The title is hidden by default.
            self.show = False
        return self.__title_holder.dc_title

    @property
    def font(self) -> Font:
        return self.dml_title.font

    @property
    def format(self) -> ChartFormat:
        return self.dml_title.format

    @property
    def is_chart_ex(self) -> bool:
        return self.__title_holder.chart_space.is_chart_ex

    @property
    def orientation(self) -> ShapeTextOrientation:
        return self.dml_title.orientation

    @orientation.setter
    def orientation(self, value: ShapeTextOrientation) -> None:
        if self.is_chart_ex:
            raise InvalidOperationException(dmlchartutil.ChartExUnsupportedProperty)

        self.dml_title.orientation = value

    @property
    def overlay(self) -> bool:
        return self.dml_title.overlay

    @overlay.setter
    def overlay(self, value: bool) -> None:
        self.dml_title.overlay = value

    @property
    def rotation(self) -> int:
        return self.dml_title.rotation

    @rotation.setter
    def rotation(self, value: int) -> None:
        if self.is_chart_ex:
            raise InvalidOperationException(dmlchartutil.ChartExUnsupportedProperty)

        argumentutil.check_range_inclusive(value, -180, 180, "value")
        self.dml_title.rotation = value

    @property
    def show(self) -> bool:
        return not self.__title_holder.title_deleted

    @show.setter
    def show(self, value: bool) -> None:
        if self.show == value:
            return

        # It is needed to create a title instance when showing the title, otherwise it will become invisible when
        # calling DmlTitle.get.
        if value and (self.__title_holder.dc_title is None):
            self.__title_holder.dc_title = DmlChartTitle(self.__title_holder)

        # Sets default text format for the showing title.
        if value:
            self.dml_title.ensure_initialized()

        self.__title_holder.title_deleted = not value

    @property
    def text(self) -> str:
        return self.dml_title.text

    @text.setter
    def text(self, value: str) -> None:
        self.dml_title.text = value


from inspect import getattr_static as _static

ChartAxisTitle.__init__ = _api.keywords(_static(ChartAxisTitle, '__init__'), False, [['chartTitleHolder']])

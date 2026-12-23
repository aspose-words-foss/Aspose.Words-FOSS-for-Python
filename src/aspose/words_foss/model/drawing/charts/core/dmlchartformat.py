from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from aspose.words_foss.model.drawing.charts.core.idmlcharttitleholder import IDmlChartTitleHolder
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core import defaultcharttitles
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem import DmlChartStyleItem
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsurface import DmlChartSurface
    from aspose.words_foss.model.drawing.charts.core.dmlcharttitle import DmlChartTitle
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartview3d import DmlChartView3D
    from aspose.words_foss.model.drawing.charts.core.simpletypes.displayblanksas import DisplayBlanksAs
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.charts.core.simpletypes.titleposition import TitlePosition
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    defaultcharttitles = _lazy_import(globals(), 'defaultcharttitles', 'aspose.words_foss.model.drawing.charts.core', 'defaultcharttitles')
    DmlChartStyleItem = _lazy_import(globals(), 'DmlChartStyleItem', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem', 'DmlChartStyleItem')
    DmlChartTitle = _lazy_import(globals(), 'DmlChartTitle', 'aspose.words_foss.model.drawing.charts.core.dmlcharttitle', 'DmlChartTitle')
    DisplayBlanksAs = _lazy_import(globals(), 'DisplayBlanksAs', 'aspose.words_foss.model.drawing.charts.core.simpletypes.displayblanksas', 'DisplayBlanksAs')
    TitlePosition = _lazy_import(globals(), 'TitlePosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.titleposition', 'TitlePosition')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')


class DmlChartFormat(DmlExtensionListSource, IDmlChartTitleHolder):
    def __init__(self) -> None:
        super().__init__()
        self.__auto_title_deleted: bool = False
        self.__back_wall: DmlChartSurface = None
        self.__disp_blanks_as: DisplayBlanksAs = DisplayBlanksAs.Zero
        self.__floor: DmlChartSurface = None
        self.__legend: 'ChartLegend' = None
        self.__pivot_fmts: 'DmlChartPivotFormats' = None
        self.__plot_area: 'DmlChartPlotArea' = None
        self.__plot_vis_only: bool = False
        self.__show_d_lbls_over_max: bool = False
        self.__side_wall: DmlChartSurface = None
        self.__title: DmlChartTitle = None
        self.__view_3_d: DmlChartView3D = None
        self.__chart_space: DmlChartSpace = None

    @property
    def auto_title_deleted(self) -> bool:
        return self.__auto_title_deleted

    @auto_title_deleted.setter
    def auto_title_deleted(self, value: bool) -> None:
        self.__auto_title_deleted = value

    @property
    def back_wall(self) -> DmlChartSurface:
        return self.__back_wall

    @back_wall.setter
    def back_wall(self, value: DmlChartSurface) -> None:
        self.__back_wall = value

    @property
    def chart_space(self) -> DmlChartSpace:
        return self.__chart_space

    def clone(self) -> DmlChartFormat:
        lhs = copy.copy(self)
        if self.__title is not None:
            lhs.__title = self.__title.clone()
            lhs.__title.set_title_holder(lhs)
        if self.__back_wall is not None:
            lhs.__back_wall = self.__back_wall.clone()
        if self.__floor is not None:
            lhs.__floor = self.__floor.clone()
        if self.__side_wall is not None:
            lhs.__side_wall = self.__side_wall.clone()
        if self.__legend is not None:
            lhs.__legend = self.__legend.clone(lhs)
        if self.__pivot_fmts is not None:
            lhs.__pivot_fmts = self.__pivot_fmts.clone()
        if self.__plot_area is not None:
            cloned = self.__plot_area.clone()
            cloned.set_chart_format(lhs)
            lhs.__plot_area = cloned
        if self.__view_3_d is not None:
            lhs.__view_3_d = self.__view_3_d.clone()
        lhs.extensions = self.clone_extensions()
        return lhs

    @property
    def dc_title(self) -> DmlChartTitle:
        return self.__title

    @dc_title.setter
    def dc_title(self, value: DmlChartTitle) -> None:
        self.__title = value

    @property
    def default_displayed_font_size(self) -> float:
        return 14.0

    @property
    def default_font_size(self) -> float:
        return 14.0 if self.__chart_space.is_chart_ex else 18.0

    @property
    def default_title_text(self) -> str:
        return defaultcharttitles.get_title()

    @property
    def disp_blanks_as(self) -> DisplayBlanksAs:
        return self.__disp_blanks_as

    @disp_blanks_as.setter
    def disp_blanks_as(self, value: DisplayBlanksAs) -> None:
        self.__disp_blanks_as = value

    @property
    def dml_chart_space(self) -> DmlChartSpace:
        return self.__chart_space

    @property
    def document(self) -> DocumentBase:
        return self.__chart_space.dml.document

    @property
    def floor(self) -> DmlChartSurface:
        return self.__floor

    @floor.setter
    def floor(self, value: DmlChartSurface) -> None:
        self.__floor = value

    def get_relative_font_size(self, chartFontSize: int) -> int:
        value = round(chartFontSize * 1.2)
        if value > 2147483647:
            return 2147483647
        if value < -2147483648:
            return -2147483648
        return value

    @property
    def is_visible(self) -> bool:
        return (not self.auto_title_deleted) and (self.dc_title is not None)

    @property
    def legend(self) -> 'ChartLegend':
        return self.__legend

    @legend.setter
    def legend(self, value: 'ChartLegend') -> None:
        self.__legend = value

    @property
    def pivot_fmts(self) -> 'DmlChartPivotFormats':
        return self.__pivot_fmts

    @pivot_fmts.setter
    def pivot_fmts(self, value: 'DmlChartPivotFormats') -> None:
        self.__pivot_fmts = value

    @property
    def plot_area(self) -> 'DmlChartPlotArea':
        return self.__plot_area

    @plot_area.setter
    def plot_area(self, value: 'DmlChartPlotArea') -> None:
        self.__plot_area = value

    @property
    def plot_vis_only(self) -> bool:
        return self.__plot_vis_only

    @plot_vis_only.setter
    def plot_vis_only(self, value: bool) -> None:
        self.__plot_vis_only = value

    def set_chart_space(self, chartSpace: DmlChartSpace) -> None:
        self.__chart_space = chartSpace

    @property
    def show_d_lbls_over_max(self) -> bool:
        return self.__show_d_lbls_over_max

    @show_d_lbls_over_max.setter
    def show_d_lbls_over_max(self, value: bool) -> None:
        self.__show_d_lbls_over_max = value

    @property
    def side_wall(self) -> DmlChartSurface:
        return self.__side_wall

    @side_wall.setter
    def side_wall(self, value: DmlChartSurface) -> None:
        self.__side_wall = value

    @property
    def style_item(self) -> DmlChartStyleItem:
        return DmlChartStyleItem.Title

    @property
    def title_deleted(self) -> bool:
        return self.auto_title_deleted

    @title_deleted.setter
    def title_deleted(self, value: bool) -> None:
        if self.auto_title_deleted == value:
            return
        self.auto_title_deleted = value
        if not value:
            if self.__title is None:
                self.__title = DmlChartTitle(self)
            self.__chart_space.apply_chart_style_to_chart_title()

    @property
    def title_position(self) -> TitlePosition:
        return TitlePosition.Top

    @property
    def view_3_d(self) -> DmlChartView3D:
        return self.__view_3_d

    @view_3_d.setter
    def view_3_d(self, value: DmlChartView3D) -> None:
        self.__view_3_d = value

    def warn(self, warningType: WarningType, message: str) -> None:
        if self.__chart_space is None:
            return
        warning_callback = self.__chart_space.dml.document.warning_callback
        if warning_callback is not None:
            warning_callback.warning(WarningInfo(warningType, WarningSource.DrawingML, message))
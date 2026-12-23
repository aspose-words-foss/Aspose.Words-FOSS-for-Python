# generated from process group chartseriestype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ChartSeriesType(IntEnum):

    AREA = 0
    Area = AREA
    AREA_STACKED = 1
    AreaStacked = AREA_STACKED
    AREA_PERCENT_STACKED = 2
    AreaPercentStacked = AREA_PERCENT_STACKED
    AREA_3D = 3
    Area3D = AREA_3D
    AREA_3D_STACKED = 4
    Area3DStacked = AREA_3D_STACKED
    AREA_3D_PERCENT_STACKED = 5
    Area3DPercentStacked = AREA_3D_PERCENT_STACKED
    BAR = 6
    Bar = BAR
    BAR_STACKED = 7
    BarStacked = BAR_STACKED
    BAR_PERCENT_STACKED = 8
    BarPercentStacked = BAR_PERCENT_STACKED
    BAR_3D = 9
    Bar3D = BAR_3D
    BAR_3D_STACKED = 10
    Bar3DStacked = BAR_3D_STACKED
    BAR_3D_PERCENT_STACKED = 11
    Bar3DPercentStacked = BAR_3D_PERCENT_STACKED
    BUBBLE = 12
    Bubble = BUBBLE
    BUBBLE_3D = 13
    Bubble3D = BUBBLE_3D
    COLUMN = 14
    Column = COLUMN
    COLUMN_STACKED = 15
    ColumnStacked = COLUMN_STACKED
    COLUMN_PERCENT_STACKED = 16
    ColumnPercentStacked = COLUMN_PERCENT_STACKED
    COLUMN_3D = 17
    Column3D = COLUMN_3D
    COLUMN_3D_STACKED = 18
    Column3DStacked = COLUMN_3D_STACKED
    COLUMN_3D_PERCENT_STACKED = 19
    Column3DPercentStacked = COLUMN_3D_PERCENT_STACKED
    COLUMN_3D_CLUSTERED = 20
    Column3DClustered = COLUMN_3D_CLUSTERED
    DOUGHNUT = 21
    Doughnut = DOUGHNUT
    LINE = 22
    Line = LINE
    LINE_STACKED = 23
    LineStacked = LINE_STACKED
    LINE_PERCENT_STACKED = 24
    LinePercentStacked = LINE_PERCENT_STACKED
    LINE_3D = 25
    Line3D = LINE_3D
    PIE = 26
    Pie = PIE
    PIE_3D = 27
    Pie3D = PIE_3D
    PIE_OF_BAR = 28
    PieOfBar = PIE_OF_BAR
    PIE_OF_PIE = 29
    PieOfPie = PIE_OF_PIE
    RADAR = 30
    Radar = RADAR
    SCATTER = 31
    Scatter = SCATTER
    STOCK = 32
    Stock = STOCK
    SURFACE = 33
    Surface = SURFACE
    SURFACE_3D = 34
    Surface3D = SURFACE_3D
    TREEMAP = 35
    Treemap = TREEMAP
    SUNBURST = 36
    Sunburst = SUNBURST
    HISTOGRAM = 37
    Histogram = HISTOGRAM
    PARETO = 38
    Pareto = PARETO
    PARETO_LINE = 39
    ParetoLine = PARETO_LINE
    BOX_AND_WHISKER = 40
    BoxAndWhisker = BOX_AND_WHISKER
    WATERFALL = 41
    Waterfall = WATERFALL
    FUNNEL = 42
    Funnel = FUNNEL
    REGION_MAP = 43
    RegionMap = REGION_MAP

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ChartSeriesType.name = _api.names({'AREA': 'Area', 'AREA_3D': 'Area3D', 'AREA_3D_PERCENT_STACKED': 'Area3DPercentStacked', 'AREA_3D_STACKED': 'Area3DStacked', 'AREA_PERCENT_STACKED': 'AreaPercentStacked', 'AREA_STACKED': 'AreaStacked', 'BAR': 'Bar', 'BAR_3D': 'Bar3D', 'BAR_3D_PERCENT_STACKED': 'Bar3DPercentStacked', 'BAR_3D_STACKED': 'Bar3DStacked', 'BAR_PERCENT_STACKED': 'BarPercentStacked', 'BAR_STACKED': 'BarStacked', 'BOX_AND_WHISKER': 'BoxAndWhisker', 'BUBBLE': 'Bubble', 'BUBBLE_3D': 'Bubble3D', 'COLUMN': 'Column', 'COLUMN_3D': 'Column3D', 'COLUMN_3D_CLUSTERED': 'Column3DClustered', 'COLUMN_3D_PERCENT_STACKED': 'Column3DPercentStacked', 'COLUMN_3D_STACKED': 'Column3DStacked', 'COLUMN_PERCENT_STACKED': 'ColumnPercentStacked', 'COLUMN_STACKED': 'ColumnStacked', 'DOUGHNUT': 'Doughnut', 'FUNNEL': 'Funnel', 'HISTOGRAM': 'Histogram', 'LINE': 'Line', 'LINE_3D': 'Line3D', 'LINE_PERCENT_STACKED': 'LinePercentStacked', 'LINE_STACKED': 'LineStacked', 'PARETO': 'Pareto', 'PARETO_LINE': 'ParetoLine', 'PIE': 'Pie', 'PIE_3D': 'Pie3D', 'PIE_OF_BAR': 'PieOfBar', 'PIE_OF_PIE': 'PieOfPie', 'RADAR': 'Radar', 'REGION_MAP': 'RegionMap', 'SCATTER': 'Scatter', 'STOCK': 'Stock', 'SUNBURST': 'Sunburst', 'SURFACE': 'Surface', 'SURFACE_3D': 'Surface3D', 'TREEMAP': 'Treemap', 'WATERFALL': 'Waterfall'})

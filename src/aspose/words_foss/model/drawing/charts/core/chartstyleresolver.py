from __future__ import annotations
from aspose.words_foss.model.drawing.charts.charttype import ChartType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartstyle import ChartStyle
else:
    ChartStyle = _lazy_import(globals(), 'ChartStyle', 'aspose.words_foss.model.drawing.charts.chartstyle', 'ChartStyle')

__chart_type_and_style_to_style_id_map: dict[int, int] = {}
__chart_style_to_default_style_id_map: dict[ChartStyle, int] = {}
__style_id_to_chart_style_map: dict[int, ChartStyle] = {}
__combo_chart: ChartType = ChartType(-1)


def _static_init() -> None:
    global __chart_type_and_style_to_style_id_map
    global __chart_style_to_default_style_id_map
    global __style_id_to_chart_style_map
    __chart_type_and_style_to_style_id_map = get_style_id_map()
    __chart_style_to_default_style_id_map = get_default_style_id_map()
    __style_id_to_chart_style_map = get_chart_style_map(
        __chart_type_and_style_to_style_id_map,
        __chart_style_to_default_style_id_map)


def get_chart_style(styleId: int) -> ChartStyle:
    if styleId in __style_id_to_chart_style_map:
        return __style_id_to_chart_style_map[styleId]
    return ChartStyle.Normal


def get_chart_style_map(styleIdMap: dict[int, int], chartStyleMap: dict[ChartStyle, int]) -> dict[int, ChartStyle]:
    map_: dict[int, ChartStyle] = {}

    for key, value in styleIdMap.items():
        if value in map_:
            continue

        style = ChartStyle(key & 0xffff)
        map_[value] = style

    for style, value in chartStyleMap.items():
        if value in map_:
            continue

        map_[value] = style

    return map_


def get_default_style_id_map() -> dict[ChartStyle, int]:
    # These style IDs are used when there is no direct mapping from chart type and chart style to style ID.
    map_: dict[ChartStyle, int] = {}
    map_[ChartStyle.Normal] = 216  # Bar
    map_[ChartStyle.Muted] = 206  # Column
    map_[ChartStyle.Saturated] = 220  # Bar
    map_[ChartStyle.Shaded] = 252  # Pie
    map_[ChartStyle.Flat] = 212  # Column
    map_[ChartStyle.Shadowed] = 346  # Area
    map_[ChartStyle.Gradient] = 210  # Column
    map_[ChartStyle.Original] = 239  # Line
    map_[ChartStyle.Transparent1] = 215  # Column
    map_[ChartStyle.Transparent2] = 312  # Area 3D
    map_[ChartStyle.Outline] = 224  # Bar
    map_[ChartStyle.OutlineBlack] = 213  # Column
    map_[ChartStyle.Black] = 283  # Area
    map_[ChartStyle.Grey] = 205  # Column
    map_[ChartStyle.Blue] = 2601  # Pie with updated dataPoint3D
    map_[ChartStyle.ShadedPlot] = 208  # Column
    return map_


def get_key(chartType: ChartType, chartStyle: ChartStyle) -> int:
    # The following chart types have the same set of styles in MS Word.
    if chartType in (ChartType.AreaStacked, ChartType.AreaPercentStacked):
        chartType = ChartType.Area
    elif chartType in (ChartType.Area3DStacked, ChartType.Area3DPercentStacked):
        chartType = ChartType.Area3D
    elif chartType == ChartType.BarPercentStacked:
        chartType = ChartType.BarStacked
    elif chartType == ChartType.Bar3DPercentStacked:
        chartType = ChartType.Bar3DStacked
    elif chartType in (ChartType.ColumnStacked, ChartType.ColumnPercentStacked):
        chartType = ChartType.BarStacked if chartStyle != ChartStyle.Gradient else ChartType.ColumnStacked
    elif chartType in (ChartType.Column3D, ChartType.Column3DClustered):
        chartType = ChartType.Bar3D if chartStyle != ChartStyle.Gradient else ChartType.Column3D
    elif chartType in (ChartType.Column3DStacked, ChartType.Column3DPercentStacked):
        chartType = ChartType.Bar3DStacked if chartStyle != ChartStyle.Gradient else ChartType.Column3DStacked
    elif chartType in (ChartType.LineStacked, ChartType.LinePercentStacked):
        chartType = ChartType.Line
    elif chartType == ChartType.PieOfBar:
        chartType = ChartType.PieOfPie
    elif chartType == ChartType.Pareto:
        chartType = ChartType.Histogram

    return (int(chartType) << 16) + int(chartStyle)


def get_style_id(chartType: ChartType, chartStyle: ChartStyle) -> int:
    map_key = get_key(chartType, chartStyle)
    if map_key in __chart_type_and_style_to_style_id_map:
        style_id = __chart_type_and_style_to_style_id_map[map_key]
    else:
        style_id = __chart_style_to_default_style_id_map[chartStyle]

    return style_id


def get_style_id_map() -> dict[int, int]:
    # MS Word 2019 allows specifying the following styles in UI.
    # Styles that are currently not supported in Aspose.Words are left out.

    map_: dict[int, int] = {}

    map_[get_key(ChartType.Area, ChartStyle.Normal)] = 276  # Style 1
    map_[get_key(ChartType.Area, ChartStyle.Shaded)] = 278  # Style 3
    map_[get_key(ChartType.Area, ChartStyle.Grey)] = 279  # Style 4
    map_[get_key(ChartType.Area, ChartStyle.Muted)] = 280  # Style 5
    map_[get_key(ChartType.Area, ChartStyle.Saturated)] = 281  # Style 6
    map_[get_key(ChartType.Area, ChartStyle.ShadedPlot)] = 282  # Style 7
    map_[get_key(ChartType.Area, ChartStyle.Black)] = 283  # Style 8
    map_[get_key(ChartType.Area, ChartStyle.Shadowed)] = 346  # Style 10

    map_[get_key(ChartType.Area3D, ChartStyle.Normal)] = 276  # Style 1
    map_[get_key(ChartType.Area3D, ChartStyle.Transparent2)] = 312  # Style 2
    map_[get_key(ChartType.Area3D, ChartStyle.Shaded)] = 313  # Style 3
    map_[get_key(ChartType.Area3D, ChartStyle.Grey)] = 314  # Style 4
    map_[get_key(ChartType.Area3D, ChartStyle.Muted)] = 280  # Style 5
    map_[get_key(ChartType.Area3D, ChartStyle.Saturated)] = 281  # Style 6
    map_[get_key(ChartType.Area3D, ChartStyle.ShadedPlot)] = 282  # Style 7
    map_[get_key(ChartType.Area3D, ChartStyle.Black)] = 315  # Style 8
    map_[get_key(ChartType.Area3D, ChartStyle.Shadowed)] = 350  # Style 9

    map_[get_key(ChartType.Bar, ChartStyle.Normal)] = 216  # Style 1
    map_[get_key(ChartType.Bar, ChartStyle.Shaded)] = 217  # Style 2
    map_[get_key(ChartType.Bar, ChartStyle.Grey)] = 218  # Style 3
    map_[get_key(ChartType.Bar, ChartStyle.Muted)] = 219  # Style 4
    map_[get_key(ChartType.Bar, ChartStyle.Saturated)] = 220  # Style 5
    map_[get_key(ChartType.Bar, ChartStyle.ShadedPlot)] = 221  # Style 6
    map_[get_key(ChartType.Bar, ChartStyle.Black)] = 222  # Style 7
    map_[get_key(ChartType.Bar, ChartStyle.Gradient)] = 223  # Style 8
    map_[get_key(ChartType.Bar, ChartStyle.Flat)] = 225  # Style 10
    map_[get_key(ChartType.Bar, ChartStyle.OutlineBlack)] = 339  # Style 11
    map_[get_key(ChartType.Bar, ChartStyle.Shadowed)] = 341  # Style 12

    map_[get_key(ChartType.BarStacked, ChartStyle.Normal)] = 297  # Style 1
    map_[get_key(ChartType.BarStacked, ChartStyle.Original)] = 298  # Style 2
    map_[get_key(ChartType.BarStacked, ChartStyle.Shaded)] = 299  # Style 3
    map_[get_key(ChartType.BarStacked, ChartStyle.Grey)] = 300  # Style 4
    map_[get_key(ChartType.BarStacked, ChartStyle.Muted)] = 301  # Style 5
    map_[get_key(ChartType.BarStacked, ChartStyle.Saturated)] = 302  # Style 6
    map_[get_key(ChartType.BarStacked, ChartStyle.ShadedPlot)] = 303  # Style 7
    map_[get_key(ChartType.BarStacked, ChartStyle.Black)] = 304  # Style 8
    map_[get_key(ChartType.BarStacked, ChartStyle.Flat)] = 306  # Style 10
    map_[get_key(ChartType.BarStacked, ChartStyle.Shadowed)] = 348  # Style 11

    map_[get_key(ChartType.Bar3D, ChartStyle.Normal)] = 286  # Style 1
    map_[get_key(ChartType.Bar3D, ChartStyle.Shaded)] = 287  # Style 2
    map_[get_key(ChartType.Bar3D, ChartStyle.Grey)] = 288  # Style 3
    map_[get_key(ChartType.Bar3D, ChartStyle.Muted)] = 289  # Style 4
    map_[get_key(ChartType.Bar3D, ChartStyle.Saturated)] = 290  # Style 5
    map_[get_key(ChartType.Bar3D, ChartStyle.Transparent2)] = 292  # Style 7
    map_[get_key(ChartType.Bar3D, ChartStyle.Gradient)] = 349  # Style 8
    map_[get_key(ChartType.Bar3D, ChartStyle.Black)] = 294  # Style 9
    map_[get_key(ChartType.Bar3D, ChartStyle.Flat)] = 296  # Style 10

    map_[get_key(ChartType.Bar3DStacked, ChartStyle.Normal)] = 286  # Style 1
    map_[get_key(ChartType.Bar3DStacked, ChartStyle.Shaded)] = 299  # Style 2
    map_[get_key(ChartType.Bar3DStacked, ChartStyle.Muted)] = 289  # Style 4
    map_[get_key(ChartType.Bar3DStacked, ChartStyle.Saturated)] = 290  # Style 5
    map_[get_key(ChartType.Bar3DStacked, ChartStyle.Black)] = 294  # Style 6
    map_[get_key(ChartType.Bar3DStacked, ChartStyle.Flat)] = 296  # Style 7

    map_[get_key(ChartType.Bubble, ChartStyle.Normal)] = 269  # Style 1
    map_[get_key(ChartType.Bubble, ChartStyle.Shaded)] = 270  # Style 2
    map_[get_key(ChartType.Bubble, ChartStyle.OutlineBlack)] = 271  # Style 3
    map_[get_key(ChartType.Bubble, ChartStyle.Grey)] = 272  # Style 4
    map_[get_key(ChartType.Bubble, ChartStyle.Muted)] = 246  # Style 5
    map_[get_key(ChartType.Bubble, ChartStyle.Saturated)] = 242  # Style 6
    map_[get_key(ChartType.Bubble, ChartStyle.ShadedPlot)] = 273  # Style 7
    map_[get_key(ChartType.Bubble, ChartStyle.Black)] = 248  # Style 8
    map_[get_key(ChartType.Bubble, ChartStyle.Blue)] = 275  # Style 10
    map_[get_key(ChartType.Bubble, ChartStyle.Shadowed)] = 343  # Style 11

    map_[get_key(ChartType.Bubble3D, ChartStyle.Normal)] = 269  # Style 1
    map_[get_key(ChartType.Bubble3D, ChartStyle.Shaded)] = 270  # Style 2
    map_[get_key(ChartType.Bubble3D, ChartStyle.Grey)] = 272  # Style 3
    map_[get_key(ChartType.Bubble3D, ChartStyle.Muted)] = 246  # Style 4
    map_[get_key(ChartType.Bubble3D, ChartStyle.Saturated)] = 242  # Style 5
    map_[get_key(ChartType.Bubble3D, ChartStyle.ShadedPlot)] = 273  # Style 6
    map_[get_key(ChartType.Bubble3D, ChartStyle.Black)] = 248  # Style 7
    map_[get_key(ChartType.Bubble3D, ChartStyle.Blue)] = 275  # Style 8
    map_[get_key(ChartType.Bubble3D, ChartStyle.Shadowed)] = 343  # Style 9

    map_[get_key(ChartType.Column, ChartStyle.Normal)] = 201  # Style 1
    map_[get_key(ChartType.Column, ChartStyle.Original)] = 202  # Style 2
    map_[get_key(ChartType.Column, ChartStyle.Shaded)] = 203  # Style 3
    map_[get_key(ChartType.Column, ChartStyle.Grey)] = 205  # Style 4
    map_[get_key(ChartType.Column, ChartStyle.Muted)] = 206  # Style 5
    map_[get_key(ChartType.Column, ChartStyle.Saturated)] = 207  # Style 6
    map_[get_key(ChartType.Column, ChartStyle.ShadedPlot)] = 208  # Style 7
    map_[get_key(ChartType.Column, ChartStyle.Black)] = 209  # Style 8
    map_[get_key(ChartType.Column, ChartStyle.Gradient)] = 210  # Style 9
    map_[get_key(ChartType.Column, ChartStyle.Outline)] = 211  # Style 10
    map_[get_key(ChartType.Column, ChartStyle.Flat)] = 212  # Style 11
    map_[get_key(ChartType.Column, ChartStyle.OutlineBlack)] = 213  # Style 12
    map_[get_key(ChartType.Column, ChartStyle.Transparent1)] = 215  # Style 13
    map_[get_key(ChartType.Column, ChartStyle.Shadowed)] = 340  # Style 14

    # Column3D has the same styles as Bar3D in MS Word except the style 8.
    map_[get_key(ChartType.Column3D, ChartStyle.Gradient)] = 293  # Style 8

    map_[get_key(__combo_chart, ChartStyle.Normal)] = 201  # Style 1
    map_[get_key(__combo_chart, ChartStyle.Shaded)] = 323  # Style 2
    map_[get_key(__combo_chart, ChartStyle.Muted)] = 325  # Style 3
    map_[get_key(__combo_chart, ChartStyle.Saturated)] = 326  # Style 4
    map_[get_key(__combo_chart, ChartStyle.ShadedPlot)] = 221  # Style 5
    map_[get_key(__combo_chart, ChartStyle.Black)] = 328  # Style 6
    map_[get_key(__combo_chart, ChartStyle.Flat)] = 225  # Style 7
    map_[get_key(__combo_chart, ChartStyle.Shadowed)] = 352  # Style 8

    map_[get_key(ChartType.Doughnut, ChartStyle.Normal)] = 251  # Style 1
    map_[get_key(ChartType.Doughnut, ChartStyle.Shaded)] = 252  # Style 2
    map_[get_key(ChartType.Doughnut, ChartStyle.Grey)] = 253  # Style 3
    map_[get_key(ChartType.Doughnut, ChartStyle.Muted)] = 254  # Style 4
    map_[get_key(ChartType.Doughnut, ChartStyle.Saturated)] = 255  # Style 5
    map_[get_key(ChartType.Doughnut, ChartStyle.ShadedPlot)] = 256  # Style 6
    map_[get_key(ChartType.Doughnut, ChartStyle.Black)] = 257  # Style 7
    map_[get_key(ChartType.Doughnut, ChartStyle.Blue)] = 260  # Style 9

    map_[get_key(ChartType.Stock, ChartStyle.Normal)] = 322  # Style 1
    map_[get_key(ChartType.Stock, ChartStyle.Shaded)] = 323  # Style 2
    map_[get_key(ChartType.Stock, ChartStyle.Grey)] = 324  # Style 3
    map_[get_key(ChartType.Stock, ChartStyle.Muted)] = 325  # Style 4
    map_[get_key(ChartType.Stock, ChartStyle.Saturated)] = 326  # Style 5
    map_[get_key(ChartType.Stock, ChartStyle.ShadedPlot)] = 327  # Style 6
    map_[get_key(ChartType.Stock, ChartStyle.Black)] = 328  # Style 7
    map_[get_key(ChartType.Stock, ChartStyle.Blue)] = 330  # Style 9
    map_[get_key(ChartType.Stock, ChartStyle.Shadowed)] = 352  # Style 11

    map_[get_key(ChartType.Line, ChartStyle.Normal)] = 227  # Style 1
    map_[get_key(ChartType.Line, ChartStyle.Grey)] = 228  # Style 2
    map_[get_key(ChartType.Line, ChartStyle.Muted)] = 230  # Style 3
    map_[get_key(ChartType.Line, ChartStyle.Saturated)] = 231  # Style 4
    map_[get_key(ChartType.Line, ChartStyle.ShadedPlot)] = 232  # Style 5
    map_[get_key(ChartType.Line, ChartStyle.Black)] = 233  # Style 6
    map_[get_key(ChartType.Line, ChartStyle.Flat)] = 235  # Style 8
    map_[get_key(ChartType.Line, ChartStyle.OutlineBlack)] = 236  # Style 9
    map_[get_key(ChartType.Line, ChartStyle.Shaded)] = 237  # Style 10
    map_[get_key(ChartType.Line, ChartStyle.Original)] = 239  # Style 11
    map_[get_key(ChartType.Line, ChartStyle.Shadowed)] = 342  # Style 13

    map_[get_key(ChartType.Line3D, ChartStyle.Normal)] = 307  # Style 1
    map_[get_key(ChartType.Line3D, ChartStyle.Muted)] = 311  # Style 2
    map_[get_key(ChartType.Line3D, ChartStyle.Saturated)] = 308  # Style 3
    map_[get_key(ChartType.Line3D, ChartStyle.Black)] = 309  # Style 4

    map_[get_key(ChartType.Pie, ChartStyle.Normal)] = 251  # Style 1
    map_[get_key(ChartType.Pie, ChartStyle.Shaded)] = 252  # Style 2
    map_[get_key(ChartType.Pie, ChartStyle.Grey)] = 253  # Style 3
    map_[get_key(ChartType.Pie, ChartStyle.Muted)] = 254  # Style 4
    map_[get_key(ChartType.Pie, ChartStyle.Saturated)] = 255  # Style 5
    map_[get_key(ChartType.Pie, ChartStyle.ShadedPlot)] = 256  # Style 6
    map_[get_key(ChartType.Pie, ChartStyle.Black)] = 257  # Style 7
    map_[get_key(ChartType.Pie, ChartStyle.Original)] = 259  # Style 9
    map_[get_key(ChartType.Pie, ChartStyle.Blue)] = 260  # Style 10
    map_[get_key(ChartType.Pie, ChartStyle.Shadowed)] = 344  # Style 12

    map_[get_key(ChartType.PieOfPie, ChartStyle.Normal)] = 333  # Style 1
    map_[get_key(ChartType.PieOfPie, ChartStyle.Shaded)] = 252  # Style 2
    map_[get_key(ChartType.PieOfPie, ChartStyle.Grey)] = 334  # Style 3
    map_[get_key(ChartType.PieOfPie, ChartStyle.Muted)] = 335  # Style 4
    map_[get_key(ChartType.PieOfPie, ChartStyle.Saturated)] = 336  # Style 5
    map_[get_key(ChartType.PieOfPie, ChartStyle.ShadedPlot)] = 337  # Style 6
    map_[get_key(ChartType.PieOfPie, ChartStyle.Black)] = 338  # Style 7
    map_[get_key(ChartType.PieOfPie, ChartStyle.Original)] = 259  # Style 9
    map_[get_key(ChartType.PieOfPie, ChartStyle.Blue)] = 260  # Style 10
    map_[get_key(ChartType.PieOfPie, ChartStyle.Shadowed)] = 344  # Style 12

    map_[get_key(ChartType.Pie3D, ChartStyle.Normal)] = 262  # Style 1
    map_[get_key(ChartType.Pie3D, ChartStyle.Grey)] = 264  # Style 3
    map_[get_key(ChartType.Pie3D, ChartStyle.Muted)] = 265  # Style 4
    map_[get_key(ChartType.Pie3D, ChartStyle.Saturated)] = 266  # Style 5
    map_[get_key(ChartType.Pie3D, ChartStyle.ShadedPlot)] = 267  # Style 6
    map_[get_key(ChartType.Pie3D, ChartStyle.Black)] = 268  # Style 7
    map_[get_key(ChartType.Pie3D, ChartStyle.Original)] = 259  # Style 8
    map_[get_key(ChartType.Pie3D, ChartStyle.Shadowed)] = 345  # Style 10

    map_[get_key(ChartType.Radar, ChartStyle.Normal)] = 317  # Style 1
    map_[get_key(ChartType.Radar, ChartStyle.Shaded)] = 318  # Style 2
    map_[get_key(ChartType.Radar, ChartStyle.Muted)] = 206  # Style 3
    map_[get_key(ChartType.Radar, ChartStyle.Transparent2)] = 319  # Style 4
    map_[get_key(ChartType.Radar, ChartStyle.Saturated)] = 207  # Style 6
    map_[get_key(ChartType.Radar, ChartStyle.OutlineBlack)] = 321  # Style 7
    map_[get_key(ChartType.Radar, ChartStyle.Shadowed)] = 351  # Style 8

    map_[get_key(ChartType.Scatter, ChartStyle.Normal)] = 240  # Style 1
    map_[get_key(ChartType.Scatter, ChartStyle.Original)] = 241  # Style 2
    map_[get_key(ChartType.Scatter, ChartStyle.Saturated)] = 242  # Style 3
    map_[get_key(ChartType.Scatter, ChartStyle.Muted)] = 246  # Style 7
    map_[get_key(ChartType.Scatter, ChartStyle.Blue)] = 247  # Style 8
    map_[get_key(ChartType.Scatter, ChartStyle.Black)] = 248  # Style 9
    map_[get_key(ChartType.Scatter, ChartStyle.ShadedPlot)] = 250  # Style 11
    map_[get_key(ChartType.Scatter, ChartStyle.Shadowed)] = 343  # Style 12

    map_[get_key(ChartType.BoxAndWhisker, ChartStyle.Normal)] = 406  # Style 1
    map_[get_key(ChartType.BoxAndWhisker, ChartStyle.Shaded)] = 407  # Style 2
    map_[get_key(ChartType.BoxAndWhisker, ChartStyle.Grey)] = 408  # Style 3
    map_[get_key(ChartType.BoxAndWhisker, ChartStyle.Black)] = 409  # Style 4
    map_[get_key(ChartType.BoxAndWhisker, ChartStyle.Flat)] = 374  # Style 6

    map_[get_key(ChartType.Funnel, ChartStyle.Normal)] = 419  # Style 1
    map_[get_key(ChartType.Funnel, ChartStyle.Shaded)] = 423  # Style 2
    map_[get_key(ChartType.Funnel, ChartStyle.Grey)] = 424  # Style 3
    map_[get_key(ChartType.Funnel, ChartStyle.Muted)] = 425  # Style 4
    map_[get_key(ChartType.Funnel, ChartStyle.Saturated)] = 426  # Style 5
    map_[get_key(ChartType.Funnel, ChartStyle.Black)] = 427  # Style 6
    map_[get_key(ChartType.Funnel, ChartStyle.Blue)] = 429  # Style 8

    map_[get_key(ChartType.Histogram, ChartStyle.Normal)] = 366  # Style 1
    map_[get_key(ChartType.Histogram, ChartStyle.Shaded)] = 367  # Style 2
    map_[get_key(ChartType.Histogram, ChartStyle.Grey)] = 368  # Style 3
    map_[get_key(ChartType.Histogram, ChartStyle.Muted)] = 369  # Style 4
    map_[get_key(ChartType.Histogram, ChartStyle.Black)] = 370  # Style 5
    map_[get_key(ChartType.Histogram, ChartStyle.Blue)] = 371  # Style 6

    map_[get_key(ChartType.Sunburst, ChartStyle.Normal)] = 381  # Style 1
    map_[get_key(ChartType.Sunburst, ChartStyle.Shaded)] = 382  # Style 2
    map_[get_key(ChartType.Sunburst, ChartStyle.Grey)] = 383  # Style 3
    map_[get_key(ChartType.Sunburst, ChartStyle.Muted)] = 384  # Style 4
    map_[get_key(ChartType.Sunburst, ChartStyle.Saturated)] = 385  # Style 5
    map_[get_key(ChartType.Sunburst, ChartStyle.ShadedPlot)] = 386  # Style 6
    map_[get_key(ChartType.Sunburst, ChartStyle.Black)] = 387  # Style 7

    map_[get_key(ChartType.Treemap, ChartStyle.Normal)] = 410  # Style 1
    map_[get_key(ChartType.Treemap, ChartStyle.Grey)] = 411  # Style 2
    map_[get_key(ChartType.Treemap, ChartStyle.Muted)] = 412  # Style 3
    map_[get_key(ChartType.Treemap, ChartStyle.Saturated)] = 413  # Style 4
    map_[get_key(ChartType.Treemap, ChartStyle.ShadedPlot)] = 414  # Style 5
    map_[get_key(ChartType.Treemap, ChartStyle.Black)] = 415  # Style 6
    map_[get_key(ChartType.Treemap, ChartStyle.Original)] = 416  # Style 7
    map_[get_key(ChartType.Treemap, ChartStyle.Shaded)] = 418  # Style 9

    map_[get_key(ChartType.Waterfall, ChartStyle.Normal)] = 395  # Style 1
    map_[get_key(ChartType.Waterfall, ChartStyle.Shaded)] = 396  # Style 2
    map_[get_key(ChartType.Waterfall, ChartStyle.Grey)] = 397  # Style 3
    map_[get_key(ChartType.Waterfall, ChartStyle.Muted)] = 398  # Style 4
    map_[get_key(ChartType.Waterfall, ChartStyle.Saturated)] = 399  # Style 5
    map_[get_key(ChartType.Waterfall, ChartStyle.Black)] = 372  # Style 7
    map_[get_key(ChartType.Waterfall, ChartStyle.Flat)] = 389  # Style 8

    # Special definitions for styles that are not available in MS Word to replace the default style defined
    # in GetDefaultStyleIdMap.
    map_[get_key(ChartType.BoxAndWhisker, ChartStyle.Saturated)] = 3851
    map_[get_key(ChartType.Line3D, ChartStyle.Shaded)] = 299
    map_[get_key(ChartType.Pie3D, ChartStyle.Shaded)] = 299
    map_[get_key(ChartType.BoxAndWhisker, ChartStyle.Shadowed)] = 343
    map_[get_key(ChartType.BarStacked, ChartStyle.Gradient)] = 223
    map_[get_key(ChartType.Bar3DStacked, ChartStyle.Gradient)] = 349
    map_[get_key(ChartType.Funnel, ChartStyle.Gradient)] = 223
    map_[get_key(ChartType.Pie3D, ChartStyle.Gradient)] = 349
    map_[get_key(ChartType.Bar3DStacked, ChartStyle.Original)] = 298  # BarStacked
    map_[get_key(ChartType.Doughnut, ChartStyle.Original)] = 310  # Bar3DStacked
    map_[get_key(ChartType.Sunburst, ChartStyle.Original)] = 416  # Treemap
    map_[get_key(ChartType.Bar3DStacked, ChartStyle.Grey)] = 288  # Bar 3D
    map_[get_key(ChartType.Line3D, ChartStyle.Grey)] = 288  # Bar 3D
    map_[get_key(ChartType.Radar, ChartStyle.Grey)] = 288  # Bar 3D
    map_[get_key(ChartType.Scatter, ChartStyle.Grey)] = 288  # Bar 3D
    map_[get_key(ChartType.Surface3D, ChartStyle.Grey)] = 314  # Area 3D
    map_[get_key(ChartType.Sunburst, ChartStyle.Blue)] = 260  # Doughnut
    map_[get_key(ChartType.BoxAndWhisker, ChartStyle.Blue)] = 247  # Scatter
    map_[get_key(ChartType.Waterfall, ChartStyle.Blue)] = 247  # Scatter
    map_[get_key(ChartType.Surface, ChartStyle.Blue)] = 275  # Bubble
    map_[get_key(ChartType.Surface3D, ChartStyle.Blue)] = 275  # Bubble
    map_[get_key(ChartType.Histogram, ChartStyle.ShadedPlot)] = 386  # Sunburst
    map_[get_key(ChartType.BoxAndWhisker, ChartStyle.ShadedPlot)] = 386  # Sunburst
    map_[get_key(ChartType.Funnel, ChartStyle.ShadedPlot)] = 386  # Sunburst
    map_[get_key(ChartType.Waterfall, ChartStyle.ShadedPlot)] = 386  # Sunburst

    return map_


_static_init()
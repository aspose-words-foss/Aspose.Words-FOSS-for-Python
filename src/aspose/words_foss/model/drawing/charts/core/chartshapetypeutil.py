from __future__ import annotations
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartshapetype import ChartShapeType
else:
    ChartShapeType = _lazy_import(globals(), 'ChartShapeType', 'aspose.words_foss.model.drawing.charts.chartshapetype', 'ChartShapeType')

__static_init_arg_1: list[int] = [
    39, 40, 41, 33, 34, 35, 141, 143, 136, 145, 142, 140, 138, 137, 139, 147, 144, 146, 22, 23, 24,
    25, 78, 36, 37, 38, 134, 133, 30, 31, 32, 19, 44, 98, 15, 26, 27, 28, 29, 97, 95, 94, 96, 4, 20,
    135, 62, 74, 3, 99, 100, 128, 117, 112, 102, 127, 126, 106, 119, 103, 105, 124, 125, 123, 110,
    111, 120, 107, 121, 129, 122, 116, 104, 109, 101, 113, 114, 118, 115, 108, 60, 9, 14, 91, 66,
    67, 61, 71, 81, 79, 64, 75, 68, 17, 132, 46, 87, 10, 7, 45, 18, 11, 1, 42, 43, 13, 72, 82, 80,
    89, 53, 55, 47, 50, 21, 86, 131, 5, 63, 73, 65, 76, 90, 59, 58, 56, 57, 2, 6, 77, 70, 83, 85,
    84, 12, 93, 8, 130, 69, 92, 88, 16, 155, 156, 48, 49, 51, 52, 54, 157, 158, 159, 160, 161, 162,
    163, 167, 168, 165, 166, 169, 164, 170, 171, 172, 173, 174, 176, 177, 178, 175, 179, 181, 180,
    182, 183, 184, 185, 186, 187, 148, 150, 149, 151, 152, 154, 153,
]
__static_init_arg_0: list[str] = [
    'accentBorderCallout1', 'accentBorderCallout2', 'accentBorderCallout3', 'accentCallout1',
    'accentCallout2', 'accentCallout3', 'actionButtonBackPrevious', 'actionButtonBeginning',
    'actionButtonBlank', 'actionButtonDocument', 'actionButtonEnd', 'actionButtonForwardNext',
    'actionButtonHelp', 'actionButtonHome', 'actionButtonInformation', 'actionButtonMovie',
    'actionButtonReturn', 'actionButtonSound', 'bentConnector2', 'bentConnector3', 'bentConnector4',
    'bentConnector5', 'bevel', 'borderCallout1', 'borderCallout2', 'borderCallout3', 'bracePair',
    'bracketPair', 'callout1', 'callout2', 'callout3', 'can', 'chevron', 'cloudCallout', 'cube',
    'curvedConnector2', 'curvedConnector3', 'curvedConnector4', 'curvedConnector5',
    'curvedDownArrow', 'curvedLeftArrow', 'curvedRightArrow', 'curvedUpArrow', 'diamond', 'donut',
    'doubleWave', 'downArrow', 'downArrowCallout', 'ellipse', 'ellipseRibbon', 'ellipseRibbon2',
    'flowChartAlternateProcess', 'flowChartCollate', 'flowChartConnector', 'flowChartDecision',
    'flowChartDelay', 'flowChartDisplay', 'flowChartDocument', 'flowChartExtract',
    'flowChartInputOutput', 'flowChartInternalStorage', 'flowChartMagneticDisk',
    'flowChartMagneticDrum', 'flowChartMagneticTape', 'flowChartManualInput',
    'flowChartManualOperation', 'flowChartMerge', 'flowChartMultidocument',
    'flowChartOfflineStorage', 'flowChartOffpageConnector', 'flowChartOnlineStorage', 'flowChartOr',
    'flowChartPredefinedProcess', 'flowChartPreparation', 'flowChartProcess',
    'flowChartPunchedCard', 'flowChartPunchedTape', 'flowChartSort', 'flowChartSummingJunction',
    'flowChartTerminator', 'foldedCorner', 'hexagon', 'homePlate', 'horizontalScroll',
    'irregularSeal1', 'irregularSeal2', 'leftArrow', 'leftArrowCallout', 'leftBrace', 'leftBracket',
    'leftRightArrow', 'leftRightArrowCallout', 'lightningBolt', 'line', 'moon', 'noSmoking',
    'notchedRightArrow', 'octagon', 'parallelogram', 'pentagon', 'plaque', 'plus', 'rect', 'ribbon',
    'ribbon2', 'rightArrow', 'rightArrowCallout', 'rightBrace', 'rightBracket', 'smileyFace',
    'star16', 'star32', 'star4', 'star8', 'straightConnector1', 'stripedRightArrow', 'sun',
    'triangle', 'upArrow', 'upArrowCallout', 'upDownArrow', 'upDownArrowCallout', 'verticalScroll',
    'wave', 'wedgeEllipseCallout', 'wedgeRectCallout', 'wedgeRoundRectCallout', 'roundRect',
    'rtTriangle', 'quadArrowCallout', 'quadArrow', 'leftUpArrow', 'bentArrow', 'bentUpArrow',
    'star5', 'uturnArrow', 'trapezoid', 'leftRightUpArrow', 'heart', 'circularArrow', 'blockArc',
    'arc', 'heptagon', 'cloud', 'star6', 'star7', 'star10', 'star12', 'star24', 'swooshArrow',
    'teardrop', 'squareTabs', 'plaqueTabs', 'pie', 'pieWedge', 'lineInv', 'mathDivide', 'mathEqual',
    'mathMinus', 'mathMultiply', 'mathNotEqual', 'mathPlus', 'nonIsoscelesTrapezoid',
    'leftRightCircularArrow', 'leftRightRibbon', 'leftCircularArrow', 'frame', 'funnel', 'gear6',
    'gear9', 'halfFrame', 'decagon', 'diagStripe', 'dodecagon', 'corner', 'cornerTabs', 'chord',
    'chartPlus', 'chartStar', 'chartX', 'snip1Rect', 'snip2DiagRect', 'snip2SameRect',
    'snipRoundRect', 'round1Rect', 'round2DiagRect', 'round2SameRect',
]
__preset_to_chart_shape_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()


def _static_init() -> None:
    for table_index in range(len(__static_init_arg_0)):
        __preset_to_chart_shape_type_map.add_entry(__static_init_arg_0[table_index], __static_init_arg_1[table_index])


def chart_shape_type_to_dml_preset_geom(value: ChartShapeType) -> str:
    return __preset_to_chart_shape_type_map.get_value(int(value), "")


def preset_geometry_to_chart_shape_type(presetName: str) -> ChartShapeType:
    return ChartShapeType(__preset_to_chart_shape_type_map.get_value(presetName, int(ChartShapeType.Default)))


_static_init()
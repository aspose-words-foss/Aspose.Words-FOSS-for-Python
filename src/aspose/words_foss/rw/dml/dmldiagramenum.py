from __future__ import annotations
from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_1 import algorithm_type_to_dml, axis_type_list_to_dml, bool_list_to_dml, boolean_operator_to_dml, child_order_to_dml, connection_type_to_dml, constraint_relationship_to_dml, direction_to_dml, dml_to_algorithm_type, dml_to_axis_type_list, dml_to_bool_list, dml_to_boolean_operator, dml_to_child_order, dml_to_connection_type, dml_to_constraint_relationship, dml_to_direction, dml_to_element_type, dml_to_element_type_list, dml_to_int_list, dml_to_model_id, dml_to_point_type, element_type_list_to_dml, element_type_to_dml, int_list_to_dml, model_id_to_dml, point_type_to_dml
from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import anim_level_to_dml, anim_one_to_dml, color_application_method_to_dml, constraint_type_to_dml, dml_to_anim_level, dml_to_anim_one, dml_to_color_application_method, dml_to_constraint_type, dml_to_function_operator, dml_to_function_type, dml_to_hier_branch_style, dml_to_hue_direction, dml_to_resize_handles, dml_to_variable_type, function_operator_to_dml, function_type_to_dml, hier_branch_style_to_dml, hue_direction_to_dml, resize_handles_to_dml, variable_type_to_dml
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_1 import axis_type_to_dml
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_1 import dml_to_axis_type
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_1 import is_direction
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import diagram_horizontal_alignment_to_dml
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_arrowhead_style
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_auto_text_rotation
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_breakpoint
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_connector_dimensions
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_connector_point
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_connector_routing
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_continue_direction
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_diagram_horizontal_alignment
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_diagram_text_alignment
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_fallback_dimension
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_node_horizontal_alignment
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_node_vertical_alignment
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_offset
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_text_anchor_horizontal
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_text_anchor_vertical
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_text_block_direction
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import dml_to_vertical_alignment
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import fallback_dimension_to_dml
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import is_anim_level
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import is_anim_one
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import is_hier_branch_style
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import is_resize_handles
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import node_horizontal_alignment_to_dml
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import node_vertical_alignment_to_dml
    from aspose.words_foss.rw.dml.dmldiagramenum_partial_part_2 import vertical_alignment_to_dml
    from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
    from aspose.words_foss.rw.dml.dmlenumutil import init_hashtable_with_values
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlchildorder import DmlChildOrder
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmldiagramdirection import DmlDiagramDirection
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlhuedirection import DmlHueDirection
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmloffset import DmlOffset
else:
    init_hashtable_with_values = _lazy_import(globals(), 'init_hashtable_with_values', 'aspose.words_foss.rw.dml.dmlenumutil', 'init_hashtable_with_values')
    DmlChildOrder = _lazy_import(globals(), 'DmlChildOrder', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlchildorder', 'DmlChildOrder')
    DmlDiagramDirection = _lazy_import(globals(), 'DmlDiagramDirection', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmldiagramdirection', 'DmlDiagramDirection')
    DmlHueDirection = _lazy_import(globals(), 'DmlHueDirection', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlhuedirection', 'DmlHueDirection')
    DmlOffset = _lazy_import(globals(), 'DmlOffset', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmloffset', 'DmlOffset')


__connection_type_map: StringToIntBidirectionalMap = None
__point_type_map: StringToIntBidirectionalMap = None
__child_order_map: StringToIntBidirectionalMap = None
__algorithm_type_map: StringToIntBidirectionalMap = None
__axis_type_map: StringToIntBidirectionalMap = None
__element_type_map: StringToIntBidirectionalMap = None
__boolean_operator_map: StringToIntBidirectionalMap = None
__constraint_relationship_map: StringToIntBidirectionalMap = None
__direction_map: StringToIntBidirectionalMap = None
__hier_branch_style_map: StringToIntBidirectionalMap = None
__anim_one: StringToIntBidirectionalMap = None
__anim_level_map: StringToIntBidirectionalMap = None
__resize_handles_map: StringToIntBidirectionalMap = None
__function_type_map: StringToIntBidirectionalMap = None
__variable_type_map: StringToIntBidirectionalMap = None
__function_operator_map: StringToIntBidirectionalMap = None
__color_application_method_map: StringToIntBidirectionalMap = None
__hue_direction_map: StringToIntBidirectionalMap = None
__node_horizontal_alignment_map: StringToIntBidirectionalMap = None
__node_vertical_alignment_map: StringToIntBidirectionalMap = None
__fallback_dimensions_map: StringToIntBidirectionalMap = None
__diagram_horizontal_alignment_map: StringToIntBidirectionalMap = None
__vertical_alignment_map: StringToIntBidirectionalMap = None
__breakpoint_map: StringToIntBidirectionalMap = None
__offset_map: StringToIntBidirectionalMap = None
__continue_direction: StringToIntBidirectionalMap = None
__auto_text_rotation: StringToIntBidirectionalMap = None
__diagram_text_alignment: StringToIntBidirectionalMap = None
__text_anchor_horizontal: StringToIntBidirectionalMap = None
__text_anchor_vertical: StringToIntBidirectionalMap = None
__text_block_direction: StringToIntBidirectionalMap = None
__constraint_type: StringToIntBidirectionalMap = None
__connector_dimension: StringToIntBidirectionalMap = None
__connector_point: StringToIntBidirectionalMap = None
__arrowhead_style: StringToIntBidirectionalMap = None
__connector_routing: StringToIntBidirectionalMap = None
__list_separator: str = ' '


def _static_init() -> None:
    global __connection_type_map, __point_type_map, __child_order_map, __algorithm_type_map
    global __axis_type_map, __element_type_map, __boolean_operator_map, __constraint_relationship_map
    global __direction_map, __hier_branch_style_map, __anim_one, __anim_level_map
    global __resize_handles_map, __function_type_map, __variable_type_map, __function_operator_map
    global __color_application_method_map, __hue_direction_map, __node_horizontal_alignment_map
    global __node_vertical_alignment_map, __fallback_dimensions_map, __diagram_horizontal_alignment_map
    global __vertical_alignment_map, __breakpoint_map, __offset_map, __continue_direction
    global __auto_text_rotation, __diagram_text_alignment, __text_anchor_horizontal
    global __text_anchor_vertical, __text_block_direction, __constraint_type, __connector_dimension
    global __connector_point, __arrowhead_style, __connector_routing

    __connection_type_map = init_hashtable_with_values(
        ["parOf", "presOf", "presParOf", "unknownRelationship"],
        [0, 1, 2, 3])

    __point_type_map = init_hashtable_with_values(
        ["node", "asst", "doc", "pres", "parTrans", "sibTrans"],
        [2, 0, 1, 4, 3, 5])

    __child_order_map = init_hashtable_with_values(
        ["b", "t"],
        [int(DmlChildOrder.Bottom), int(DmlChildOrder.Top)])

    __algorithm_type_map = init_hashtable_with_values(
        ["composite", "conn", "cycle", "hierChild", "hierRoot", "lin", "pyra", "snake", "sp", "tx"],
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9])

    __axis_type_map = init_hashtable_with_values(
        [
    'ancst', 'ancstOrSelf', 'ch', 'des', 'desOrSelf', 'follow', 'followSib', 'none', 'par',
    'preced', 'precedSib', 'root', 'self',
],
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

    __element_type_map = init_hashtable_with_values(
        ['all', 'asst', 'doc', 'node', 'nonAsst', 'nonNorm', 'norm', 'parTrans', 'pres', 'sibTrans'],
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9])

    __boolean_operator_map = init_hashtable_with_values(
        ["equ", "gte", "lte", "none"],
        [1, 2, 3, 0])

    __constraint_relationship_map = init_hashtable_with_values(
        ["ch", "des", "self"],
        [0, 1, 2])

    __direction_map = init_hashtable_with_values(
        ["norm", "rev"],
        [int(DmlDiagramDirection.Normal), int(DmlDiagramDirection.Reversed)])

    __hier_branch_style_map = init_hashtable_with_values(
        ["hang", "init", "l", "r", "std"],
        [2, 4, 0, 1, 3])

    __anim_one = init_hashtable_with_values(
        ["branch", "none", "one"],
        [2, 0, 1])

    __anim_level_map = init_hashtable_with_values(
        ["ctr", "lvl", "none"],
        [2, 1, 0])

    __resize_handles_map = init_hashtable_with_values(
        ["exact", "rel"],
        [0, 1])

    __function_type_map = init_hashtable_with_values(
        ['cnt', 'depth', 'maxDepth', 'pos', 'posEven', 'posOdd', 'revPos', 'var'],
        [0, 1, 2, 3, 4, 5, 6, 7])

    __variable_type_map = init_hashtable_with_values(
        [
    'animLvl', 'animOne', 'bulEnabled', 'chMax', 'chPref', 'dir', 'hierBranch', 'none', 'orgChart',
    'resizeHandles',
],
        [1, 2, 3, 4, 5, 6, 7, 0, 8, 9])

    __function_operator_map = init_hashtable_with_values(
        ["equ", "gt", "gte", "lt", "lte", "neq"],
        [0, 1, 2, 3, 4, 5])

    __color_application_method_map = init_hashtable_with_values(
        ["cycle", "repeat", "span"],
        [0, 1, 2])

    __hue_direction_map = init_hashtable_with_values(
        ["cw", "ccw"],
        [int(DmlHueDirection.Clockwise), int(DmlHueDirection.Counterclockwise)])

    __node_horizontal_alignment_map = init_hashtable_with_values(
        ["ctr", "l", "r"],
        [0, 1, 2])

    __node_vertical_alignment_map = init_hashtable_with_values(
        ["b", "mid", "t"],
        [0, 1, 2])

    __fallback_dimensions_map = init_hashtable_with_values(
        ["1D", "2D"],
        [0, 1])

    __diagram_horizontal_alignment_map = init_hashtable_with_values(
        ["ctr", "l", "none", "r"],
        [0, 1, 2, 3])

    __vertical_alignment_map = init_hashtable_with_values(
        ["b", "mid", "none", "t"],
        [0, 1, 2, 3])

    __breakpoint_map = init_hashtable_with_values(
        ["bal", "endCnv", "fixed"],
        [0, 1, 2])

    __offset_map = init_hashtable_with_values(
        ["ctr", "off"],
        [int(DmlOffset.Center), int(DmlOffset.Offset)])

    __continue_direction = init_hashtable_with_values(
        ["revDir", "sameDir"],
        [0, 1])

    __auto_text_rotation = init_hashtable_with_values(
        ["none", "upr", "grav"],
        [0, 2, 1])

    __diagram_text_alignment = init_hashtable_with_values(
        ["l", "ctr", "r"],
        [0, 1, 2])

    __text_anchor_horizontal = init_hashtable_with_values(
        ["ctr", "none"],
        [0, 1])

    __text_anchor_vertical = init_hashtable_with_values(
        ["b", "mid", "t"],
        [0, 1, 2])

    __text_block_direction = init_hashtable_with_values(
        ["horz", "vert"],
        [0, 1])

    __constraint_type = init_hashtable_with_values(
        [
    'none', 'alignOff', 'begMarg', 'bendDist', 'begPad', 'b', 'bMarg', 'bOff', 'ctrX', 'ctrXOff',
    'ctrY', 'ctrYOff', 'connDist', 'diam', 'endMarg', 'endPad', 'h', 'hArH', 'hOff', 'l', 'lMarg',
    'lOff', 'r', 'rMarg', 'rOff', 'primFontSz', 'pyraAcctRatio', 'secFontSz', 'sibSp', 'secSibSp',
    'sp', 'stemThick', 't', 'tMarg', 'tOff', 'userA', 'userB', 'userC', 'userD', 'userE', 'userF',
    'userG', 'userH', 'userI', 'userJ', 'userK', 'userL', 'userM', 'userN', 'userO', 'userP',
    'userQ', 'userR', 'userS', 'userT', 'userU', 'userV', 'userW', 'userX', 'userY', 'userZ', 'w',
    'wArH', 'wOff',
],
        [
    0, 1, 3, 5, 4, 2, 6, 7, 9, 10, 11, 12, 8, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 22,
    23, 27, 29, 28, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49,
    50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63,
])

    __connector_dimension = init_hashtable_with_values(
        ["1D", "2D", "cust"],
        [0, 1, 2])

    __connector_point = init_hashtable_with_values(
        ["auto", "bCtr", "bL", "bR", "ctr", "midL", "midR", "radial", "tCtr", "tL", "tR"],
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

    __arrowhead_style = init_hashtable_with_values(
        ["arr", "auto", "noArr"],
        [0, 1, 2])

    __connector_routing = init_hashtable_with_values(
        ["bend", "curve", "longCurve", "stra"],
        [0, 1, 2, 3])


_static_init()
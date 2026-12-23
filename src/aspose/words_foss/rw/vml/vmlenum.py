from __future__ import annotations
from aspose.words_foss.rw.vml.vmlenum_partial_part_1 import arrow_length_to_vml, arrow_type_to_vml, arrow_width_to_vml, bw_mode_to_vml, callout_angle_to_vml, callout_drop_type_to_vml, connection_site_type_to_vml, dash_style_to_vml, end_cap_to_vml, hr_align_to_vml, join_style_to_vml, line_style_to_vml, ole_link_type_to_vml, operation_to_vml, script_language_to_vml, shape_line_style_to_vml, text_path_alignment_to_vml, vml_to_arrow_length, vml_to_arrow_type, vml_to_arrow_width, vml_to_bw_mode, vml_to_callout_angle, vml_to_callout_drop_type, vml_to_connection_site_type, vml_to_dash_style, vml_to_end_cap, vml_to_hr_align, vml_to_join_style, vml_to_line_style, vml_to_ole_link_type, vml_to_operation, vml_to_script_language, vml_to_shape_line_style, vml_to_text_path_alignment
from aspose.words_foss.rw.vml.vmlenum_partial_part_2 import add_to_fill_map, callout_type_to_vml, connector_type_to_vml, dz_type_to_vml, edit_as_to_vml, fill_type_to_vml, flip_orientation_to_vml, get_hatch_style, layout_flow_to_vml, line_fill_type_to_vml, path_type_to_vml, plane_type_to_vml, shadow_type_to_vml, textbox_anchor_to_vml, textbox_wrap_mode_to_vml, three_d_render_mode_to_vml, vml_to_callout_type, vml_to_connector_type, vml_to_dz_type, vml_to_edit_as, vml_to_fill_type, vml_to_flip_orientation, vml_to_layout_flow, vml_to_line_fill_type, vml_to_path_type, vml_to_plane_type, vml_to_shadow_type, vml_to_textbox_anchor, vml_to_textbox_wrap_mode, vml_to_three_d_render_mode, vml_to_wrap_side, vml_to_wrap_type, wrap_side_to_vml, wrap_type_to_vml
from aspose.foundation.collections.bidirectionalmaps.inttointbidirectionalmap import IntToIntBidirectionalMap
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from aspose.words_foss.model.drawing.core.gradienttype import GradientType
from aspose.words_foss.model.drawing.joinstyle import JoinStyle
from aspose.words_foss.rw.vml.vmlenum_partial_part_2 import add_to_fill_map
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.vml.vmlenum_partial_part_2 import get_pattern_type
    from aspose.words_foss.rw.vml.vmlenum_partial_part_2 import hatch_style_to_vml
    from aspose.words_foss.rw.vml.vmlenum_partial_part_2 import vml_to_dml_lock
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.skia.system.drawing.drawing2d.hatchstyle import HatchStyle
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.words_foss.model.drawing.core.bwmode import BWMode
    from aspose.words_foss.model.drawing.core.calloutangle import CalloutAngle
    from aspose.words_foss.model.drawing.core.calloutdroptype import CalloutDropType
    from aspose.words_foss.model.drawing.core.callouttype import CalloutType
    from aspose.words_foss.model.drawing.core.connectionsitetype import ConnectionSiteType
    from aspose.words_foss.model.drawing.core.connectortype import ConnectorType
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllock import DmlLock
    from aspose.words_foss.model.drawing.core.editas import EditAs
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.drawing.horizontalrulealignment import HorizontalRuleAlignment
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.drawing.core.linefilltype import LineFillType
    from aspose.words_foss.model.drawing.ole.core.olelinktype import OleLinkType
    from aspose.words_foss.model.drawing.core.planetype import PlaneType
    from aspose.words_foss.model.drawing.core.scriptlanguage import ScriptLanguage
    from aspose.words_foss.model.drawing.core.shadowtypecore import ShadowTypeCore
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle
    from aspose.words_foss.model.drawing.textboxanchor import TextBoxAnchor
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
    from aspose.words_foss.model.drawing.textpathalignment import TextPathAlignment
    from aspose.words_foss.model.drawing.core.threedrendermode import ThreeDRenderMode
    from aspose.words_foss.model.drawing.wrapside import WrapSide
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    HatchStyle = _lazy_import(globals(), 'HatchStyle', 'aspose.foundation.skia.system.drawing.drawing2d.hatchstyle', 'HatchStyle')
    ArrowLength = _lazy_import(globals(), 'ArrowLength', 'aspose.words_foss.model.drawing.arrowlength', 'ArrowLength')
    ArrowType = _lazy_import(globals(), 'ArrowType', 'aspose.words_foss.model.drawing.arrowtype', 'ArrowType')
    ArrowWidth = _lazy_import(globals(), 'ArrowWidth', 'aspose.words_foss.model.drawing.arrowwidth', 'ArrowWidth')
    BWMode = _lazy_import(globals(), 'BWMode', 'aspose.words_foss.model.drawing.core.bwmode', 'BWMode')
    CalloutAngle = _lazy_import(globals(), 'CalloutAngle', 'aspose.words_foss.model.drawing.core.calloutangle', 'CalloutAngle')
    CalloutDropType = _lazy_import(globals(), 'CalloutDropType', 'aspose.words_foss.model.drawing.core.calloutdroptype', 'CalloutDropType')
    CalloutType = _lazy_import(globals(), 'CalloutType', 'aspose.words_foss.model.drawing.core.callouttype', 'CalloutType')
    ConnectionSiteType = _lazy_import(globals(), 'ConnectionSiteType', 'aspose.words_foss.model.drawing.core.connectionsitetype', 'ConnectionSiteType')
    ConnectorType = _lazy_import(globals(), 'ConnectorType', 'aspose.words_foss.model.drawing.core.connectortype', 'ConnectorType')
    DashStyle = _lazy_import(globals(), 'DashStyle', 'aspose.words_foss.model.drawing.dashstyle', 'DashStyle')
    DmlLock = _lazy_import(globals(), 'DmlLock', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllock', 'DmlLock')
    EditAs = _lazy_import(globals(), 'EditAs', 'aspose.words_foss.model.drawing.core.editas', 'EditAs')
    EndCap = _lazy_import(globals(), 'EndCap', 'aspose.words_foss.model.drawing.endcap', 'EndCap')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')
    HorizontalRuleAlignment = _lazy_import(globals(), 'HorizontalRuleAlignment', 'aspose.words_foss.model.drawing.horizontalrulealignment', 'HorizontalRuleAlignment')
    LayoutFlow = _lazy_import(globals(), 'LayoutFlow', 'aspose.words_foss.model.drawing.layoutflow', 'LayoutFlow')
    LineFillType = _lazy_import(globals(), 'LineFillType', 'aspose.words_foss.model.drawing.core.linefilltype', 'LineFillType')
    OleLinkType = _lazy_import(globals(), 'OleLinkType', 'aspose.words_foss.model.drawing.ole.core.olelinktype', 'OleLinkType')
    PlaneType = _lazy_import(globals(), 'PlaneType', 'aspose.words_foss.model.drawing.core.planetype', 'PlaneType')
    ScriptLanguage = _lazy_import(globals(), 'ScriptLanguage', 'aspose.words_foss.model.drawing.core.scriptlanguage', 'ScriptLanguage')
    ShadowTypeCore = _lazy_import(globals(), 'ShadowTypeCore', 'aspose.words_foss.model.drawing.core.shadowtypecore', 'ShadowTypeCore')
    ShapeLineStyle = _lazy_import(globals(), 'ShapeLineStyle', 'aspose.words_foss.model.drawing.shapelinestyle', 'ShapeLineStyle')
    TextBoxAnchor = _lazy_import(globals(), 'TextBoxAnchor', 'aspose.words_foss.model.drawing.textboxanchor', 'TextBoxAnchor')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')
    TextPathAlignment = _lazy_import(globals(), 'TextPathAlignment', 'aspose.words_foss.model.drawing.textpathalignment', 'TextPathAlignment')
    ThreeDRenderMode = _lazy_import(globals(), 'ThreeDRenderMode', 'aspose.words_foss.model.drawing.core.threedrendermode', 'ThreeDRenderMode')
    WrapSide = _lazy_import(globals(), 'WrapSide', 'aspose.words_foss.model.drawing.wrapside', 'WrapSide')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')

__static_init_1_arg_1: list[int] = [
    0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26,
    27,
]
__static_init_1_arg_0: list[str] = [
    'none', 'single', 'thick', 'double', 'hairline', 'dot', 'dash', 'dotDash', 'dashDotDot',
    'triple', 'thinThickSmall', 'thickThinSmall', 'thickBetweenThinSmall', 'thinThick', 'thickThin',
    'thickBetweenThin', 'thinThickLarge', 'thickThinLarge', 'thickBetweenThinLarge', 'wave',
    'doubleWave', 'dashedSmall', 'dashDotStroked', 'threeDEmboss', 'threeDEngrave', 'HTMLOutset',
    'HTMLInset',
]
__static_init_2_arg_1: list[int] = [3, 8, 10, 11, 15, 6, 5, 2, 4, 7, 1, 9, 12, 13, 0, 14, 16]
__static_init_2_arg_0: list[str] = [
    'abs', 'atan2', 'cos', 'cosatan2', 'ellipse', 'if', 'max', 'mid', 'min', 'mod', 'prod', 'sin',
    'sinatan2', 'sqrt', 'sum', 'sumangle', 'tan',
]
__static_init_3_arg_1: list[int] = [
    2, 0, 1, 3, 4, 170, 171, 161, 162, 163, 164, 165, 166, 167, 168, 169, 172, 173, 174, 175, 176,
    177, 178, 179, 180, 181, 182,
]
__static_init_3_arg_0: list[str] = [
    'm', 'l', 'c', 'x', 'e', 'nf', 'ns', 'ae', 'al', 'at', 'ar', 'wa', 'wr', 'qx', 'qy', 'qb', 'ha',
    'hb', 'hc', 'hd', 'he', 'hf', 'hg', 'hh', 'hi', 'hj', 'hk',
]
__script_language_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__operation_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__bw_mode_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__ole_link_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__hr_align_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__text_path_alignment_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__connection_site_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__line_style_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__callout_drop_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__callout_angle_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__dash_style_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap(False)
__join_style_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__shape_line_style_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__end_cap_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__arrow_width_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__arrow_length_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__arrow_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__line_fill_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__plane_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__three_d_render_mode_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__shadow_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__callout_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__layout_flow_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__textbox_anchor_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__textbox_wrap_mode_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__wrap_side_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__connector_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__edit_as_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__flip_orientation_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__wrap_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__path_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__vml_hatch_style_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__vml_fill_blip_name_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__locks_map: IntToIntBidirectionalMap = IntToIntBidirectionalMap()
LinearSigmaGradient: GradientType = GradientType(0x4000000B)
__l_grid_fill_name: str = "large grid"


def _static_init() -> None:
    __wrap_type_map.add_entry("none", int(WrapType.None_))
    __wrap_type_map.add_entry("inline", int(WrapType.Inline))
    __wrap_type_map.add_entry("square", int(WrapType.Square))
    __wrap_type_map.add_entry("tight", int(WrapType.Tight))
    __wrap_type_map.add_entry("topAndBottom", int(WrapType.TopBottom))
    __wrap_type_map.add_entry("through", int(WrapType.Through))

    __flip_orientation_map.add_entry("x", int(FlipOrientation.Horizontal))
    __flip_orientation_map.add_entry("y", int(FlipOrientation.Vertical))
    __flip_orientation_map.add_entry("x y", int(FlipOrientation.Both))

    __edit_as_map.add_entry("canvas", int(EditAs.Canvas))
    __edit_as_map.add_entry("orgchart", int(EditAs.OrganizationalChart))
    __edit_as_map.add_entry("radial", int(EditAs.Radial))
    __edit_as_map.add_entry("cycle", int(EditAs.Cycle))
    __edit_as_map.add_entry("stacked", int(EditAs.Pyramid))
    __edit_as_map.add_entry("venn", int(EditAs.Venn))
    __edit_as_map.add_entry("bullseye", int(EditAs.Target))

    __connector_type_map.add_entry("none", int(ConnectorType.None_))
    __connector_type_map.add_entry("straight", int(ConnectorType.Straight))
    __connector_type_map.add_entry("elbow", int(ConnectorType.Bent))
    __connector_type_map.add_entry("curved", int(ConnectorType.Curved))

    __wrap_side_map.add_entry("", int(WrapSide.Both))
    __wrap_side_map.add_entry("left", int(WrapSide.Left))
    __wrap_side_map.add_entry("right", int(WrapSide.Right))
    __wrap_side_map.add_entry("largest", int(WrapSide.Largest))

    __textbox_wrap_mode_map.add_entry("none", int(TextBoxWrapMode.None_))
    __textbox_wrap_mode_map.add_entry("square", int(TextBoxWrapMode.Square))

    __textbox_anchor_map.add_entry("top", int(TextBoxAnchor.Top))
    __textbox_anchor_map.add_entry("middle", int(TextBoxAnchor.Middle))
    __textbox_anchor_map.add_entry("bottom", int(TextBoxAnchor.Bottom))
    __textbox_anchor_map.add_entry("top-center", int(TextBoxAnchor.TopCentered))
    __textbox_anchor_map.add_entry("middle-center", int(TextBoxAnchor.MiddleCentered))
    __textbox_anchor_map.add_entry("bottom-center", int(TextBoxAnchor.BottomCentered))
    __textbox_anchor_map.add_entry("top-baseline", int(TextBoxAnchor.TopBaseline))
    __textbox_anchor_map.add_entry("bottom-baseline", int(TextBoxAnchor.BottomBaseline))
    __textbox_anchor_map.add_entry("top-center-baseline", int(TextBoxAnchor.TopCenteredBaseline))
    __textbox_anchor_map.add_entry("bottom-center-baseline", int(TextBoxAnchor.BottomCenteredBaseline))

    __layout_flow_map.add_entry("horizontal", int(LayoutFlow.Horizontal))
    __layout_flow_map.add_entry("vertical", int(LayoutFlow.TopToBottom))
    __layout_flow_map.add_entry("vertical-ideographic", int(LayoutFlow.TopToBottomIdeographic))
    __layout_flow_map.add_entry("horizontal-ideographic", int(LayoutFlow.HorizontalIdeographic))

    __callout_type_map.add_entry("oneSegment", int(CalloutType.OneSegment))
    __callout_type_map.add_entry("twoSegment", int(CalloutType.TwoSegment))
    __callout_type_map.add_entry("threeSegment", int(CalloutType.ThreeSegment))
    __callout_type_map.add_entry("rightAngle", int(CalloutType.RightAngle))

    __shadow_type_map.add_entry("single", int(ShadowTypeCore.Offset))
    __shadow_type_map.add_entry("double", int(ShadowTypeCore.Double))
    __shadow_type_map.add_entry("perspective", int(ShadowTypeCore.Rich))
    __shadow_type_map.add_entry("shapeRelative", int(ShadowTypeCore.Shape))
    __shadow_type_map.add_entry("drawingRelative", int(ShadowTypeCore.Drawing))
    __shadow_type_map.add_entry("emboss", int(ShadowTypeCore.EmbossOrEngrave))

    __three_d_render_mode_map.add_entry("solid", int(ThreeDRenderMode.FullRender))
    __three_d_render_mode_map.add_entry("wireFrame", int(ThreeDRenderMode.Wireframe))
    __three_d_render_mode_map.add_entry("boundingCube", int(ThreeDRenderMode.BoundingCube))

    __plane_type_map.add_entry("XY", int(PlaneType.XY))
    __plane_type_map.add_entry("ZX", int(PlaneType.ZX))
    __plane_type_map.add_entry("YZ", int(PlaneType.YZ))

    __line_fill_type_map.add_entry("solid", int(LineFillType.Solid))
    __line_fill_type_map.add_entry("tile", int(LineFillType.Texture))
    __line_fill_type_map.add_entry("pattern", int(LineFillType.Pattern))
    __line_fill_type_map.add_entry("frame", int(LineFillType.Picture))

    __arrow_type_map.add_entry("none", int(ArrowType.None_))
    __arrow_type_map.add_entry("classic", int(ArrowType.Stealth))
    __arrow_type_map.add_entry("block", int(ArrowType.Arrow))
    __arrow_type_map.add_entry("diamond", int(ArrowType.Diamond))
    __arrow_type_map.add_entry("oval", int(ArrowType.Oval))
    __arrow_type_map.add_entry("open", int(ArrowType.Open))

    __arrow_length_map.add_entry("short", int(ArrowLength.Short))
    __arrow_length_map.add_entry("medium", int(ArrowLength.Medium))
    __arrow_length_map.add_entry("long", int(ArrowLength.Long))

    __arrow_width_map.add_entry("narrow", int(ArrowWidth.Narrow))
    __arrow_width_map.add_entry("medium", int(ArrowWidth.Medium))
    __arrow_width_map.add_entry("wide", int(ArrowWidth.Wide))

    __end_cap_map.add_entry("flat", int(EndCap.Flat))
    __end_cap_map.add_entry("square", int(EndCap.Square))
    __end_cap_map.add_entry("round", int(EndCap.Round))

    __shape_line_style_map.add_entry("single", int(ShapeLineStyle.Single))
    __shape_line_style_map.add_entry("thinThin", int(ShapeLineStyle.Double))
    __shape_line_style_map.add_entry("thinThick", int(ShapeLineStyle.ThinThick))
    __shape_line_style_map.add_entry("thickThin", int(ShapeLineStyle.ThickThin))
    __shape_line_style_map.add_entry("thickBetweenThin", int(ShapeLineStyle.Triple))

    __join_style_map.add_entry("round", int(JoinStyle.Round))
    __join_style_map.add_entry("bevel", int(JoinStyle.Bevel))
    __join_style_map.add_entry("miter", int(JoinStyle.Miter))

    __dash_style_map.add_entry("solid", int(DashStyle.Solid))
    __dash_style_map.add_entry("shortDash", int(DashStyle.ShortDash))
    __dash_style_map.add_entry("1 1", int(DashStyle.ShortDot))
    __dash_style_map.add_entry("shortDashDot", int(DashStyle.ShortDashDot))
    __dash_style_map.add_entry("shortDashDotDot", int(DashStyle.ShortDashDotDot))
    __dash_style_map.add_entry("dot", int(DashStyle.Dot))
    __dash_style_map.add_entry("dash", int(DashStyle.Dash))
    __dash_style_map.add_entry("longDash", int(DashStyle.LongDash))
    __dash_style_map.add_entry("dashDot", int(DashStyle.DashDot))
    __dash_style_map.add_entry("longDashDot", int(DashStyle.LongDashDot))
    __dash_style_map.add_entry("longDashDotDot", int(DashStyle.LongDashDotDot))

    __callout_angle_map.add_entry("auto", int(CalloutAngle.Any))
    __callout_angle_map.add_entry("30", int(CalloutAngle.Angle30))
    __callout_angle_map.add_entry("45", int(CalloutAngle.Angle45))
    __callout_angle_map.add_entry("60", int(CalloutAngle.Angle60))
    __callout_angle_map.add_entry("90", int(CalloutAngle.Angle90))

    __callout_drop_type_map.add_entry("top", int(CalloutDropType.Top))
    __callout_drop_type_map.add_entry("center", int(CalloutDropType.Center))
    __callout_drop_type_map.add_entry("bottom", int(CalloutDropType.Bottom))

    for table_index in range(len(__static_init_1_arg_0)):
        __line_style_map.add_entry(__static_init_1_arg_0[table_index], __static_init_1_arg_1[table_index])

    __connection_site_type_map.add_entry("none", int(ConnectionSiteType.None_))
    __connection_site_type_map.add_entry("rect", int(ConnectionSiteType.Rect))
    __connection_site_type_map.add_entry("segments", int(ConnectionSiteType.Segments))
    __connection_site_type_map.add_entry("custom", int(ConnectionSiteType.Custom))

    __text_path_alignment_map.add_entry("left", int(TextPathAlignment.Left))
    __text_path_alignment_map.add_entry("right", int(TextPathAlignment.Right))
    __text_path_alignment_map.add_entry("center", int(TextPathAlignment.Center))
    __text_path_alignment_map.add_entry("justify", int(TextPathAlignment.WordJustify))
    __text_path_alignment_map.add_entry("letter-justify", int(TextPathAlignment.LetterJustify))
    __text_path_alignment_map.add_entry("stretch-justify", int(TextPathAlignment.Stretch))

    __hr_align_map.add_entry("left", int(HorizontalRuleAlignment.Left))
    __hr_align_map.add_entry("center", int(HorizontalRuleAlignment.Center))
    __hr_align_map.add_entry("right", int(HorizontalRuleAlignment.Right))

    __ole_link_type_map.add_entry("Bitmap", int(OleLinkType.Bitmap))
    __ole_link_type_map.add_entry("Html", int(OleLinkType.Html))
    __ole_link_type_map.add_entry("Picture", int(OleLinkType.Picture))
    __ole_link_type_map.add_entry("Rtf", int(OleLinkType.Rtf))
    __ole_link_type_map.add_entry("Text", int(OleLinkType.Text))
    __ole_link_type_map.add_entry("Unicode", int(OleLinkType.Unicode))

    # Names taken from the VML specification; first letters moved to low register.
    # Several names were tested in MS Word.
    # For DOCX other names should be used, defined in ECMA TC 45 5.1.12.10 ST_BlackWhiteMode.
    __bw_mode_map.add_entry("auto", int(BWMode.Automatic))
    __bw_mode_map.add_entry("black", int(BWMode.Black))
    __bw_mode_map.add_entry("blackTextAndLines", int(BWMode.BlackTextLine))
    __bw_mode_map.add_entry("highContrast", int(BWMode.HighContrast))
    __bw_mode_map.add_entry("color", int(BWMode.Color))
    __bw_mode_map.add_entry("grayScale", int(BWMode.GrayScale))
    __bw_mode_map.add_entry("grayOutline", int(BWMode.GrayOutline))
    __bw_mode_map.add_entry("undrawn", int(BWMode.DontShow))
    __bw_mode_map.add_entry("inverseGray", int(BWMode.InverseGray))
    __bw_mode_map.add_entry("lightGrayScale", int(BWMode.LightGrayScale))
    __bw_mode_map.add_entry("white", int(BWMode.White))

    for table_index in range(len(__static_init_2_arg_0)):
        __operation_map.add_entry(__static_init_2_arg_0[table_index], __static_init_2_arg_1[table_index])

    __script_language_map.add_entry("JavaScript", int(ScriptLanguage.JavaScript))

    for table_index in range(len(__static_init_3_arg_0)):
        __path_type_map.add_entry(__static_init_3_arg_0[table_index], __static_init_3_arg_1[table_index])

    __locks_map.add_entry(shapeattr.LockAgainstGrouping, int(DmlLock.NoGroup))
    __locks_map.add_entry(shapeattr.LockAgainstSelect, int(DmlLock.NoSelect))
    __locks_map.add_entry(shapeattr.LockRotation, int(DmlLock.NoRotation))
    __locks_map.add_entry(shapeattr.LockAspectRatio, int(DmlLock.NoChangeAspect))
    __locks_map.add_entry(shapeattr.LockPosition, int(DmlLock.NoMove))
    __locks_map.add_entry(shapeattr.LockVertices, int(DmlLock.NoEditPoints))
    __locks_map.add_entry(shapeattr.LockAdjustHandles, int(DmlLock.NoAdjustHandles))
    __locks_map.add_entry(shapeattr.LockShapeType, int(DmlLock.NoChangeShapeType))
    __locks_map.add_entry(shapeattr.LockAgainstUngrouping, int(DmlLock.NoUngroup))
    __locks_map.add_entry(shapeattr.LockCropping, int(DmlLock.NoCrop))
    __locks_map.add_entry(shapeattr.LockText, int(DmlLock.NoTextEdit))
    # These locks are DML related only.
    __locks_map.add_entry(shapeattr.DmlLockArrowHeads, int(DmlLock.NoChangeArrowheads))
    __locks_map.add_entry(shapeattr.DmlLockResize, int(DmlLock.NoResize))
    __locks_map.add_entry(shapeattr.DmlLockDrillDown, int(DmlLock.NoDrilldown))
    # These locks are VML related only; there are no match in DML.
    # ShapeAttr.AnchorLocked
    # ShapeAttr.OleLocked
    # Vml codes for hatch types were determined experimentally.
    add_to_fill_map("cross", HatchStyle.Cross, 0)
    add_to_fill_map("dashed downward diagonal", HatchStyle.DashedDownwardDiagonal, 708767958)
    add_to_fill_map("dashed horizontal", HatchStyle.DashedHorizontal, -902166618)
    add_to_fill_map("dashed upward diagonal", HatchStyle.DashedUpwardDiagonal, 1943013054)
    add_to_fill_map("dashed vertical", HatchStyle.DashedVertical, 907995120)
    add_to_fill_map("diagonal brick", HatchStyle.DiagonalBrick, 1442594541)
    add_to_fill_map("diagonal cross", HatchStyle.DiagonalCross, 0)
    add_to_fill_map("divot", HatchStyle.Divot, 584574198)
    add_to_fill_map("dark downward diagonal", HatchStyle.DarkDownwardDiagonal, 703509273)
    add_to_fill_map("dark horizontal", HatchStyle.DarkHorizontal, -1645040544)
    add_to_fill_map("dark upward diagonal", HatchStyle.DarkUpwardDiagonal, 1516936182)
    add_to_fill_map("dark vertical", HatchStyle.DarkVertical, -1484066896)
    add_to_fill_map("downward diagonal", HatchStyle.BackwardDiagonal, 0)
    add_to_fill_map("dotted diamond", HatchStyle.DottedDiamond, -738923971)
    add_to_fill_map("dotted grid", HatchStyle.DottedGrid, 1695561988)
    add_to_fill_map("horizontal", HatchStyle.Horizontal, 0)
    add_to_fill_map("horizontal brick", HatchStyle.HorizontalBrick, 1723978230)
    add_to_fill_map("large checker board", HatchStyle.LargeCheckerBoard, 577586775)
    add_to_fill_map("large confetti", HatchStyle.LargeConfetti, 400097116)
    # HatchStyle.LargeGrid has the same integer value as HatchStyle.Cross,
    # so it is skipped here and handled by the converter method below.
    add_to_fill_map("light downward diagonal", HatchStyle.LightDownwardDiagonal, -233870241)
    add_to_fill_map("light horizontal", HatchStyle.LightHorizontal, -2144098250)
    add_to_fill_map("light upward diagonal", HatchStyle.LightUpwardDiagonal, -516687836)
    add_to_fill_map("light vertical", HatchStyle.LightVertical, -1060290979)
    add_to_fill_map("narrow horizontal", HatchStyle.NarrowHorizontal, 811627745)
    add_to_fill_map("narrow vertical", HatchStyle.NarrowVertical, 971821860)
    add_to_fill_map("open diamond", HatchStyle.OutlinedDiamond, -1273002823)
    add_to_fill_map("5%", HatchStyle.Percent05, -612221790)
    add_to_fill_map("10%", HatchStyle.Percent10, -120615383)
    add_to_fill_map("20%", HatchStyle.Percent20, -1500494643)
    add_to_fill_map("25%", HatchStyle.Percent25, 2062819310)
    add_to_fill_map("30%", HatchStyle.Percent30, -1266175546)
    add_to_fill_map("40%", HatchStyle.Percent40, 1597532706)
    add_to_fill_map("50%", HatchStyle.Percent50, 146870144)
    add_to_fill_map("60%", HatchStyle.Percent60, -1074143645)
    add_to_fill_map("70%", HatchStyle.Percent70, 1811227497)
    add_to_fill_map("75%", HatchStyle.Percent75, -69754362)
    add_to_fill_map("80%", HatchStyle.Percent80, 732808692)
    add_to_fill_map("90%", HatchStyle.Percent90, -679324745)
    add_to_fill_map("plaid", HatchStyle.Plaid, -842645683)
    add_to_fill_map("shingle", HatchStyle.Shingle, 1346777725)
    add_to_fill_map("small checker board", HatchStyle.SmallCheckerBoard, -1374783248)
    add_to_fill_map("small confetti", HatchStyle.SmallConfetti, 1379582820)
    add_to_fill_map("small grid", HatchStyle.SmallGrid, -1324759092)
    add_to_fill_map("solid diamond", HatchStyle.SolidDiamond, 1673964194)
    add_to_fill_map("sphere", HatchStyle.Sphere, -1815305409)
    add_to_fill_map("trellis", HatchStyle.Trellis, 1984576894)
    add_to_fill_map("upward diagonal", HatchStyle.ForwardDiagonal, 0)
    add_to_fill_map("vertical", HatchStyle.Vertical, 0)
    add_to_fill_map("wave", HatchStyle.Wave, 652020124)
    add_to_fill_map("wide downward diagonal", HatchStyle.WideDownwardDiagonal, 136926604)
    add_to_fill_map("wide upward diagonal", HatchStyle.WideUpwardDiagonal, 1944184317)
    add_to_fill_map("weave", HatchStyle.Weave, -1278091726)
    add_to_fill_map("zig zag", HatchStyle.ZigZag, -1753090367)

    # Vml shapes uses the "large grid" hatch name instead of "cross".
    add_to_fill_map("large grid", HatchStyle.LargeGrid, -550909115)


_static_init()
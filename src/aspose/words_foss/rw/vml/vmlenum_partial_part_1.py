from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.joinstyle import JoinStyle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.words_foss.model.drawing.core.bwmode import BWMode
    from aspose.words_foss.model.drawing.core.calloutangle import CalloutAngle
    from aspose.words_foss.model.drawing.core.calloutdroptype import CalloutDropType
    from aspose.words_foss.model.drawing.core.connectionsitetype import ConnectionSiteType
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.horizontalrulealignment import HorizontalRuleAlignment
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.drawing.ole.core.olelinktype import OleLinkType
    from aspose.words_foss.model.drawing.core.operation import Operation
    from aspose.words_foss.model.drawing.core.scriptlanguage import ScriptLanguage
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle
    from aspose.words_foss.model.drawing.textpathalignment import TextPathAlignment
    from dotnet.exceptions import InvalidOperationException
else:
    ArrowLength = _lazy_import(globals(), 'ArrowLength', 'aspose.words_foss.model.drawing.arrowlength', 'ArrowLength')
    ArrowType = _lazy_import(globals(), 'ArrowType', 'aspose.words_foss.model.drawing.arrowtype', 'ArrowType')
    ArrowWidth = _lazy_import(globals(), 'ArrowWidth', 'aspose.words_foss.model.drawing.arrowwidth', 'ArrowWidth')
    BWMode = _lazy_import(globals(), 'BWMode', 'aspose.words_foss.model.drawing.core.bwmode', 'BWMode')
    CalloutAngle = _lazy_import(globals(), 'CalloutAngle', 'aspose.words_foss.model.drawing.core.calloutangle', 'CalloutAngle')
    CalloutDropType = _lazy_import(globals(), 'CalloutDropType', 'aspose.words_foss.model.drawing.core.calloutdroptype', 'CalloutDropType')
    ConnectionSiteType = _lazy_import(globals(), 'ConnectionSiteType', 'aspose.words_foss.model.drawing.core.connectionsitetype', 'ConnectionSiteType')
    DashStyle = _lazy_import(globals(), 'DashStyle', 'aspose.words_foss.model.drawing.dashstyle', 'DashStyle')
    EndCap = _lazy_import(globals(), 'EndCap', 'aspose.words_foss.model.drawing.endcap', 'EndCap')
    HorizontalRuleAlignment = _lazy_import(globals(), 'HorizontalRuleAlignment', 'aspose.words_foss.model.drawing.horizontalrulealignment', 'HorizontalRuleAlignment')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    OleLinkType = _lazy_import(globals(), 'OleLinkType', 'aspose.words_foss.model.drawing.ole.core.olelinktype', 'OleLinkType')
    Operation = _lazy_import(globals(), 'Operation', 'aspose.words_foss.model.drawing.core.operation', 'Operation')
    ScriptLanguage = _lazy_import(globals(), 'ScriptLanguage', 'aspose.words_foss.model.drawing.core.scriptlanguage', 'ScriptLanguage')
    ShapeLineStyle = _lazy_import(globals(), 'ShapeLineStyle', 'aspose.words_foss.model.drawing.shapelinestyle', 'ShapeLineStyle')
    TextPathAlignment = _lazy_import(globals(), 'TextPathAlignment', 'aspose.words_foss.model.drawing.textpathalignment', 'TextPathAlignment')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


def arrow_length_to_vml(value: ArrowLength) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__arrow_length_map.get_value(int(value), "")


def arrow_type_to_vml(value: ArrowType) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__arrow_type_map.get_value(int(value), "")


def arrow_width_to_vml(value: ArrowWidth) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__arrow_width_map.get_value(int(value), "")


def bw_mode_to_vml(value: BWMode) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__bw_mode_map.get_value(int(value), "")


def callout_angle_to_vml(value: CalloutAngle) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__callout_angle_map.get_value(int(value), "")


def callout_drop_type_to_vml(value: CalloutDropType) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__callout_drop_type_map.get_value(int(value), "")


def connection_site_type_to_vml(value: ConnectionSiteType) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__connection_site_type_map.get_value(int(value), "")


def dash_style_to_vml(value: DashStyle) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__dash_style_map.get_value(int(value), "")


def end_cap_to_vml(value: EndCap) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__end_cap_map.get_value(int(value), "")


def hr_align_to_vml(value: HorizontalRuleAlignment) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__hr_align_map.get_value(int(value), "")


def join_style_to_vml(value: JoinStyle) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__join_style_map.get_value(int(value), "")


def line_style_to_vml(value: LineStyle) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__line_style_map.get_value(int(value), "")


def ole_link_type_to_vml(value: OleLinkType) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__ole_link_type_map.get_value(int(value), "")


def operation_to_vml(value: Operation) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__operation_map.get_value(int(value), "")


@overload
def script_language_to_vml(value: ScriptLanguage, /) -> str: ...
@overload
def script_language_to_vml(value: object, /) -> str: ...
def script_language_to_vml(value: ScriptLanguage | object, /) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    if isinstance(value, ScriptLanguage):
        return vmlenum.__script_language_map.get_value(int(value), "")
    # "JavaScript" is a default value.
    if value is None:
        return "JavaScript"
    if type(value) is not int:
        raise InvalidOperationException("Invalid value for script language attribute.")
    return script_language_to_vml(ScriptLanguage(value))


def shape_line_style_to_vml(value: ShapeLineStyle) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__shape_line_style_map.get_value(int(value), "")


def text_path_alignment_to_vml(value: TextPathAlignment) -> str:
    from aspose.words_foss.rw.vml import vmlenum
    return vmlenum.__text_path_alignment_map.get_value(int(value), "")


def vml_to_arrow_length(value: str) -> ArrowLength:
    from aspose.words_foss.rw.vml import vmlenum
    return ArrowLength(vmlenum.__arrow_length_map.get_value(value, int(ArrowLength.Medium)))


def vml_to_arrow_type(value: str) -> ArrowType:
    from aspose.words_foss.rw.vml import vmlenum
    return ArrowType(vmlenum.__arrow_type_map.get_value(value, int(ArrowType.None_)))


def vml_to_arrow_width(value: str) -> ArrowWidth:
    from aspose.words_foss.rw.vml import vmlenum
    return ArrowWidth(vmlenum.__arrow_width_map.get_value(value, int(ArrowWidth.Medium)))


def vml_to_bw_mode(value: str) -> BWMode:
    from aspose.words_foss.rw.vml import vmlenum
    return BWMode(vmlenum.__bw_mode_map.get_value(value, int(BWMode.Automatic)))


def vml_to_callout_angle(value: str) -> CalloutAngle:
    from aspose.words_foss.rw.vml import vmlenum
    return CalloutAngle(vmlenum.__callout_angle_map.get_value(value, int(CalloutAngle.Any)))


def vml_to_callout_drop_type(value: str) -> CalloutDropType:
    from aspose.words_foss.rw.vml import vmlenum
    return CalloutDropType(vmlenum.__callout_drop_type_map.get_value(value, int(CalloutDropType.Specified)))


def vml_to_connection_site_type(value: str) -> ConnectionSiteType:
    from aspose.words_foss.rw.vml import vmlenum
    return ConnectionSiteType(vmlenum.__connection_site_type_map.get_value(value, int(ConnectionSiteType.None_)))


def vml_to_dash_style(value: str) -> DashStyle:
    from aspose.words_foss.rw.vml import vmlenum
    return DashStyle(vmlenum.__dash_style_map.get_value(value, int(DashStyle.Solid)))


def vml_to_end_cap(value: str) -> EndCap:
    from aspose.words_foss.rw.vml import vmlenum
    return EndCap(vmlenum.__end_cap_map.get_value(value, int(EndCap.Flat)))


def vml_to_hr_align(value: str) -> HorizontalRuleAlignment:
    from aspose.words_foss.rw.vml import vmlenum
    return HorizontalRuleAlignment(vmlenum.__hr_align_map.get_value(value, int(HorizontalRuleAlignment.Left)))


def vml_to_join_style(value: str) -> JoinStyle:
    from aspose.words_foss.rw.vml import vmlenum
    return JoinStyle(vmlenum.__join_style_map.get_value(value, int(JoinStyle.Round)))


def vml_to_line_style(value: str) -> LineStyle:
    from aspose.words_foss.rw.vml import vmlenum
    return LineStyle(vmlenum.__line_style_map.get_value(value, int(LineStyle.None_)))


def vml_to_ole_link_type(value: str) -> OleLinkType:
    from aspose.words_foss.rw.vml import vmlenum
    return OleLinkType(vmlenum.__ole_link_type_map.get_value(value, int(OleLinkType.Default)))


def vml_to_operation(value: str) -> Operation:
    from aspose.words_foss.rw.vml import vmlenum
    return Operation(vmlenum.__operation_map.get_value(value, int(Operation.Sum)))


def vml_to_script_language(value: str) -> ScriptLanguage:
    from aspose.words_foss.rw.vml import vmlenum
    return ScriptLanguage(vmlenum.__script_language_map.get_value(value, int(ScriptLanguage.None_)))


def vml_to_shape_line_style(value: str) -> ShapeLineStyle:
    from aspose.words_foss.rw.vml import vmlenum
    return ShapeLineStyle(vmlenum.__shape_line_style_map.get_value(value, int(ShapeLineStyle.Single)))


def vml_to_text_path_alignment(value: str) -> TextPathAlignment:
    from aspose.words_foss.rw.vml import vmlenum
    return TextPathAlignment(vmlenum.__text_path_alignment_map.get_value(value, int(TextPathAlignment.Left)))
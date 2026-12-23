"""Fast paths of the port's readers of the theme colours, fills and lines."""
from __future__ import annotations

from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_nodes, _fast_styles

_DECLINED = _fast_paths.DECLINED
_next_child = _fast_paths.next_child
_simple_number = _fast_paths.simple_number
_on_element = _fast_styles._on_element

_bound = False
_DmlColorReader = _DmlFillReader = _DmlOutlineReader = _DocxThemeReader = _DmlReaderBase = None
_DmlHexRgbColor = _DmlSchemeColor = _DmlPlaceholderColor = _DmlSystemColor = _DmlPresetColor = None
_DmlSolidFill = _DmlNoFill = _DmlGradientStop = _DmlLinearGradient = _DmlAngle = _EffectStyle = None
_from_string = _from_percent_or_dml_percent = _theme_from_string = None
_olm = _trm = None
_PERCENT_MODIFIERS: dict = {}
_PLAIN_MODIFIERS: dict = {}
_COLOR_KINDS = ("hslClr", "prstClr", "schemeClr", "scrgbClr", "srgbClr", "sysClr")
_SCHEME_NAMES = frozenset(("accent1", "accent2", "accent3", "accent4", "accent5", "accent6", "dk1", "dk2",
                           "folHlink", "hlink", "lt1", "lt2"))
_OUTLINE_FILLS = frozenset(("gradFill", "pattFill", "noFill", "solidFill"))


def _bind() -> None:
    """Take the port's classes and functions (first call)."""
    global _bound, _DmlColorReader, _DmlFillReader, _DmlOutlineReader, _DocxThemeReader, _DmlReaderBase
    global _DmlHexRgbColor, _DmlSchemeColor, _DmlPlaceholderColor, _DmlSystemColor, _DmlPresetColor
    global _DmlSolidFill, _DmlNoFill, _DmlGradientStop, _DmlLinearGradient, _DmlAngle, _EffectStyle
    global _from_string, _from_percent_or_dml_percent, _theme_from_string, _olm, _trm
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers import (
        dmlalpha, dmlalphamodulation, dmlalphaoffset, dmlblue, dmlbluemodulation, dmlblueoffset, dmlcomplement,
        dmlgamma, dmlgray, dmlgreen, dmlgreenmodulation, dmlgreenoffset, dmlhuemodulation, dmlinverse,
        dmlinversegamma, dmlluminance, dmlluminancemodulation, dmlluminanceoffset, dmlred, dmlredmodulation,
        dmlredoffset, dmlsaturation, dmlsaturationmodulation, dmlsaturationoffset, dmlshade, dmltint)
    from aspose.words_foss.rw.dml.reader import dmlcolorreader, dmlfillreader, dmloutlinereader
    from aspose.words_foss.rw.docx.reader import docxthemereader
    c, f = dmlcolorreader, dmlfillreader
    _DmlColorReader, _DmlFillReader, _DmlOutlineReader = c.DmlColorReader, f.DmlFillReader, \
        dmloutlinereader.DmlOutlineReader
    _DocxThemeReader, _DmlReaderBase = docxthemereader.DocxThemeReader, c.DmlReaderBase
    _DmlHexRgbColor, _DmlSchemeColor, _DmlPlaceholderColor = c.DmlHexRgbColor, c.DmlSchemeColor, \
        c.DmlPlaceholderColor
    _DmlSystemColor, _DmlPresetColor, _from_string = c.DmlSystemColor, c.DmlPresetColor, c.from_string
    _DmlSolidFill, _DmlNoFill, _DmlGradientStop = f.DmlSolidFill, f.DmlNoFill, f.DmlGradientStop
    _DmlLinearGradient, _DmlAngle = f.DmlLinearGradient, f.DmlAngle
    _EffectStyle, _theme_from_string = docxthemereader.EffectStyle, docxthemereader.themecolorconverter.from_string
    _from_percent_or_dml_percent = dmlpercentageutil.from_percent_or_dml_percent
    _olm, _trm = dmloutlinereader, docxthemereader
    _PERCENT_MODIFIERS.update({
        "alpha": dmlalpha.DmlAlpha, "alphaMod": dmlalphamodulation.DmlAlphaModulation,
        "alphaOff": dmlalphaoffset.DmlAlphaOffset, "blue": dmlblue.DmlBlue,
        "blueMod": dmlbluemodulation.DmlBlueModulation, "blueOff": dmlblueoffset.DmlBlueOffset,
        "green": dmlgreen.DmlGreen, "greenMod": dmlgreenmodulation.DmlGreenModulation,
        "greenOff": dmlgreenoffset.DmlGreenOffset, "hueMod": dmlhuemodulation.DmlHueModulation,
        "lum": dmlluminance.DmlLuminance, "lumMod": dmlluminancemodulation.DmlLuminanceModulation,
        "lumOff": dmlluminanceoffset.DmlLuminanceOffset, "red": dmlred.DmlRed,
        "redMod": dmlredmodulation.DmlRedModulation, "redOff": dmlredoffset.DmlRedOffset,
        "sat": dmlsaturation.DmlSaturation, "satMod": dmlsaturationmodulation.DmlSaturationModulation,
        "satOff": dmlsaturationoffset.DmlSaturationOffset, "shade": dmlshade.DmlShade, "tint": dmltint.DmlTint})
    _PLAIN_MODIFIERS.update({"comp": dmlcomplement.DmlComplement, "gamma": dmlgamma.DmlGamma,
                             "gray": dmlgray.DmlGray, "inv": dmlinverse.DmlInverse,
                             "invGamma": dmlinversegamma.DmlInverseGamma})
    _bound = True


def _xml(xml_reader):
    """``_fast_styles._on_element`` after binding this module."""
    if not _bound:
        _bind()
    return _on_element(xml_reader)


def _first(inner, name: str, default):
    """``read_attribute(name, default)`` from the element."""
    for a in inner._attrs:
        if a.local == name:
            return a.value
    return default


def _percent(v: str, ci) -> float:
    """``from_percent_or_dml_percent(v, ci)``."""
    if _simple_number(v) is not None:
        return float(v) / 100000.0
    return _from_percent_or_dml_percent(v, ci)


def read_color_value(reader, complianceInfo):
    """Fast path of ``DmlColorReader.read(reader, complianceInfo)``."""
    inner = _xml(reader)
    if inner is None:
        return _DECLINED
    name = inner._local
    if name == "srgbClr":
        color = _DmlHexRgbColor()
        color.value = _first(inner, "val", "")
        color.color_index = _first(inner, "legacySpreadsheetColorIndex", None)
    elif name == "schemeClr":
        value = _first(inner, "val", "")
        if value == "phClr":
            color = _DmlPlaceholderColor()
        else:
            color = _DmlSchemeColor()
            color.value = _from_string(value)
    elif name == "sysClr":
        color = _DmlSystemColor()
        color.value = _first(inner, "val", "")
        color.last_color = _first(inner, "lastClr", "")
    elif name == "prstClr":
        color = _DmlPresetColor()
        color.value = _first(inner, "val", "")
    elif name == "hslClr":
        return _DmlColorReader(reader, complianceInfo).read_hsl_color()
    elif name == "scrgbClr":
        return _DmlColorReader(reader, complianceInfo).read_percentage_rgb_color()
    else:
        _DmlReaderBase.warn_unexpected_and_ignore_element(reader)
        return None
    color.color_modifiers = _DmlColorReader(reader, complianceInfo)._read_modifier_list()
    return color


def read_percentage_based_modifier(color_reader, modifier):
    """Fast path of ``DmlColorReader.read_percentage_based_modifier``."""
    if not _bound:
        _bind()
    if type(color_reader) is not _DmlColorReader:
        return _DECLINED
    inner = _on_element(color_reader._DmlColorReader__reader)
    if inner is None:
        return _DECLINED
    modifier.value = _percent(_first(inner, "val", ""), color_reader._DmlColorReader__compliance_info)
    return modifier


def read_modifier_list(color_reader):
    """Fast path of ``DmlColorReader._read_modifier_list``."""
    if not _bound:
        _bind()
    if type(color_reader) is not _DmlColorReader:
        return _DECLINED
    xml_reader = color_reader._DmlColorReader__reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    modifiers = []
    percent = _PERCENT_MODIFIERS
    plain = _PLAIN_MODIFIERS
    tag_name = inner._local
    while _next_child(inner, tag_name):
        name = inner._local
        cls = percent.get(name)
        if cls is not None:
            modifier = cls()
            result = read_percentage_based_modifier(color_reader, modifier)
            if result is _DECLINED:
                result = color_reader._read_percentage_based_modifier_port(modifier)
            modifiers.append(result)
            continue
        cls = plain.get(name)
        if cls is not None:
            modifiers.append(cls())
        elif name == "hue":
            color_reader.read_hue(modifiers)
        elif name == "hueOff":
            color_reader.read_hue_offset(modifiers)
        else:
            _DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
    return modifiers


def read_color(reader, complianceInfo):
    """Fast path of ``DmlColorReader.read_color(reader, complianceInfo)``."""
    inner = _xml(reader)
    if inner is None:
        return _DECLINED
    result = None
    tag_name = inner._local
    kinds = _COLOR_KINDS
    while _next_child(inner, tag_name):
        if inner._local in kinds:
            tmp = _DmlColorReader.read(reader, complianceInfo)
            if tmp is not None:
                result = tmp
        else:
            _DmlReaderBase.warn_unexpected_and_ignore_element(reader)
    return result


def _theme_reader(theme_reader):
    """The XML reader of *theme_reader* (exactly ``DocxThemeReader``) when B may take it, else None."""
    if not _bound:
        _bind()
    if type(theme_reader) is not _DocxThemeReader:
        return None, None
    xml_reader = theme_reader.xml_reader
    return xml_reader, _on_element(xml_reader)


def read_child_color(reader, complianceInfo):
    """Fast path of ``DocxThemeReader.read_child_color(reader, complianceInfo)``."""
    inner = _xml(reader)
    if inner is None:
        return _DECLINED
    if not _next_child(inner, inner._local):
        return None
    return _DmlColorReader.read(reader, complianceInfo)


def read_color_scheme(theme_reader, theme):
    """Fast path of ``DocxThemeReader.read_color_scheme``."""
    xml_reader, inner = _theme_reader(theme_reader)
    if inner is None:
        return _DECLINED
    theme.color_scheme.name = _first(inner, "name", "")
    names = _SCHEME_NAMES
    while _next_child(inner, "clrScheme"):
        color = None
        color_name = inner._local
        if color_name in names:
            color = _DocxThemeReader.read_child_color(xml_reader, theme_reader.compliance_info)
        elif color_name == "extLst":
            if not inner._empty:
                theme_reader.warn_not_supported_and_ignore_element(xml_reader)
        else:
            theme_reader.warn_unexpected_and_ignore_element(xml_reader)
        if color is not None:
            theme.color_scheme.add_color(color, _theme_from_string(color_name))
    return None


_FORMAT_LISTS = {"bgFillStyleLst": "read_background_fill_style_list", "fillStyleLst": "read_fill_style_list",
                 "lnStyleLst": "read_line_style_list", "effectStyleLst": "read_effect_style_list"}


def read_format_scheme(theme_reader, theme):
    """Fast path of ``DocxThemeReader.read_format_scheme``."""
    xml_reader, inner = _theme_reader(theme_reader)
    if inner is None:
        return _DECLINED
    theme.format_scheme.name = _first(inner, "name", "")
    lists = _FORMAT_LISTS
    while _next_child(inner, "fmtScheme"):
        method = lists.get(inner._local)
        if method is not None:
            getattr(theme_reader, method)(theme.format_scheme)
        else:
            theme_reader.warn_unexpected_and_ignore_element(xml_reader)
    return None


def _style_list(theme_reader, parent: str, add: str, read_outline: bool):
    """The port's loop of a fill or line style list."""
    xml_reader, inner = _theme_reader(theme_reader)
    if inner is None:
        return _DECLINED
    document_reader = theme_reader._DocxThemeReader__document_reader
    read = _DmlOutlineReader.read if read_outline else _DmlFillReader.read
    while _next_child(inner, parent):
        item = read(document_reader)
        if item is not None:
            add(item)
    return None


def read_fill_style_list(theme_reader, formatScheme):
    """Fast path of ``DocxThemeReader.read_fill_style_list``."""
    return _style_list(theme_reader, "fillStyleLst", formatScheme.add_fill_style, False)


def read_background_fill_style_list(theme_reader, formatScheme):
    """Fast path of ``DocxThemeReader.read_background_fill_style_list``."""
    return _style_list(theme_reader, "bgFillStyleLst", formatScheme.add_background_fill_style, False)


def read_line_style_list(theme_reader, formatScheme):
    """Fast path of ``DocxThemeReader.read_line_style_list``."""
    return _style_list(theme_reader, "lnStyleLst", formatScheme.add_line_style, True)


def read_effect_style_list(theme_reader, formatScheme):
    """Fast path of ``DocxThemeReader.read_effect_style_list``."""
    xml_reader, inner = _theme_reader(theme_reader)
    if inner is None:
        return _DECLINED
    while _next_child(inner, "effectStyleLst"):
        effect_style = _EffectStyle()
        theme_reader.read_effect_style(effect_style)
        formatScheme.add_effect_style(effect_style)
    return None


def read_effect_style(theme_reader, effectStyle):
    """Fast path of ``DocxThemeReader.read_effect_style``."""
    xml_reader, inner = _theme_reader(theme_reader)
    if inner is None:
        return _DECLINED
    document_reader = theme_reader._DocxThemeReader__document_reader
    m = _trm
    while _next_child(inner, "effectStyle"):
        local = inner._local
        if local == "effectLst":
            effectStyle.effects = m.DmlShapeEffectReader.read_effects(document_reader, True, False)
        elif local == "scene3d":
            effectStyle.scene_3_d_properties = m.DmlScene3DReader.read_scene_3_d_properties(
                document_reader, True, theme_reader.compliance_info)
        elif local == "sp3d":
            effectStyle.shape_3_d_properties = m.DmlScene3DReader.read_shape_3_d_properties(
                document_reader, True, theme_reader.compliance_info)
        elif local == "effectDag":
            effectStyle.effects = m.DmlShapeEffectReader.read_effects(document_reader, True, True)
        else:
            theme_reader.warn_unexpected_and_ignore_element(xml_reader)
    return None


def _fill_reader(fill_reader):
    """The XML reader of *fill_reader* (exactly ``DmlFillReader``) and its ``XmlTextReader`` when B may take them."""
    if not _bound:
        _bind()
    if type(fill_reader) is not _DmlFillReader:
        return None, None
    xml_reader = fill_reader.xml_reader
    return xml_reader, _on_element(xml_reader)


def read_fill(reader):
    """Fast path of ``DmlFillReader.read(reader)``."""
    xml_reader = reader.xml_reader
    inner = _xml(xml_reader)
    if inner is None:
        return _DECLINED
    local = inner._local
    if local == "solidFill":
        fill_color = _DmlColorReader.read_color(xml_reader, reader.compliance_info)
        if fill_color is None:
            return None
        fill = _DmlSolidFill()
        fill.color = fill_color
        return fill
    if local == "noFill":
        return _DmlNoFill()
    if local == "gradFill":
        return _DmlFillReader(reader).read_gradient_fill()
    if local == "blipFill":
        return _DmlFillReader(reader).read_blip_fill()
    if local == "pattFill":
        return _DmlFillReader(reader).read_pattern_fill()
    if local == "grpFill":
        return _DmlFillReader.read_group_fill()
    _DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
    return None


def read_gradient_fill_child(fill_reader, fill):
    """Fast path of ``DmlFillReader.read_gradient_fill_child``."""
    xml_reader, inner = _fill_reader(fill_reader)
    if inner is None:
        return _DECLINED
    while _next_child(inner, "gradFill"):
        local = inner._local
        if local == "gsLst":
            fill.gradient_stops = fill_reader.read_gradient_stops()
        elif local == "lin":
            gradient = read_linear_gradient(fill_reader)
            fill.gradient = fill_reader._read_linear_gradient_port() if gradient is _DECLINED else gradient
        elif local == "path":
            fill.gradient = fill_reader.read_path_gradient()
        elif local == "tileRect":
            fill.tile_rectangle = fill_reader.read_percentage_offset_rectangle()
        else:
            _DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
    return None


def read_gradient_stops(fill_reader):
    """Fast path of ``DmlFillReader.read_gradient_stops``."""
    xml_reader, inner = _fill_reader(fill_reader)
    if inner is None:
        return _DECLINED
    gradient_stops = []
    while _next_child(inner, "gsLst"):
        if inner._local == "gs":
            gs = read_gradient_stop(fill_reader)
            if gs is _DECLINED:
                gs = fill_reader._read_gradient_stop_port()
            gs.original_order = len(gradient_stops)
            gradient_stops.append(gs)
        else:
            _DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
    return gradient_stops


def read_gradient_stop(fill_reader):
    """Fast path of ``DmlFillReader.read_gradient_stop``."""
    xml_reader, inner = _fill_reader(fill_reader)
    if inner is None:
        return _DECLINED
    gradient_stop = _DmlGradientStop()
    gradient_stop.position = _percent(_first(inner, "pos", ""), fill_reader.compliance_info)
    gradient_stop.color = _DmlColorReader.read_color(xml_reader, fill_reader.compliance_info)
    return gradient_stop


def read_linear_gradient(fill_reader):
    """Fast path of ``DmlFillReader.read_linear_gradient``."""
    xml_reader, inner = _fill_reader(fill_reader)
    if inner is None:
        return _DECLINED
    fill = _DmlLinearGradient()
    angle = _fast_nodes.read_double_attribute(xml_reader, "ang", 0.0)
    if angle is _DECLINED:
        angle = xml_reader._nrx_read_double_attribute_port("ang", 0.0)
    fill.angle = _DmlAngle(angle)
    scaled = _fast_nodes.read_bool_attribute(xml_reader, "scaled", False)
    if scaled is _DECLINED:
        scaled = xml_reader._nrx_read_bool_attribute_port("scaled", False)
    fill.is_scaled = scaled
    return fill


def read_outline_child_tags(outline_reader, outline):
    """Fast path of ``DmlOutlineReader.read_child_tags``."""
    if not _bound:
        _bind()
    if type(outline_reader) is not _DmlOutlineReader:
        return _DECLINED
    xml_reader = outline_reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    m = _olm
    document_reader = outline_reader._DmlOutlineReader__document_reader
    element_name = inner._local
    is_text = element_name == "textOutline"
    fills = _OUTLINE_FILLS
    while _next_child(inner, element_name):
        tag = inner._local
        if tag in fills:
            if is_text:
                outline.fill = _DmlFillReader.read_text_outline_fill(document_reader)
            else:
                outline.fill = _DmlFillReader.read(document_reader)
        elif tag == "prstDash":
            outline.dash = outline_reader.read_preset_dash()
        elif tag == "miter":
            outline_reader.read_miter(outline)
        elif tag == "round":
            outline.line_join_style = m.JoinStyle.Round
        elif tag == "bevel":
            outline.line_join_style = m.JoinStyle.Bevel
        elif tag == "custDash":
            outline.dash = outline_reader.read_custom_dash()
        elif tag == "headEnd":
            outline.head_line_end_style = m.DmlHeadLineEndStyle()
            outline_reader.read_line_end_style(outline.head_line_end_style)
        elif tag == "tailEnd":
            outline.tail_line_end_style = m.DmlTailLineEndStyle()
            outline_reader.read_line_end_style(outline.tail_line_end_style)
        elif tag == "extLst":
            outline.extensions = m.DmlExtensionListReader.read(document_reader)
        else:
            _DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
    return None

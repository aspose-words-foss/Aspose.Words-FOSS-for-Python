"""Fast paths of the port's DOCX node readers."""
from __future__ import annotations

import re

from aspose.foundation import _fast_paths

_DocxXmlReader = None
_XmlTextReader = None
_Border = None
_DrColor = None
_EMPTY_COLOR = None
_NONE = None
_docx_to_line_style = None
_xml_to_color = None
_Shading = None
_xml_to_texture_index = None
_border_template: dict = {}
_shading_template: dict = {}
_line_styles: dict = {}
_M_TEXTURE: dict = {}

_MISS = object()
_MEMO_LIMIT = 4096

_INT9 = re.compile(r"[+-]?[0-9]{1,9}", re.ASCII).fullmatch
_HEX6 = re.compile(r"[0-9A-Fa-f]{6}", re.ASCII).fullmatch
# NrxXmlReader.xml_to_bool: the values it reads without raising.
_ON_OFF = {"on": True, "1": True, "true": True, "t": True,
           "off": False, "0": False, "false": False, "f": False, "00": False}
_BORDER_STRINGS = frozenset(("themeColor", "themeShade", "themeTint"))


_NrxXmlReader = None
_AttrBoolEx = None
_nrx_types: dict = {}
_DECLINED = _fast_paths.DECLINED
_element_attribute = _fast_paths.element_attribute
_NRX_SELF_CALLS = ("read_attribute", "read_val", "xml_to_bool", "convert_universal_measure")


def _bind():
    """Take the port's classes and tables (first call)."""
    global _DocxXmlReader, _XmlTextReader, _Border, _DrColor, _EMPTY_COLOR, _NONE, _docx_to_line_style
    global _border_template, _xml_to_color, _Shading, _xml_to_texture_index, _shading_template
    from dotnet.xml.xmltextreader import XmlTextReader
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.borders.border import Border
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.borders.shading import Shading
    from aspose.words_foss.model.nrx import docxenum, nrxxmlutil
    from aspose.words_foss.model.styles import styleconvertutil
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    _border_template = dict(Border().__dict__)
    _shading_template = dict(Shading().__dict__)
    _XmlTextReader, _Border, _DrColor, _EMPTY_COLOR, _NONE = XmlTextReader, Border, DrColor, DrColor.Empty, \
        LineStyle.None_
    _docx_to_line_style = docxenum.docx_to_line_style
    _xml_to_color, _Shading = nrxxmlutil.xml_to_color, Shading
    _xml_to_texture_index = styleconvertutil.xml_to_texture_index
    _DocxXmlReader = DocxXmlReader
    return DocxXmlReader


def _remember(memory: dict, conversion, value):
    """``conversion(value)``, remembered for a pure conversion with shared results."""
    result = conversion(value)
    if len(memory) < _MEMO_LIMIT:
        memory[value] = result
    return result


_FRESH = object()   # in a memory of remember_shared: the conversion gives a new object for that value each time


def remember_shared(memory: dict, conversion, value):
    """``conversion(value)``, remembered when the result is a shared object."""
    result = conversion(value)
    if len(memory) < _MEMO_LIMIT:
        memory[value] = result if conversion(value) is result else _FRESH
    return result


def shared_value(memory: dict, conversion, value):
    """The result of ``conversion(value)`` through a memory of ``remember_shared`` (lookup, then the conversion)."""
    result = memory.get(value, _MISS)
    if result is _MISS:
        return remember_shared(memory, conversion, value)
    if result is _FRESH:
        return conversion(value)
    return result


def new_color(argb: int):
    """A new ``DrColor`` with that ARGB (signed 32-bit)."""
    color = _DrColor.__new__(_DrColor)
    color.__dict__["_DrColor__argb"] = argb
    return color


def color_value(v: str):
    """``nrxxmlutil.xml_to_color(v)`` (bound by ``_bind``)."""
    if v == "auto":
        return _EMPTY_COLOR
    if _HEX6(v) is not None:
        return new_color(int(v, 16) - 0x1000000)
    return _xml_to_color(v)


def _line_style(value: str):
    """``DocxXmlReader.read_line_style`` for *value*."""
    style = _docx_to_line_style(value)
    if type(style)._value2member_map_.get(style._value_) is style:
        _line_styles[value] = style
    return style


def read_border(reader):
    """Fast path of ``NrxXmlReader.read_border``."""
    if type(reader) is not _DocxXmlReader:
        if _DocxXmlReader is not None or type(reader) is not _bind():
            return None
    inner = reader._AnyXmlReader__reader
    if type(inner) is not _XmlTextReader or inner._view is not None or inner._at != -1:
        return None
    attrs = inner._attrs
    for a in attrs:
        if a.prefix == "xmlns":
            return None
        n = a.local
        if n == "val":
            continue
        if n == "sz" or n == "space":
            if _INT9(a.value) is None:
                return None
        elif n == "color":
            if a.value != "auto" and _HEX6(a.value) is None:
                return None
        elif n == "shadow" or n == "frame":
            if a.value not in _ON_OFF:
                return None
        elif n not in _BORDER_STRINGS:
            return None

    border = _Border.__new__(_Border)
    d = border.__dict__
    d.update(_border_template)
    is_auto = True
    i = -1
    for a in attrs:
        i += 1
        n = a.local
        v = a.value
        if n == "val":
            if v == "nil":
                inner._at = i
                inner._view = a
                return _Border.create_nil_border()
            style = _line_styles.get(v)
            if style is None:
                style = _line_style(v)
            d["_Border__line_style"] = style
            if style == _NONE:
                d["_Border__raw_line_width"] = 0
        elif n == "sz":
            d["_Border__raw_line_width"] = int(v)
        elif n == "space":
            d["_Border__raw_distance_from_text"] = int(v)
        elif n == "color":
            if v == "auto":
                is_auto = True
                d["_Border__color"] = _DrColor.Empty
            else:
                is_auto = False
                color = _DrColor.__new__(_DrColor)
                color.__dict__["_DrColor__argb"] = int(v, 16) - 0x1000000
                d["_Border__color"] = color
        elif n == "shadow":
            d["_Border__shadow"] = _ON_OFF[v]
        elif n == "frame":
            d["_Border__frame"] = _ON_OFF[v]
        elif n == "themeColor":
            d["_Border__theme_color"] = v
        elif n == "themeShade":
            d["_Border__theme_shade"] = v
        else:
            d["_Border__theme_tint"] = v
    if attrs:
        inner._at = i
        inner._view = attrs[i]
    if not is_auto and d["_Border__line_style"] == _NONE:
        d["_Border__is_nil"] = True
    return border


_SHADING_STRINGS = {"themeColor": "_Shading__theme_color", "themeShade": "_Shading__theme_shade",
                    "themeTint": "_Shading__theme_tint", "themeFill": "_Shading__theme_fill",
                    "themeFillShade": "_Shading__theme_fill_shade", "themeFillTint": "_Shading__theme_fill_tint"}
_SHADING_COLORS = {"color": "_Shading__foreground_pattern_color", "fill": "_Shading__background_pattern_color"}
_SHADING_ATTRS = frozenset(("val", *_SHADING_COLORS, *_SHADING_STRINGS))


def read_shading(reader):
    """Fast path of ``NrxXmlReader.read_shading``."""
    if type(reader) is not _DocxXmlReader:
        if _DocxXmlReader is not None or type(reader) is not _bind():
            return None
    inner = reader._AnyXmlReader__reader
    if type(inner) is not _XmlTextReader or inner._view is not None or inner._at != -1:
        return None
    attrs = inner._attrs
    for a in attrs:
        if a.local not in _SHADING_ATTRS and a.prefix != "xmlns":
            return None

    shading = _Shading.__new__(_Shading)
    d = shading.__dict__
    d.update(_shading_template)
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        n = a.local
        if n == "val":
            v = a.value
            texture = _M_TEXTURE.get(v, _MISS)
            if texture is _MISS:
                texture = _remember(_M_TEXTURE, _xml_to_texture_index, v)
            d["_Shading__texture"] = texture
        else:
            field = _SHADING_COLORS.get(n)
            if field is None:
                d[_SHADING_STRINGS[n]] = a.value
            else:
                v = a.value
                if v == "auto":
                    d[field] = _EMPTY_COLOR
                elif _HEX6(v) is not None:
                    color = _DrColor.__new__(_DrColor)
                    color.__dict__["_DrColor__argb"] = int(v, 16) - 0x1000000
                    d[field] = color
                else:
                    inner._at = i
                    inner._view = a
                    d[field] = _xml_to_color(v)
    if attrs:
        inner._at = i
        inner._view = attrs[i]
    return shading


def _nrx_ok(t: type) -> bool:
    """Whether the one-attribute readers may take readers of class *t*."""
    global _NrxXmlReader, _AttrBoolEx
    ok = _nrx_types.get(t)
    if ok is None:
        if _NrxXmlReader is None:
            from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
            from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
            _NrxXmlReader, _AttrBoolEx = NrxXmlReader, AttrBoolEx
        base = _NrxXmlReader
        ok = _nrx_types[t] = issubclass(t, base) and all(getattr(t, n) is getattr(base, n) for n in _NRX_SELF_CALLS)
    return ok


def _xml_int(v: str):
    """``formatterpal.xml_to_int(v)`` for a simple number, else None."""
    if _INT9(v) is not None:
        return int(v)
    if _fast_paths.simple_number(v) is None:
        return None
    return ((int(float(v)) + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _name_default(args):
    """(local name, default) of ``read_*_attribute(*args)`` of ``NrxXmlReader``."""
    n = len(args)
    if n == 2:
        return args
    if n == 1:
        return "val", args[0]
    return None


def read_bool_ex_val(reader):
    """Fast path of ``NrxXmlReader.read_bool_ex_val``."""
    if _nrx_types.get(type(reader)) is not True and not _nrx_ok(type(reader)):
        return _DECLINED
    v = _element_attribute(reader, "val", None)
    if v is _DECLINED:
        return _DECLINED
    if not v:
        return _AttrBoolEx.True_
    b = _ON_OFF.get(v)
    if b is None:
        return _DECLINED
    return _AttrBoolEx.True_ if b else _AttrBoolEx.False_


def read_bool_val(reader):
    """Fast path of ``NrxXmlReader.read_bool_val``."""
    if _nrx_types.get(type(reader)) is not True and not _nrx_ok(type(reader)):
        return _DECLINED
    v = _element_attribute(reader, "val", None)
    if v is _DECLINED:
        return _DECLINED
    if not v:
        return True
    b = _ON_OFF.get(v)
    return _DECLINED if b is None else b


def read_int_val(reader):
    """Fast path of ``NrxXmlReader.read_int_val``."""
    if _nrx_types.get(type(reader)) is not True and not _nrx_ok(type(reader)):
        return _DECLINED
    v = _element_attribute(reader, "val", None)
    if v is _DECLINED:
        return _DECLINED
    if not v:
        return 0
    n = _xml_int(v)
    return _DECLINED if n is None else n


def _val_in_units(reader):
    """Fast path of ``read_val_as_half_points`` / ``read_val_as_twips`` of ``NrxXmlReader``."""
    if _nrx_types.get(type(reader)) is not True and not _nrx_ok(type(reader)):
        return _DECLINED
    v = _element_attribute(reader, "val", None)
    if v is _DECLINED:
        return _DECLINED
    if not v:
        return 0
    n = _xml_int(v)
    return _DECLINED if n is None else n


def read_val_as_half_points(reader, complianceInfo):
    """Fast path of ``NrxXmlReader.read_val_as_half_points``."""
    return _val_in_units(reader)


def read_val_as_twips(reader, complianceInfo):
    """Fast path of ``NrxXmlReader.read_val_as_twips``."""
    return _val_in_units(reader)


def read_int_attribute(reader, *args):
    """Fast path of ``NrxXmlReader.read_int_attribute``."""
    if _nrx_types.get(type(reader)) is not True and not _nrx_ok(type(reader)):
        return _DECLINED
    nd = _name_default(args)
    if nd is None:
        return _DECLINED
    v = _element_attribute(reader, nd[0], None)
    if v is _DECLINED:
        return _DECLINED
    if v is None:
        return nd[1]
    n = _xml_int(v)
    return _DECLINED if n is None else n


def read_bool_attribute(reader, *args):
    """Fast path of ``NrxXmlReader.read_bool_attribute``."""
    if _nrx_types.get(type(reader)) is not True and not _nrx_ok(type(reader)):
        return _DECLINED
    nd = _name_default(args)
    if nd is None:
        return _DECLINED
    s = _element_attribute(reader, nd[0], None)
    if s is _DECLINED:
        return _DECLINED
    if s is None:
        return nd[1]
    return s == "1" or s == "true" or s == "t"


def read_double_attribute(reader, *args):
    """Fast path of ``NrxXmlReader.read_double_attribute``."""
    if _nrx_types.get(type(reader)) is not True and not _nrx_ok(type(reader)):
        return _DECLINED
    nd = _name_default(args)
    if nd is None:
        return _DECLINED
    s = _element_attribute(reader, nd[0], None)
    if s is _DECLINED:
        return _DECLINED
    if s is None:
        return nd[1]
    if _fast_paths.simple_number(s) is None:
        return _DECLINED
    return float(s)


_node_levels: dict = {}


def node_level(node):
    """``Node.node_level`` of a node below the section story whose type alone decides it, else ``DECLINED``."""
    node_type = node.node_type
    level = _node_levels.get(node_type, _MISS)
    if level is _MISS:
        level = _node_levels[node_type] = _type_level(node, node_type)
    return level



# why: enum members by name - an attribute read of a port name keeps it from lazy import port-wide
_DECIDED_BEFORE = ("Document", "Section", "Body", "HeaderFooter", "StructuredDocumentTag", "System")
_LEVELS = ("Row", "Cell", "Block", "Inline")


def _type_level(node, node_type):
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.nodetype import NodeType
    from aspose.words_foss.model.nodes.nodeutil import (is_block_level_node, is_cell_level_node,
                                                        is_inline_level_node, is_row_level_node)
    # why: the port decides these before the predicates, or its predicates read the node itself
    if node_type in [NodeType[n] for n in _DECIDED_BEFORE]:
        return _DECLINED
    flags = (is_row_level_node(node), is_cell_level_node(node), is_block_level_node(node), is_inline_level_node(node))
    if sum(flags) > 1:
        return _DECLINED
    for flag, name in zip(flags, _LEVELS):
        if flag:
            return NodeLevel[name]
    return NodeLevel["Other"]

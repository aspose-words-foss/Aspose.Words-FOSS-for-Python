"""Fast paths of the port's readers of paragraph, table, row, cell and section properties."""
from __future__ import annotations

from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_attrs, _fast_nodes, _fast_styles

_DECLINED = _fast_paths.DECLINED
_next_child = _fast_paths.next_child
_on_element = _fast_styles._on_element
_val = _fast_styles._val
_bool_val = _fast_styles._bool_val
_int_val = _fast_styles._int_val
_pr_ok = _fast_attrs.pr_ok
_set_attr = _fast_attrs.set_attr

_CELL_BORDERS: dict = {}
_TABLE_BORDERS: dict = {}
_PARA_BORDERS: dict = {}


def _bind() -> None:
    from aspose.words_foss.model.formatting import paraattr, tableattr
    from aspose.words_foss.model.nrx.nrxxmlutil import border_name_to_cell_attr
    _CELL_BORDERS.update({n: (border_name_to_cell_attr(n), n in ("start", "end")) for n in (
        "top", "bottom", "left", "right", "tl2br", "tr2bl", "insideH", "insideV", "start", "end")})
    _TABLE_BORDERS.update({
        "top": (tableattr.BorderTop, False), "left": (tableattr.BorderLeft, False),
        "start": (tableattr.BorderLeft, True), "bottom": (tableattr.BorderBottom, False),
        "right": (tableattr.BorderRight, False), "end": (tableattr.BorderRight, True),
        "insideH": (tableattr.BorderHorizontal, False), "insideV": (tableattr.BorderVertical, False)})
    _PARA_BORDERS.update({
        "top": (paraattr.BorderTop, False), "left": (paraattr.BorderLeft, False),
        "bottom": (paraattr.BorderBottom, False), "right": (paraattr.BorderRight, False),
        "between": (paraattr.BorderBetween, False), "bar": (paraattr.BorderBar, False)})


_U_NOTHING, _U_IGNORE, _U_WARN = range(3)
_MINOR = _UNKNOWN_SOURCE = None


def _borders(xml_reader, inner, pr, parent: str, children: dict, c_info, unknown: int) -> None:
    """The port's loop of a border container."""
    while _next_child(inner, parent):
        spec = children.get(inner._local)
        if spec is None:
            if unknown == _U_IGNORE:
                xml_reader.ignore_element()
            elif unknown == _U_WARN:
                xml_reader.warn(_MINOR, _UNKNOWN_SOURCE, inner._local)
            continue
        key, iso = spec
        if iso:
            c_info.mark_as_iso_transitional()
        border = _fast_nodes.read_border(xml_reader)
        if border is None:
            border = xml_reader._read_border_port()
        _set_attr(pr, key, border)


def read_cell_borders(reader, cell_pr, c_info):
    """Fast path of ``NrxCellPrReaderBase.read_borders``."""
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None or not _pr_ok(cell_pr):
        return _DECLINED
    if not _CELL_BORDERS:
        _bind()
    _borders(xml_reader, inner, cell_pr, "tcBorders", _CELL_BORDERS, c_info, _U_IGNORE)
    return None


def read_table_borders(xml_reader, table_pr, c_info):
    """Fast path of ``docxtableprreader.read_borders``."""
    inner = _on_element(xml_reader)
    if inner is None or not _pr_ok(table_pr):
        return _DECLINED
    if not _CELL_BORDERS:
        _bind()
    _borders(xml_reader, inner, table_pr, "tblBorders", _TABLE_BORDERS, c_info, _U_IGNORE)
    return None


def read_para_borders(xml_reader, para_pr):
    """Fast path of ``NrxParaPrReaderBase.read_borders``."""
    inner = _on_element(xml_reader)
    if inner is None or not _pr_ok(para_pr):
        return _DECLINED
    if not _CELL_BORDERS:
        _bind()
    _borders(xml_reader, inner, para_pr, "pBdr", _PARA_BORDERS, None, _U_NOTHING)
    return None


_ParaPrBase = None
_DocxParaPrReader = None
_AttrCollection_setitem = None
_LineSpacing = None
_TabStop = None
_TabStopCollection = None
_OutlineLevel = None
_EXACTLY = _AT_LEAST = _TAB_LEFT = _LEADER_NONE = None
_PARAGRAPH = 0
_NORMAL = 0
_K_LINE_SPACING = _K_TAB_STOPS = _K_SHADING = 0
_xml_to_line_spacing_rule = _xml_to_tab_alignment = _xml_to_tab_leader = None
_tab_template: dict = {}
_OUTLINE: dict = {}
_setitem_types: dict = {}
_SPACING: dict = {}
_INDENTS: dict = {}
_PPR: dict = {}
_M_LINE_RULE: dict = {}
_M_TAB_ALIGN: dict = {}
_M_TAB_LEADER: dict = {}
_M_JC: dict = {}
_M_TEXT_DIR: dict = {}
_M_BASELINE: dict = {}
_M_TIGHT_WRAP: dict = {}
_MISS = _fast_nodes._MISS
_MEMO_LIMIT = _fast_nodes._MEMO_LIMIT
_remember = _fast_nodes._remember
_xml_int = _fast_nodes._xml_int
_ON_OFF = _fast_nodes._ON_OFF
# nrxxmlutil.is_on_off_value: unlike xml_to_bool, without "00".
_IS_ON_OFF = frozenset(("on", "1", "true", "t", "off", "0", "false", "f"))

_TWIPS, _TWIPS_POSITIVE, _INT, _AUTO_BEFORE, _AUTO_AFTER, _LINE, _RULE = range(7)
(_P_TOGGLE, _P_COLLAPSED, _P_STYLE, _P_ENUM, _P_ENUM_CI, _P_OUTLINE, _P_INT, _P_SPACING, _P_IND, _P_TABS,
 _P_BORDERS, _P_SHADING, _P_RPR, _P_FRAME, _P_NUM, _P_SECT, _P_CNF) = range(17)

_PPR_TOGGLES = {"keepNext": "KeepWithNext", "keepLines": "KeepTogether", "pageBreakBefore": "PageBreakBefore",
                "widowControl": "WidowControl", "suppressLineNumbers": "SuppressLineNumbers",
                "supressLineNumbers": "SuppressLineNumbers", "suppressAutoHyphens": "SuppressAutoHyphens",
                "kinsoku": "FarEastLineBreakControl", "wordWrap": "WordWrap", "overflowPunct": "HangingPunctuation",
                "topLinePunct": "TopLinePunctuation", "autoSpaceDE": "AddSpaceBetweenFarEastAndAlpha",
                "autoSpaceDN": "AddSpaceBetweenFarEastAndDigit", "bidi": "Bidi",
                "adjustRightInd": "AutoAdjustRightIndent", "snapToGrid": "SnapToGrid",
                "contextualSpacing": "NoSpaceBetweenSameStyle", "suppressOverlap": "FrameSuppressOverlap",
                "mirrorIndents": "MirrorIndents"}


class _Touched(Exception):
    """Raised by ``_PROBE`` when a conversion touches the compliance info."""


class _Probe:
    """Stands for the compliance info while ``_convert_ci`` finds whether a conversion uses it."""
    __slots__ = ()

    def __getattribute__(self, name):
        raise _Touched


_PROBE = _Probe()


def _convert_ci(memory: dict, conversion, v, c_info):
    """``conversion(v, c_info)``, remembered when the conversion does not use the compliance info."""
    try:
        result = conversion(v, _PROBE)
    except Exception:
        return conversion(v, c_info)
    if len(memory) < _MEMO_LIMIT:
        memory[v] = result
    return result


def _bind_para():
    """Take the port's classes, functions and keys of paragraph properties (first call)."""
    global _ParaPrBase, _DocxParaPrReader, _AttrCollection_setitem, _LineSpacing, _TabStop, _TabStopCollection
    global _OutlineLevel, _EXACTLY, _AT_LEAST, _TAB_LEFT, _LEADER_NONE, _PARAGRAPH, _NORMAL
    global _K_LINE_SPACING, _K_TAB_STOPS, _K_SHADING, _xml_to_line_spacing_rule, _xml_to_tab_alignment
    global _xml_to_tab_leader, _tab_template
    from aspose.words_foss.model.formatting import paraattr as pa
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.styles import styleconvertutil, styleindex
    from aspose.words_foss.model.styles.styletype import StyleType
    from aspose.words_foss.model.text.linespacing import LineSpacing
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.model.text.outlinelevel import OutlineLevel
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
    from aspose.words_foss.model.text.tabstop import TabStop
    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
    from aspose.words_foss.rw.docx.reader.docxparaprreader import DocxParaPrReader
    from aspose.words_foss.rw.nrx import nrxparaenum
    from aspose.words_foss.rw.nrx.reader.nrxparaprreaderbase import NrxParaPrReaderBase
    if not _CELL_BORDERS:
        _bind()
    if _fast_nodes._DocxXmlReader is None:
        _fast_nodes._bind()
    _AttrCollection_setitem = _fast_attrs._class_attr(AttrCollection, "__setitem__")
    _LineSpacing, _TabStop, _TabStopCollection, _OutlineLevel = LineSpacing, TabStop, TabStopCollection, OutlineLevel
    _EXACTLY, _AT_LEAST = LineSpacingRule.Exactly, LineSpacingRule.AtLeast
    _TAB_LEFT, _LEADER_NONE = TabAlignment.Left, TabLeader.None_
    _PARAGRAPH, _NORMAL = int(StyleType.Paragraph), styleindex.Normal
    _K_LINE_SPACING, _K_TAB_STOPS, _K_SHADING = pa.LineSpacing, pa.TabStops, pa.Shading
    _xml_to_line_spacing_rule = nrxparaenum.xml_to_line_spacing_rule
    _xml_to_tab_alignment, _xml_to_tab_leader = nrxparaenum.xml_to_tab_alignment, nrxparaenum.xml_to_tab_leader
    _tab_template = dict(TabStop().__dict__)
    _OUTLINE.update({m.value: m for m in OutlineLevel})
    _SPACING.update({
        "before": (_TWIPS_POSITIVE, pa.SpaceBefore), "after": (_TWIPS_POSITIVE, pa.SpaceAfter),
        "beforeLines": (_INT, pa.SpaceBeforeUnits), "before-lines": (_INT, pa.SpaceBeforeUnits),
        "afterLines": (_INT, pa.SpaceAfterUnits), "after-lines": (_INT, pa.SpaceAfterUnits),
        "beforeAutospacing": (_AUTO_BEFORE, pa.SpaceBeforeAuto),
        "before-autospacing": (_AUTO_BEFORE, pa.SpaceBeforeAuto),
        "afterAutospacing": (_AUTO_AFTER, pa.SpaceAfterAuto), "after-autospacing": (_AUTO_AFTER, pa.SpaceAfterAuto),
        "line": (_LINE, pa.LineSpacing), "lineRule": (_RULE, pa.LineSpacing), "line-rule": (_RULE, pa.LineSpacing)})
    _INDENTS.update({
        "left": (_TWIPS, pa.LeftIndent, False, False), "start": (_TWIPS, pa.LeftIndent, True, False),
        "right": (_TWIPS, pa.RightIndent, False, False), "end": (_TWIPS, pa.RightIndent, True, False),
        "firstLine": (_TWIPS, pa.FirstLineIndent, False, False),
        "first-line": (_TWIPS, pa.FirstLineIndent, False, False),
        "hanging": (_TWIPS, pa.FirstLineIndent, False, True),
        "leftChars": (_INT, pa.LeftIndentUnits, False, False), "left-chars": (_INT, pa.LeftIndentUnits, False, False),
        "startChars": (_INT, pa.LeftIndentUnits, True, False),
        "rightChars": (_INT, pa.RightIndentUnits, False, False),
        "right-chars": (_INT, pa.RightIndentUnits, False, False),
        "endChars": (_INT, pa.RightIndentUnits, True, False),
        "firstLineChars": (_INT, pa.FirstLineIndentUnits, False, False),
        "first-line-chars": (_INT, pa.FirstLineIndentUnits, False, False),
        "hangingChars": (_INT, pa.FirstLineIndentUnits, False, True),
        "hanging-chars": (_INT, pa.FirstLineIndentUnits, False, True)})
    ppr = {n: (_P_TOGGLE, getattr(pa, k), None, None) for n, k in _PPR_TOGGLES.items()}
    ppr.update({
        "collapsed": (_P_COLLAPSED, pa.Collapsed, None, None), "pStyle": (_P_STYLE, pa.Istd, None, None),
        "jc": (_P_ENUM_CI, pa.Alignment, _M_JC, nrxparaenum.xml_to_paragraph_alignment),
        "textDirection": (_P_ENUM_CI, pa.FrameTextOrientation, _M_TEXT_DIR, styleconvertutil.xml_to_text_orientation),
        "textAlignment": (_P_ENUM, pa.BaselineAlignment, _M_BASELINE, nrxparaenum.xml_to_baseline_alignment),
        "textboxTightWrap": (_P_ENUM, pa.TextboxTightWrap, _M_TIGHT_WRAP, nrxparaenum.xml_to_textbox_tight_wrap),
        "outlineLvl": (_P_OUTLINE, pa.OutlineLevel, None, None), "divId": (_P_INT, pa.HtmlBlockId, None, None),
        "spacing": (_P_SPACING, 0, None, None), "ind": (_P_IND, 0, None, None), "tabs": (_P_TABS, 0, None, None),
        "pBdr": (_P_BORDERS, 0, None, None), "shd": (_P_SHADING, pa.Shading, None, None),
        "rPr": (_P_RPR, 0, None, None), "framePr": (_P_FRAME, 0, None, None), "numPr": (_P_NUM, 0, None, None),
        "listPr": (_P_NUM, 0, None, None), "sectPr": (_P_SECT, 0, None, None), "cnfStyle": (_P_CNF, 0, None, None)})
    _PPR.update(ppr)
    _ParaPrBase = NrxParaPrReaderBase
    _DocxParaPrReader = DocxParaPrReader
    return DocxParaPrReader


def _para_leaf(xml_reader, para_pr):
    """The ``XmlTextReader`` for a paragraph leaf / tabs path, or None (declined)."""
    if _ParaPrBase is None:
        _bind_para()
    inner = _on_element(xml_reader)
    if inner is None or not _pr_ok(para_pr):
        return None
    return inner


def _setitem_ok(pr) -> bool:
    """Whether ``pr[key] = value`` is ``AttrCollection.__setitem__``."""
    t = type(pr)
    ok = _setitem_types.get(t)
    if ok is None:
        ok = _setitem_types[t] = _fast_attrs._class_attr(t, "__setitem__") is _AttrCollection_setitem
    return ok


def _spacing(xml_reader, inner, pr, c_info):
    """Fast path of ``NrxParaPrReaderBase.read_spacing`` (reader and properties checked)."""
    attrs = inner._attrs
    has_line = False
    for a in attrs:
        spec = _SPACING.get(a.local)
        if spec is None or a.prefix == "xmlns":
            continue
        kind = spec[0]
        if kind == _AUTO_BEFORE:
            if a.value not in _IS_ON_OFF:
                return _DECLINED
        elif kind == _AUTO_AFTER:
            if a.value not in _ON_OFF:
                return _DECLINED
        elif kind == _LINE:
            has_line = True
    ls = None
    if has_line:
        if not _setitem_ok(pr):
            return _DECLINED
        ls = _LineSpacing.create_default()
        if type(ls) is not _LineSpacing or ls.__dict__.get("_InternableComplexAttr__pr", _MISS) is not None:
            return _DECLINED
    line = None
    rule = _MISS
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        spec = _SPACING.get(a.local)
        if spec is None:
            continue
        kind, key = spec
        v = a.value
        if kind == _TWIPS_POSITIVE:
            n = _xml_int(v)
            if n is None:
                inner._at = i
                inner._view = a
                n = xml_reader.get_value_as_twips(c_info)
            if n >= 0:
                _set_attr(pr, key, n)
        elif kind == _INT:
            n = _xml_int(v)
            if n is None:
                inner._at = i
                inner._view = a
                n = xml_reader.value_as_int
            _set_attr(pr, key, n)
        elif kind == _LINE:
            n = _xml_int(v)
            if n is None:
                inner._at = i
                inner._view = a
                n = xml_reader.get_value_as_twips(c_info)
            line = n
        elif kind == _RULE:
            rule = _M_LINE_RULE.get(v, _MISS)
            if rule is _MISS:
                rule = _remember(_M_LINE_RULE, _xml_to_line_spacing_rule, v)
        else:
            _set_attr(pr, key, _ON_OFF[v])
    if attrs:
        inner._at = i
        inner._view = attrs[i]
    if ls is not None:
        d = ls.__dict__
        r = d["_LineSpacing__rule"] if rule is _MISS else rule
        value = ((line + 32768) & 0xFFFF) - 32768
        if value < 0:
            value = -value
            r = _EXACTLY
        if r == _EXACTLY and value == 0:
            r = _AT_LEAST
        d["_LineSpacing__value"] = value
        d["_LineSpacing__rule"] = r
        _set_attr(pr, _K_LINE_SPACING, ls)
    return None


def _indents(xml_reader, inner, pr, c_info):
    """Fast path of ``NrxParaPrReaderBase.read_indents`` (reader and properties checked)."""
    attrs = inner._attrs
    for a in attrs:
        if a.local not in _INDENTS and a.prefix != "xmlns":
            return _DECLINED
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        kind, key, iso, negated = _INDENTS[a.local]
        if iso:
            inner._at = i
            inner._view = a
            c_info.mark_as_iso_transitional()
        n = _xml_int(a.value)
        if n is None:
            inner._at = i
            inner._view = a
            n = xml_reader.get_value_as_twips(c_info) if kind == _TWIPS else xml_reader.value_as_int
        _set_attr(pr, key, -n if negated else n)
    if attrs:
        inner._at = i
        inner._view = attrs[i]
    return None


def _tabs(xml_reader, inner, pr, c_info) -> None:
    """Fast path of ``NrxParaPrReaderBase.read_tabs`` (reader and properties checked)."""
    tab_stops = _TabStopCollection()
    while _next_child(inner, "tabs"):
        if inner._local != "tab":
            continue
        val = _TAB_LEFT
        leader = _LEADER_NONE
        pos = 0
        attrs = inner._attrs
        i = -1
        for a in attrs:
            i += 1
            if a.prefix == "xmlns":
                continue
            n = a.local
            if n == "val":
                v = a.value
                val = _M_TAB_ALIGN.get(v, _MISS)
                if val is _MISS:
                    inner._at = i
                    inner._view = a
                    val = _convert_ci(_M_TAB_ALIGN, _xml_to_tab_alignment, v, c_info)
            elif n == "leader":
                v = a.value
                leader = _M_TAB_LEADER.get(v, _MISS)
                if leader is _MISS:
                    leader = _remember(_M_TAB_LEADER, _xml_to_tab_leader, v)
            elif n == "pos":
                k = _xml_int(a.value)
                if k is None:
                    inner._at = i
                    inner._view = a
                    pos = xml_reader.get_value_as_twips_as_short(c_info)
                else:
                    pos = ((k + 0x8000) & 0xFFFF) - 0x8000
        if attrs:
            inner._at = i
            inner._view = attrs[i]
        tab = _TabStop.__new__(_TabStop)
        d = tab.__dict__
        d.update(_tab_template)
        d["_TabStop__position_twips"] = pos
        d["_TabStop__alignment"] = val
        d["_TabStop__leader"] = leader
        tab_stops.add(tab)
    if tab_stops.count > 0:
        _set_attr(pr, _K_TAB_STOPS, tab_stops)


def read_spacing(xml_reader, para_pr, c_info):
    """Fast path of ``NrxParaPrReaderBase.read_spacing``."""
    inner = _para_leaf(xml_reader, para_pr)
    if inner is None:
        return _DECLINED
    return _spacing(xml_reader, inner, para_pr, c_info)


def read_indents(xml_reader, para_pr, c_info):
    """Fast path of ``NrxParaPrReaderBase.read_indents``."""
    inner = _para_leaf(xml_reader, para_pr)
    if inner is None:
        return _DECLINED
    return _indents(xml_reader, inner, para_pr, c_info)


def read_tabs(xml_reader, para_pr, c_info):
    """Fast path of ``NrxParaPrReaderBase.read_tabs``."""
    inner = _para_leaf(xml_reader, para_pr)
    if inner is None:
        return _DECLINED
    _tabs(xml_reader, inner, para_pr, c_info)
    return None


def read_para_pr(para_pr_reader, reader, para_pr, run_pr):
    """Fast path of ``NrxParaPrReaderBase.read``."""
    if type(para_pr_reader) is not _DocxParaPrReader:
        if _DocxParaPrReader is not None or type(para_pr_reader) is not _bind_para():
            return _DECLINED
    if reader.load_options.skip_formatting:
        return _DECLINED
    xml_reader = reader.xml_reader
    c_info = reader.compliance_info
    inner = _on_element(xml_reader)
    if inner is None or not _pr_ok(para_pr):
        return _DECLINED
    run_pr_reader = para_pr_reader._NrxParaPrReaderBase__run_pr_reader
    is_section_break = False
    children = _PPR
    while _next_child(inner, "pPr"):
        spec = children.get(inner._local)
        if spec is None:
            para_pr_reader.read_format_specific(inner._local, reader, para_pr, run_pr)
            run_pr_reader.read_child(reader, run_pr, True)
            continue
        kind, key, memory, conversion = spec
        if kind == _P_TOGGLE:
            _set_attr(para_pr, key, _bool_val(inner, xml_reader))
        elif kind == _P_STYLE:
            default_style = reader.default_styles[_PARAGRAPH]
            default_index = default_style.istd if default_style is not None else _NORMAL
            _set_attr(para_pr, key, reader.resolve_style_id_to_istd(_val(inner), default_index))
        elif kind == _P_SPACING:
            if _spacing(xml_reader, inner, para_pr, c_info) is _DECLINED:
                _ParaPrBase.read_spacing(xml_reader, para_pr, c_info)
        elif kind == _P_IND:
            if _indents(xml_reader, inner, para_pr, c_info) is _DECLINED:
                _ParaPrBase.read_indents(xml_reader, para_pr, c_info)
        elif kind == _P_ENUM_CI:
            v = _val(inner)
            r = memory.get(v, _MISS)
            if r is _MISS:
                r = _convert_ci(memory, conversion, v, c_info)
            _set_attr(para_pr, key, r)
        elif kind == _P_RPR:
            run_pr_reader.read(reader, run_pr)
        elif kind == _P_TABS:
            para_pr_reader.read_tabs(xml_reader, para_pr, c_info)
        elif kind == _P_SHADING:
            shading = _fast_nodes.read_shading(xml_reader)
            if shading is None:
                shading = xml_reader._read_shading_port()
            _set_attr(para_pr, key, shading)
        elif kind == _P_BORDERS:
            para_pr_reader.read_borders(xml_reader, para_pr)
        elif kind == _P_OUTLINE:
            n = _int_val(inner, xml_reader)
            level = _OUTLINE.get(n)
            _set_attr(para_pr, key, _OutlineLevel(n) if level is None else level)
        elif kind == _P_ENUM:
            v = _val(inner)
            r = memory.get(v, _MISS)
            if r is _MISS:
                r = _remember(memory, conversion, v)
            _set_attr(para_pr, key, r)
        elif kind == _P_INT:
            _set_attr(para_pr, key, _int_val(inner, xml_reader))
        elif kind == _P_COLLAPSED:
            _set_attr(para_pr, key, _bool_val(inner, xml_reader))
            c_info.is_docx_extensions = True
        elif kind == _P_CNF:
            xml_reader.ignore_element()
        elif kind == _P_NUM:
            para_pr_reader.read_num_pr_with_collecting_list_id(reader, para_pr)
        elif kind == _P_FRAME:
            _ParaPrBase.read_frame_pr(xml_reader, para_pr, c_info)
        else:
            para_pr_reader.read_sect_pr(reader)
            is_section_break = True
    return is_section_break


_PreferredWidth = None
_object_new = object.__new__
_PW_FIELDS = ("_PreferredWidth__type_orig", "_PreferredWidth__type", "_PreferredWidth__value_raw")
_PW_AUTO = _PW_POINTS = None
_xml_to_length_type = None
_TablePr = _CellPr = None
_TSO = None
_TSO_DEFAULT = None
_IntList = _Height = None
_docxtableprreader = _docxtablestylelookreader = _docxrowprreader = _nrxtablegrid = None
_CellPrBase = _DocxCellPrReader = _DocxAnnotationReader = None
_EDIT_DELETION = _EDIT_INSERTION = None
_TABLE_NORMAL = 0
_TABLE = None
_PREVIOUS = None
_HEIGHT_AT_LEAST = None
_xml_to_table_alignment = _xml_to_cell_merge = _xml_to_cell_vertical_alignment = _xml_to_height_rule = None
_xml_to_text_orientation = None
_nrx_to_table_style_options = _hex_to_int = None
_shared_value = _fast_nodes.shared_value
_remove = _fast_attrs.remove

_M_LENGTH_TYPE: dict = {}
_M_LOOK: dict = {}
_M_CELL_MERGE: dict = {}
_M_CELL_VALIGN: dict = {}
_M_HEIGHT_RULE: dict = {}
_M_TBL_JC: dict = {}
_TBL_MARGINS: dict = {}
_CELL_MARGINS: dict = {}
_LOOK_BITS: dict = {}
_TBL_PR: dict = {}
_TBL_COMMON: dict = {}
_TC_PR: dict = {}
_TR_PR: dict = {}
_K = {}

(_T_STYLE, _T_ROW_BAND, _T_COL_BAND, _T_TBLP, _T_OVERLAP, _T_BIDI) = range(6)
(_C_WIDTH, _C_JC, _C_SPACING, _C_IND, _C_BORDERS, _C_SHADING, _C_LAYOUT, _C_MARGINS, _C_LOOK, _C_CHANGE, _C_STRING
 ) = range(11)
(_E_SHADING, _E_BORDERS, _E_WIDTH, _E_CNF, _E_VALIGN, _E_SPAN, _E_VMERGE, _E_HMERGE, _E_MARGINS, _E_BORDER, _E_NOWRAP,
 _E_BOOL, _E_TEXT_DIR, _E_P, _E_HEADER, _E_NESTED) = range(16)
(_R_CNF, _R_INT, _R_WIDTH, _R_NOT_BOOL, _R_BOOL, _R_HEIGHT, _R_SPACING, _R_JC, _R_CHANGE, _R_EDIT) = range(10)


def _bind_table():
    """Take the port's classes, functions and keys of table, row and cell properties (first call)."""
    global _PreferredWidth, _PW_AUTO, _PW_POINTS, _xml_to_length_type, _TablePr, _CellPr, _TSO, _TSO_DEFAULT
    global _IntList, _Height, _docxtableprreader, _docxtablestylelookreader, _docxrowprreader, _nrxtablegrid
    global _CellPrBase, _DocxCellPrReader, _DocxAnnotationReader, _EDIT_DELETION, _EDIT_INSERTION, _TABLE_NORMAL
    global _TABLE, _PREVIOUS, _HEIGHT_AT_LEAST, _xml_to_table_alignment, _xml_to_cell_merge
    global _xml_to_cell_vertical_alignment, _xml_to_height_rule, _xml_to_text_orientation
    global _nrx_to_table_style_options, _hex_to_int
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.model.formatting import cellattr as ca, tableattr as ta
    from aspose.words_foss.model.nrx.nrxxmlutil import hex_to_int
    from aspose.words_foss.model.revisions.editrevisiontype import EditRevisionType
    from aspose.words_foss.model.styles import styleconvertutil, styleindex
    from aspose.words_foss.model.styles.styletype import StyleType
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
    from aspose.words_foss.model.tables.preferredwidthtype import PreferredWidthType
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.tables.tablestyleoptions import TableStyleOptions
    from aspose.words_foss.model.text.height import Height
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.rw.docx.reader import docxrowprreader, docxtableprreader, docxtablestylelookreader
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.rw.docx.reader.docxcellprreader import DocxCellPrReader
    from aspose.words_foss.rw.nrx import nrxtableenum, nrxtablegrid, nrxtableutil
    from aspose.words_foss.rw.nrx.reader.nrxcellprreaderbase import NrxCellPrReaderBase
    if _ParaPrBase is None:
        _bind_para()
    probe = PreferredWidth(PreferredWidthType.Percent, 7)
    ok = (PreferredWidth.__new__ is object.__new__ and getattr(PreferredWidth, "__slots__", None) is None
          and tuple(probe.__dict__) == _PW_FIELDS and probe.type_orig is PreferredWidthType.Percent
          and probe.value_raw == 7)
    _PW_AUTO, _PW_POINTS = PreferredWidthType.Auto, PreferredWidthType.Points
    _xml_to_length_type = styleconvertutil.xml_to_length_type
    _TablePr, _CellPr, _TSO, _TSO_DEFAULT = TablePr, CellPr, TableStyleOptions, TableStyleOptions.Default
    _IntList, _Height = IntList, Height
    _docxtableprreader, _docxtablestylelookreader = docxtableprreader, docxtablestylelookreader
    _docxrowprreader, _nrxtablegrid = docxrowprreader, nrxtablegrid
    _CellPrBase, _DocxCellPrReader, _DocxAnnotationReader = NrxCellPrReaderBase, DocxCellPrReader, DocxAnnotationReader
    _EDIT_DELETION, _EDIT_INSERTION = EditRevisionType.Deletion, EditRevisionType.Insertion
    _TABLE_NORMAL, _TABLE = styleindex.TableNormal, StyleType.Table
    _PREVIOUS, _HEIGHT_AT_LEAST = CellMerge.Previous, HeightRule.AtLeast
    _xml_to_table_alignment = nrxtableenum.xml_to_table_alignment
    _xml_to_cell_merge = nrxtableenum.xml_to_cell_merge
    _xml_to_cell_vertical_alignment = nrxtableenum.xml_to_cell_vertical_alignment
    _xml_to_height_rule = nrxtableenum.xml_to_height_rule
    _xml_to_text_orientation = styleconvertutil.xml_to_text_orientation
    _nrx_to_table_style_options, _hex_to_int = nrxtableutil.nrx_to_table_style_options, hex_to_int
    _TBL_MARGINS.update({"top": (ta.TopPadding, False), "left": (ta.LeftPadding, False),
                         "start": (ta.LeftPadding, True), "bottom": (ta.BottomPadding, False),
                         "right": (ta.RightPadding, False), "end": (ta.RightPadding, True)})
    _CELL_MARGINS.update({"top": (ca.TopPadding, False), "left": (ca.LeftPadding, False),
                          "start": (ca.LeftPadding, True), "bottom": (ca.BottomPadding, False),
                          "right": (ca.RightPadding, False), "end": (ca.RightPadding, True)})
    _LOOK_BITS.update({"firstRow": (int(TableStyleOptions.FirstRow), False),
                       "firstColumn": (int(TableStyleOptions.FirstColumn), False),
                       "lastColumn": (int(TableStyleOptions.LastColumn), False),
                       "lastRow": (int(TableStyleOptions.LastRow), False),
                       "noHBand": (int(TableStyleOptions.RowBands), True),
                       "noVBand": (int(TableStyleOptions.ColumnBands), True)})
    _TBL_PR.update({"tblStyle": (_T_STYLE, ta.Istd), "tblStyleRowBandSize": (_T_ROW_BAND, ta.StyleRowBandSize),
                    "tblStyleColBandSize": (_T_COL_BAND, ta.StyleColBandSize), "tblpPr": (_T_TBLP, 0),
                    "tblOverlap": (_T_OVERLAP, ta.AllowOverlap), "bidiVisual": (_T_BIDI, ta.Bidi)})
    _TBL_COMMON.update({
        "tblW": (_C_WIDTH, ta.PreferredWidth), "jc": (_C_JC, ta.Alignment), "tblCellSpacing": (_C_SPACING, ta.CellSpacing),
        "tblInd": (_C_IND, ta.LeftIndent), "tblBorders": (_C_BORDERS, 0), "shd": (_C_SHADING, ta.Shading),
        "tblLayout": (_C_LAYOUT, ta.AllowAutoFit), "tblCellMar": (_C_MARGINS, 0), "tblLook": (_C_LOOK, ta.StyleOptions),
        "tblPrChange": (_C_CHANGE, 0), "tblPrExChange": (_C_CHANGE, 0),
        "tblDescription": (_C_STRING, ta.Description), "tblCaption": (_C_STRING, ta.Title)})
    tc = {"cnfStyle": (_E_CNF, 0), "tcW": (_E_WIDTH, ca.PreferredWidth), "gridSpan": (_E_SPAN, ca.Sys_CellSpan),
          "hmerge": (_E_HMERGE, ca.HorizontalMerge), "hMerge": (_E_HMERGE, ca.HorizontalMerge),
          "vmerge": (_E_VMERGE, ca.VerticalMerge), "vMerge": (_E_VMERGE, ca.VerticalMerge),
          "tcBorders": (_E_BORDERS, 0), "shd": (_E_SHADING, ca.Shading), "noWrap": (_E_NOWRAP, ca.WrapText),
          "hideMark": (_E_BOOL, ca.HideMark), "tcMar": (_E_MARGINS, 0), "textFlow": (_E_TEXT_DIR, ca.Orientation),
          "textDirection": (_E_TEXT_DIR, ca.Orientation), "tcFitText": (_E_BOOL, ca.FitText),
          "vAlign": (_E_VALIGN, ca.VerticalAlignment), "p": (_E_P, 0), "tblHeader": (_E_HEADER, ta.HeadingFormat),
          "tcPr": (_E_NESTED, 0)}
    tc.update({n: (_E_BORDER, _CELL_BORDERS[n][0]) for n in ("left", "right", "top", "bottom")})
    _TC_PR.update(tc)
    _TR_PR.update({
        "cnfStyle": (_R_CNF, 0, 0), "divId": (_R_INT, ta.HtmlBlockId, 0),
        "wBefore": (_R_WIDTH, ta.WidthBefore, ta.WidthBeforeOriginal),
        "wAfter": (_R_WIDTH, ta.WidthAfter, ta.WidthAfterOriginal),
        "gridBefore": (_R_INT, ta.Sys_GridBefore, 0), "gridAfter": (_R_INT, ta.Sys_GridAfter, 0),
        "cantSplit": (_R_NOT_BOOL, ta.AllowBreakAcrossPages, 0), "trHeight": (_R_HEIGHT, ta.RowHeight, 0),
        "tblHeader": (_R_BOOL, ta.HeadingFormat, 0), "tblCellSpacing": (_R_SPACING, ta.CellSpacing, 0),
        "jc": (_R_JC, ta.Alignment, 0), "trPrChange": (_R_CHANGE, 0, 0), "del": (_R_EDIT, 0, 0),
        "ins": (_R_EDIT, 0, 0), "hidden": (_R_BOOL, ta.Hidden, 0)})
    _K.update({"row_height": ta.RowHeight, "grid": ta.Sys_TableGrid, "cell_width": ca.Width,
               "cell_pw": ca.PreferredWidth})
    _PreferredWidth = PreferredWidth if ok else False
    return DocxCellPrReader


def _new_width(t, w: int):
    """``PreferredWidth.from_raw_safe(t, w)`` = ``PreferredWidth(t, w)``."""
    pw = _object_new(_PreferredWidth)
    d = pw.__dict__
    d["_PreferredWidth__type_orig"] = t
    d["_PreferredWidth__type"] = _PW_AUTO if t == 0 else t
    d["_PreferredWidth__value_raw"] = w
    return pw


def _length(inner):
    """Fast path of ``NrxXmlReader.read_length`` on the element of *inner* (a reader ``_on_element``)."""
    attrs = inner._attrs
    w = 0
    t = _PW_POINTS
    for a in attrs:
        if a.prefix == "xmlns":
            continue
        n = a.local
        if n == "w":
            v = a.value
            if _fast_nodes._INT9(v) is not None:
                k = int(v)
            elif _fast_paths.simple_number(v) is not None:
                k = round(float(v))
                if k > 2147483647:
                    k = 2147483647
                elif k < -2147483648:
                    k = -2147483648
            else:
                return None
            w = ((k + 0x8000) & 0xFFFF) - 0x8000
        elif n == "type":
            t = _shared_value(_M_LENGTH_TYPE, _xml_to_length_type, a.value)
        else:
            return None
    if attrs:
        inner._at = len(attrs) - 1
        inner._view = attrs[-1]
    return t, w


def _width(xml_reader, inner, c_info):
    """``xml_reader.read_length(c_info)`` on a child element."""
    r = _length(inner)
    if r is None:
        return xml_reader._read_length_port(c_info)
    return _new_width(r[0], r[1])


def _table_bound(pr) -> bool:
    """Binds this part on the first call."""
    if _PreferredWidth is None:
        _bind_table()
    return _PreferredWidth is not False and type(pr) is _TablePr and _pr_ok(pr)


def read_length(xml_reader, c_info):
    """Fast path of ``NrxXmlReader.read_length``."""
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    if _PreferredWidth is None:
        _bind_table()
    if _PreferredWidth is False:
        return _DECLINED
    r = _length(inner)
    if r is None:
        return _DECLINED
    return _new_width(r[0], r[1])


def read_table_margins(xml_reader, table_pr, c_info):
    """Fast path of ``docxtableprreader.read_margins``."""
    inner = _on_element(xml_reader)
    if inner is None or not _table_bound(table_pr):
        return _DECLINED
    while _next_child(inner, "tblCellMar"):
        spec = _TBL_MARGINS.get(inner._local)
        if spec is None:
            xml_reader.ignore_element()
            continue
        key, iso = spec
        if iso:
            c_info.mark_as_iso_transitional()
        r = _length(inner)
        _set_attr(table_pr, key, xml_reader._read_length_port(c_info).value_raw if r is None else r[1])
    return None


def read_cell_margins(xml_reader, cell_pr, c_info):
    """Fast path of ``NrxCellPrReaderBase.read_margins``."""
    inner = _on_element(xml_reader)
    if inner is None or not _pr_ok(cell_pr):
        return _DECLINED
    if _PreferredWidth is None:
        _bind_table()
    if _PreferredWidth is False:
        return _DECLINED
    while _next_child(inner, "tcMar"):
        spec = _CELL_MARGINS.get(inner._local)
        if spec is None:
            xml_reader.ignore_element()
            continue
        key, iso = spec
        if iso:
            c_info.mark_as_iso_transitional()
        r = _length(inner)
        if r is None:
            width = xml_reader._read_length_port(c_info)
            t, w = width.type_orig, width.value_raw
        else:
            t, w = r
        if t != 0:
            _set_attr(cell_pr, key, w)
    return None


def _look_value(v: str):
    """``nrx_to_table_style_options(hex_to_int(v))`` of ``read_table_style_look`` (a pure function of the string)."""
    return _nrx_to_table_style_options(_hex_to_int(v))


def _look(inner, c_info):
    """Fast path of ``docxtablestylelookreader.read_table_style_look`` for a reader ``_on_element``."""
    attrs = inner._attrs
    for a in attrs:
        if a.local in _LOOK_BITS and a.prefix != "xmlns" and a.value not in _ON_OFF:
            return _DECLINED
    v = _val(inner)
    result = _TSO_DEFAULT if not v else _shared_value(_M_LOOK, _look_value, v)
    n = int(result)
    if n < 0:
        return _DECLINED
    changed = False
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        spec = _LOOK_BITS.get(a.local)
        if spec is None:
            continue
        inner._at = i
        inner._view = a
        c_info.mark_as_iso_transitional()
        bit, inverted = spec
        if _ON_OFF[a.value] is not inverted:
            n |= bit
        else:
            n &= ~bit
        changed = True
    if attrs:
        inner._at = i
        inner._view = attrs[i]
    return _TSO(n) if changed else result


def read_table_style_look(xml_reader, c_info):
    """Fast path of ``docxtablestylelookreader.read_table_style_look``."""
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    if _PreferredWidth is None:
        _bind_table()
    if _PreferredWidth is False:
        return _DECLINED
    return _look(inner, c_info)


def _cell_spacing(xml_reader, inner, c_info):
    """``xml_reader.read_cell_spacing(c_info)`` on a child element."""
    t = "nil"
    for a in inner._attrs:
        if a.local == "type":
            t = a.value
            break
    if t != "nil":
        return _width(xml_reader, inner, c_info)
    return None


def _tbl_pr_common(reader, xml_reader, inner, table_pr, c_info):
    """Fast path of ``docxtableprreader.read_tbl_pr_common`` for the current child element."""
    spec = _TBL_COMMON.get(inner._local)
    if spec is None:
        xml_reader.ignore_element()
        return
    kind, key = spec
    if kind == _C_WIDTH:
        _set_attr(table_pr, key, _width(xml_reader, inner, c_info))
    elif kind == _C_IND:
        r = _length(inner)
        _set_attr(table_pr, key, xml_reader._read_length_port(c_info).value_raw if r is None else r[1])
    elif kind == _C_MARGINS:
        _docxtableprreader.read_margins(xml_reader, table_pr, c_info)
    elif kind == _C_BORDERS:
        _docxtableprreader.read_borders(xml_reader, table_pr, c_info)
    elif kind == _C_LOOK:
        options = _look(inner, c_info)
        if options is _DECLINED:
            options = _docxtablestylelookreader._read_table_style_look_port(xml_reader, c_info)
        _set_attr(table_pr, key, options)
    elif kind == _C_SHADING:
        shading = _fast_nodes.read_shading(xml_reader)
        if shading is None:
            shading = xml_reader._read_shading_port()
        _set_attr(table_pr, key, shading)
    elif kind == _C_JC:
        v = _val(inner)
        r = _M_TBL_JC.get(v, _MISS)
        if r is _MISS:
            r = _convert_ci(_M_TBL_JC, _xml_to_table_alignment, v, c_info)
        _set_attr(table_pr, key, r)
    elif kind == _C_LAYOUT:
        attrs = inner._attrs
        for a in attrs:
            if a.local == "type" and a.prefix != "xmlns":
                _set_attr(table_pr, key, a.value != "fixed")
        if attrs:
            inner._at = len(attrs) - 1
            inner._view = attrs[-1]
    elif kind == _C_SPACING:
        spacing = _cell_spacing(xml_reader, inner, c_info)
        if spacing is not None:
            _set_attr(table_pr, key, spacing)
    elif kind == _C_STRING:
        _set_attr(table_pr, key, _val(inner))
    else:
        _DocxAnnotationReader.read_table_pr_format_revision(reader, table_pr)


def read_tbl_pr_common(reader, table_pr):
    """Fast path of ``docxtableprreader.read_tbl_pr_common``."""
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None or not _table_bound(table_pr):
        return _DECLINED
    _tbl_pr_common(reader, xml_reader, inner, table_pr, reader.compliance_info)
    return None


def read_tbl_pr(reader, table_pr, is_style):
    """Fast path of ``docxtableprreader.read_tbl_pr``."""
    if reader.load_options.skip_formatting:
        return _DECLINED
    xml_reader = reader.xml_reader
    c_info = reader.compliance_info
    inner = _on_element(xml_reader)
    if inner is None or not _table_bound(table_pr):
        return _DECLINED
    parent = inner._local
    while _next_child(inner, parent):
        spec = _TBL_PR.get(inner._local)
        if spec is None:
            _tbl_pr_common(reader, xml_reader, inner, table_pr, c_info)
            continue
        kind, key = spec
        if kind == _T_ROW_BAND or kind == _T_COL_BAND:
            _set_attr(table_pr, key, _int_val(inner, xml_reader))
        elif kind == _T_STYLE:
            _set_attr(table_pr, key, reader.resolve_style_id_to_istd(_val(inner), _TABLE_NORMAL))
        elif kind == _T_BIDI:
            _set_attr(table_pr, key, _bool_val(inner, xml_reader))
        elif kind == _T_OVERLAP:
            if _val(inner) == "never":
                _set_attr(table_pr, key, False)
        elif not is_style:
            _docxtableprreader.read_tblp_pr(xml_reader, table_pr, c_info)
    if not is_style:
        reader.apply_default_style(table_pr, _TABLE)
    return None


def read_cell_pr(cell_pr_reader, reader, cell_pr):
    """Fast path of ``NrxCellPrReaderBase.read``."""
    if type(cell_pr_reader) is not _DocxCellPrReader:
        if _DocxCellPrReader is not None or type(cell_pr_reader) is not _bind_table():
            return _DECLINED
    if _PreferredWidth is False or reader.load_options.skip_formatting:
        return _DECLINED
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None or type(cell_pr) is not _CellPr or not _pr_ok(cell_pr):
        return _DECLINED
    c_info = reader.compliance_info
    parent = inner._local
    while _next_child(inner, parent):
        tag = inner._local
        spec = _TC_PR.get(tag)
        if spec is None:
            if not cell_pr_reader.read_format_specific(tag, reader, cell_pr):
                xml_reader.ignore_element()
            continue
        kind, key = spec
        if kind == _E_SHADING:
            shading = _fast_nodes.read_shading(xml_reader)
            if shading is None:
                shading = xml_reader._read_shading_port()
            _set_attr(cell_pr, key, shading)
        elif kind == _E_BORDERS:
            _CellPrBase.read_borders(reader, cell_pr, c_info)
        elif kind == _E_WIDTH:
            pw = _width(xml_reader, inner, c_info)
            _set_attr(cell_pr, key, pw)
            if pw.__dict__["_PreferredWidth__type"] == _PW_POINTS:
                _set_attr(cell_pr, _K["cell_width"], pw.__dict__["_PreferredWidth__value_raw"])
        elif kind == _E_CNF:
            xml_reader.ignore_element_no_warn()
        elif kind == _E_VALIGN:
            _set_attr(cell_pr, key, _shared_value(_M_CELL_VALIGN, _xml_to_cell_vertical_alignment, _val(inner)))
        elif kind == _E_SPAN:
            n = _int_val(inner, xml_reader)
            _set_attr(cell_pr, key, 1 if n == 0 else n)
        elif kind == _E_VMERGE or kind == _E_HMERGE:
            v = _val(inner)
            if v is None:
                v = "continue"
            _set_attr(cell_pr, key, _shared_value(_M_CELL_MERGE, _xml_to_cell_merge, v))
        elif kind == _E_MARGINS:
            _CellPrBase.read_margins(xml_reader, cell_pr, c_info)
        elif kind == _E_NOWRAP:
            _set_attr(cell_pr, key, not _bool_val(inner, xml_reader))
        elif kind == _E_BOOL:
            _set_attr(cell_pr, key, _bool_val(inner, xml_reader))
        elif kind == _E_BORDER:
            border = _fast_nodes.read_border(xml_reader)
            if border is None:
                border = xml_reader._read_border_port()
            _set_attr(cell_pr, key, border)
        elif kind == _E_TEXT_DIR:
            v = _val(inner)
            r = _M_TEXT_DIR.get(v, _MISS)
            if r is _MISS:
                r = _convert_ci(_M_TEXT_DIR, _xml_to_text_orientation, v, c_info)
            _set_attr(cell_pr, key, r)
        elif kind == _E_P:
            cell_pr_reader._NrxCellPrReaderBase__para_reader.read(reader)
        elif kind == _E_HEADER:
            reader.GlobalRowPr.set_attr(key, _bool_val(inner, xml_reader))
        else:
            cell_pr_reader.read(reader, cell_pr)
    if cell_pr.horizontal_merge == _PREVIOUS:
        _remove(cell_pr, _K["cell_pw"])
    return None


def _height(xml_reader, inner, table_pr, c_info):
    """Fast path of ``docxrowprreader.read_height`` (reader and properties checked)."""
    attrs = inner._attrs
    for a in attrs:
        if a.local != "val" and a.local != "hRule" and a.prefix != "xmlns":
            return _DECLINED
    rule = _HEIGHT_AT_LEAST
    val = 0
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        v = a.value
        if a.local == "hRule":
            rule = _shared_value(_M_HEIGHT_RULE, _xml_to_height_rule, v)
        elif not v.startswith(" "):
            k = _xml_int(v)
            if k is None:
                inner._at = i
                inner._view = a
                k = xml_reader.get_value_as_twips(c_info)
            val = k
    if attrs:
        inner._at = i
        inner._view = attrs[i]
    _set_attr(table_pr, _K["row_height"], _Height(rule, val))
    return None


def read_height(table_pr, xml_reader, c_info):
    """Fast path of ``docxrowprreader.read_height``."""
    inner = _on_element(xml_reader)
    if inner is None or not _pr_ok(table_pr):
        return _DECLINED
    if _PreferredWidth is None:
        _bind_table()
    if _PreferredWidth is False:
        return _DECLINED
    return _height(xml_reader, inner, table_pr, c_info)


def read_row_pr(reader, table_pr):
    """Fast path of ``docxrowprreader.read``."""
    if reader.load_options.skip_formatting:
        return _DECLINED
    xml_reader = reader.xml_reader
    c_info = reader.compliance_info
    inner = _on_element(xml_reader)
    if inner is None or not _table_bound(table_pr):
        return _DECLINED
    while _next_child(inner, "trPr"):
        spec = _TR_PR.get(inner._local)
        if spec is None:
            xml_reader.ignore_element()
            continue
        kind, key, key2 = spec
        if kind == _R_CNF:
            xml_reader.ignore_element_no_warn()
        elif kind == _R_NOT_BOOL:
            _set_attr(table_pr, key, not _bool_val(inner, xml_reader))
        elif kind == _R_HEIGHT:
            if _height(xml_reader, inner, table_pr, c_info) is _DECLINED:
                _docxrowprreader._read_height_port(table_pr, xml_reader, c_info)
        elif kind == _R_BOOL:
            _set_attr(table_pr, key, _bool_val(inner, xml_reader))
        elif kind == _R_INT:
            _set_attr(table_pr, key, _int_val(inner, xml_reader))
        elif kind == _R_WIDTH:
            pw = _width(xml_reader, inner, c_info)
            _set_attr(table_pr, key, pw)
            _set_attr(table_pr, key2, pw)
        elif kind == _R_JC:
            v = _val(inner)
            r = _M_TBL_JC.get(v, _MISS)
            if r is _MISS:
                r = _convert_ci(_M_TBL_JC, _xml_to_table_alignment, v, c_info)
            _set_attr(table_pr, key, r)
        elif kind == _R_SPACING:
            spacing = _cell_spacing(xml_reader, inner, c_info)
            if spacing is not None:
                _set_attr(table_pr, key, spacing)
        elif kind == _R_CHANGE:
            _DocxAnnotationReader.read_row_pr_format_revision(reader, table_pr)
        else:
            _DocxAnnotationReader.read_edit_revision(
                reader, table_pr, _EDIT_DELETION if inner._local == "del" else _EDIT_INSERTION)
    return None


def read_tbl_grid(xml_reader, table_pr, c_info):
    """Fast path of ``nrxtablegrid.read_tbl_grid``."""
    inner = _on_element(xml_reader)
    if inner is None or not _pr_ok(table_pr):
        return _DECLINED
    if _PreferredWidth is None:
        _bind_table()
    if _PreferredWidth is False:
        return _DECLINED
    grid = _IntList()
    _set_attr(table_pr, _K["grid"], grid)
    while _next_child(inner, "tblGrid"):
        n = inner._local
        if n == "gridCol":
            width = 0
            attrs = inner._attrs
            i = -1
            for a in attrs:
                i += 1
                if a.local != "w" or a.prefix == "xmlns":
                    continue
                k = _xml_int(a.value)
                if k is None:
                    inner._at = i
                    inner._view = a
                    k = xml_reader.get_value_as_twips(c_info)
                width = k
            if attrs:
                inner._at = i
                inner._view = attrs[i]
            grid.add(width)
        elif n == "tblGridChange":
            _nrxtablegrid.read_tbl_grid_change(xml_reader, table_pr, c_info)
        else:
            xml_reader.ignore_element()
    _nrxtablegrid.backup_table_grid(table_pr)
    return None


_SectBase = _DocxSectPrReader = None
_TextColumn = _TextColumnCollectionInternal = None
_cast_int_to_short = _from_text_orientation = None
_xml_to_orientation = _xml_to_doc_grid_type = _xml_to_section_start = _xml_to_page_vertical_alignment = None
_xml_to_page_border_applies_to = _xml_to_page_border_distance_from = None
_SECTION = None
_NrxRunReaderBase = _RunPr = _nrxsettingsreader = None
_hex_int = _fast_styles._hex_int
_M_ORIENT: dict = {}
_M_GRID_TYPE: dict = {}
_M_SECTION_START: dict = {}
_M_PAGE_VALIGN: dict = {}
_M_BORDER_APPLIES: dict = {}
_M_BORDER_FROM: dict = {}
_PG_SZ: dict = {}
_PG_MAR: dict = {}
_DOC_GRID: dict = {}
_COLS: dict = {}
_PG_BORDERS: dict = {}
_SECT_BORDERS: dict = {}
_SECT: dict = {}
_S_TWIPS, _S_SHORT, _S_INT, _S_BOOL, _S_ENUM = range(5)
_B_ORDER, _B_APPLIES, _B_FROM = range(3)
(_X_TYPE, _X_PG_SZ, _X_PG_MAR, _X_PAPER, _X_BORDERS, _X_LN_NUM, _X_PG_NUM, _X_COLS, _X_NOT_BOOL, _X_VALIGN, _X_BOOL,
 _X_TEXT_DIR, _X_GRID, _X_BR, _X_FN_COLS, _X_P, _X_TBL, _X_PAGES) = range(18)


def _bind_sect():
    """Take the port's classes, functions and keys of section properties (first call)."""
    global _SectBase, _DocxSectPrReader, _TextColumn, _TextColumnCollectionInternal, _cast_int_to_short
    global _from_text_orientation, _xml_to_orientation, _xml_to_doc_grid_type, _xml_to_section_start
    global _xml_to_page_vertical_alignment, _xml_to_page_border_applies_to, _xml_to_page_border_distance_from
    global _SECTION, _MINOR, _UNKNOWN_SOURCE, _NrxRunReaderBase, _RunPr, _nrxsettingsreader
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.formatting import sectattr as sa
    from aspose.words_foss.model.nodes.nodetype import NodeType
    from aspose.words_foss.model.sections import textfloworientationconverter
    from aspose.words_foss.model.sections.textcolumn import TextColumn
    from aspose.words_foss.model.sections.textcolumncollectioninternal import TextColumnCollectionInternal
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.rw.docx.reader.docxsectprreader import DocxSectPrReader
    from aspose.words_foss.rw.nrx import nrxsectenum as se
    from aspose.words_foss.rw.nrx.reader import nrxsettingsreader
    from aspose.words_foss.rw.nrx.reader.nrxrunreaderbase import NrxRunReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxsectprreaderbase import NrxSectPrReaderBase
    if _PreferredWidth is None:
        _bind_table()
    _SectBase, _DocxSectPrReader = NrxSectPrReaderBase, DocxSectPrReader
    _TextColumn, _TextColumnCollectionInternal = TextColumn, TextColumnCollectionInternal
    _cast_int_to_short = mathutil.cast_int_to_short
    _from_text_orientation = textfloworientationconverter.from_text_orientation
    _xml_to_orientation, _xml_to_doc_grid_type = se.xml_to_orientation, se.xml_to_doc_grid_type
    _xml_to_section_start, _xml_to_page_vertical_alignment = se.xml_to_section_start, se.xml_to_page_vertical_alignment
    _xml_to_page_border_applies_to = se.xml_to_page_border_applies_to
    _xml_to_page_border_distance_from = se.xml_to_page_border_distance_from
    _SECTION = NodeType.Section
    _NrxRunReaderBase, _RunPr, _nrxsettingsreader = NrxRunReaderBase, RunPr, nrxsettingsreader
    _MINOR, _UNKNOWN_SOURCE = WarningType.MinorFormattingLoss, WarningSource.Unknown
    _PG_SZ.update({"w": (_S_TWIPS, sa.PageWidth), "h": (_S_TWIPS, sa.PageHeight),
                   "orient": (_S_ENUM, sa.Orientation), "code": (_S_INT, sa.PaperCode)})
    _PG_MAR.update({"top": (_S_TWIPS, sa.TopMargin), "right": (_S_TWIPS, sa.RightMargin),
                    "bottom": (_S_TWIPS, sa.BottomMargin), "left": (_S_TWIPS, sa.LeftMargin),
                    "header": (_S_SHORT, sa.HeaderDistance), "footer": (_S_SHORT, sa.FooterDistance),
                    "gutter": (_S_TWIPS, sa.Gutter)})
    _DOC_GRID.update({"type": (_S_ENUM, sa.GridType), "linePitch": (_S_INT, sa.LinePitch),
                      "line-pitch": (_S_INT, sa.LinePitch), "charSpace": (_S_INT, sa.CharSpace),
                      "char-space": (_S_INT, sa.CharSpace)})
    _COLS.update({"num": (_S_INT, sa.ColumnsCount), "sep": (_S_BOOL, sa.ColumnsLineBetween),
                  "space": (_S_TWIPS, sa.ColumnsSpacing), "equalWidth": (_S_BOOL, sa.ColumnsEvenlySpaced)})
    _PG_BORDERS.update({"zOrder": (_B_ORDER, sa.BorderAlwaysInFront), "z-order": (_B_ORDER, sa.BorderAlwaysInFront),
                        "display": (_B_APPLIES, sa.BorderAppliesTo), "offsetFrom": (_B_FROM, sa.BorderDistanceFrom),
                        "offset-from": (_B_FROM, sa.BorderDistanceFrom)})
    _SECT_BORDERS.update({"top": (sa.BorderTop, False), "left": (sa.BorderLeft, False),
                          "bottom": (sa.BorderBottom, False), "right": (sa.BorderRight, False)})
    sect = {"type": (_X_TYPE, sa.SectionStart), "pgSz": (_X_PG_SZ, 0), "pgMar": (_X_PG_MAR, 0),
            "paperSrc": (_X_PAPER, 0), "pgBorders": (_X_BORDERS, 0), "lnNumType": (_X_LN_NUM, 0),
            "pgNumType": (_X_PG_NUM, 0), "cols": (_X_COLS, 0), "formProt": (_X_NOT_BOOL, sa.Unlocked),
            "vAlign": (_X_VALIGN, sa.VerticalAlignment), "noEndnote": (_X_BOOL, sa.SuppressEndnotes),
            "titlePg": (_X_BOOL, sa.DifferentFirstPageHeaderFooter), "textDirection": (_X_TEXT_DIR, sa.TextFlow),
            "textFlow": (_X_TEXT_DIR, sa.TextFlow), "bidi": (_X_BOOL, sa.Bidi), "rtlGutter": (_X_BOOL, sa.RtlGutter),
            "docGrid": (_X_GRID, 0), "br": (_X_BR, 0), "footnoteColumns": (_X_FN_COLS, sa.FootnoteColumns),
            "p": (_X_P, 0), "tbl": (_X_TBL, 0)}
    sect.update({n: (_X_PAGES, 0) for n in ("bookFoldPrinting", "bookFoldRevPrinting", "mirrorMargins",
                                            "printTwoOnOne")})
    _SECT.update(sect)
    _K["rsid"], _K["columns"] = sa.Rsid, sa.Columns
    return DocxSectPrReader


def _sect_attrs(xml_reader, inner, pr, spec: dict, memory, conversion, c_info):
    """An attribute leaf of the section properties (reader and properties checked)."""
    attrs = inner._attrs
    for a in attrs:
        if a.prefix == "xmlns":
            continue
        s = spec.get(a.local)
        if s is None or (s[0] == _S_BOOL and a.value not in _ON_OFF):
            return _DECLINED
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        kind, key = spec[a.local]
        v = a.value
        if kind == _S_TWIPS or kind == _S_SHORT:
            n = _xml_int(v)
            if n is None:
                inner._at = i
                inner._view = a
                n = xml_reader.get_value_as_twips(c_info)
            _set_attr(pr, key, n if kind == _S_TWIPS else _cast_int_to_short(n))
        elif kind == _S_INT:
            n = _xml_int(v)
            if n is None:
                inner._at = i
                inner._view = a
                n = xml_reader.value_as_int
            _set_attr(pr, key, n)
        elif kind == _S_BOOL:
            _set_attr(pr, key, _ON_OFF[v])
        else:
            _set_attr(pr, key, _shared_value(memory, conversion, v))
    if attrs:
        inner._at = i
        inner._view = attrs[i]
    return None


def _sect_leaf(xml_reader, sect_pr):
    """The ``XmlTextReader`` for a section leaf / container path, or None (declined)."""
    inner = _on_element(xml_reader)
    if inner is None or not _pr_ok(sect_pr):
        return None
    if _SectBase is None:
        _bind_sect()
    if _PreferredWidth is False:
        return None
    return inner


def read_page_size(xml_reader, sect_pr, c_info):
    """Fast path of ``NrxSectPrReaderBase.read_page_size``."""
    inner = _sect_leaf(xml_reader, sect_pr)
    if inner is None:
        return _DECLINED
    return _sect_attrs(xml_reader, inner, sect_pr, _PG_SZ, _M_ORIENT, _xml_to_orientation, c_info)


def read_page_margins(xml_reader, sect_pr, c_info):
    """Fast path of ``NrxSectPrReaderBase.read_page_margins``."""
    inner = _sect_leaf(xml_reader, sect_pr)
    if inner is None:
        return _DECLINED
    return _sect_attrs(xml_reader, inner, sect_pr, _PG_MAR, None, None, c_info)


def read_doc_grid(xml_reader, sect_pr):
    """Fast path of ``NrxSectPrReaderBase.read_doc_grid``."""
    inner = _sect_leaf(xml_reader, sect_pr)
    if inner is None:
        return _DECLINED
    return _sect_attrs(xml_reader, inner, sect_pr, _DOC_GRID, _M_GRID_TYPE, _xml_to_doc_grid_type, None)


def read_cols(xml_reader, sect_pr, c_info):
    """Fast path of ``NrxSectPrReaderBase.read_cols``."""
    inner = _sect_leaf(xml_reader, sect_pr)
    if inner is None:
        return _DECLINED
    if _sect_attrs(xml_reader, inner, sect_pr, _COLS, None, None, c_info) is _DECLINED:
        return _DECLINED
    cols = _TextColumnCollectionInternal()
    while _next_child(inner, "cols"):
        if inner._local != "col":
            xml_reader.warn(_MINOR, _UNKNOWN_SOURCE, inner._local)
            continue
        attrs = inner._attrs
        if any(a.local != "w" and a.local != "space" and a.prefix != "xmlns" for a in attrs):
            cols.add(_SectBase.read_col(xml_reader, c_info))
            continue
        col = _TextColumn()
        i = -1
        for a in attrs:
            i += 1
            if a.prefix == "xmlns":
                continue
            n = _xml_int(a.value)
            if n is None:
                inner._at = i
                inner._view = a
                n = xml_reader.get_value_as_twips(c_info)
            if a.local == "w":
                col.raw_width = n
            else:
                col.raw_space_after = n
        if attrs:
            inner._at = i
            inner._view = attrs[i]
        cols.add(col)
    if cols.count > 0:
        _set_attr(sect_pr, _K["columns"], cols)
    return None


def read_sect_borders(xml_reader, sect_pr):
    """Fast path of ``NrxSectPrReaderBase.read_borders``."""
    inner = _sect_leaf(xml_reader, sect_pr)
    if inner is None:
        return _DECLINED
    attrs = inner._attrs
    for a in attrs:
        if a.prefix == "xmlns":
            continue
        s = _PG_BORDERS.get(a.local)
        if s is None or (s[0] == _B_ORDER and a.value != "front" and a.value != "back"):
            return _DECLINED
    for a in attrs:
        if a.prefix == "xmlns":
            continue
        kind, key = _PG_BORDERS[a.local]
        if kind == _B_ORDER:
            _set_attr(sect_pr, key, a.value == "front")
        elif kind == _B_APPLIES:
            _set_attr(sect_pr, key, _shared_value(_M_BORDER_APPLIES, _xml_to_page_border_applies_to, a.value))
        else:
            _set_attr(sect_pr, key, _shared_value(_M_BORDER_FROM, _xml_to_page_border_distance_from, a.value))
    if attrs:
        inner._at = len(attrs) - 1
        inner._view = attrs[-1]
    _borders(xml_reader, inner, sect_pr, "pgBorders", _SECT_BORDERS, None, _U_WARN)
    return None


def read_sect_pr(sect_pr_reader, reader, sect_pr):
    """Fast path of ``NrxSectPrReaderBase.read``."""
    if type(sect_pr_reader) is not _DocxSectPrReader:
        if _DocxSectPrReader is not None or type(sect_pr_reader) is not _bind_sect():
            return _DECLINED
    xml_reader = reader.xml_reader
    inner = _sect_leaf(xml_reader, sect_pr)
    if inner is None:
        return _DECLINED
    c_info = reader.compliance_info
    has_block_level = reader.is_block_level_global_sect_pr
    has_headers_footers = reader.cur_container.get_ancestor(_SECTION).headers_footers.count > 0
    if reader.is_docx:
        attrs = inner._attrs
        for a in attrs:
            if a.local == "rsidSect" and a.prefix != "xmlns":
                rsid = _hex_int(a.value)
                if rsid != -2147483648:
                    _set_attr(sect_pr, _K["rsid"], rsid)
        if attrs:
            inner._at = len(attrs) - 1
            inner._view = attrs[-1]
    while _next_child(inner, "sectPr"):
        local = inner._local
        spec = _SECT.get(local)
        if spec is None:
            sect_pr_reader.read_format_specific(local, reader, sect_pr, has_block_level, has_headers_footers)
            continue
        kind, key = spec
        if kind == _X_PG_SZ:
            if _sect_attrs(xml_reader, inner, sect_pr, _PG_SZ, _M_ORIENT, _xml_to_orientation, c_info) is _DECLINED:
                _SectBase._read_page_size_port(xml_reader, sect_pr, c_info)
        elif kind == _X_PG_MAR:
            if _sect_attrs(xml_reader, inner, sect_pr, _PG_MAR, None, None, c_info) is _DECLINED:
                _SectBase._read_page_margins_port(xml_reader, sect_pr, c_info)
        elif kind == _X_COLS:
            _SectBase.read_cols(xml_reader, sect_pr, c_info)
        elif kind == _X_GRID:
            if _sect_attrs(xml_reader, inner, sect_pr, _DOC_GRID, _M_GRID_TYPE, _xml_to_doc_grid_type,
                           None) is _DECLINED:
                _SectBase._read_doc_grid_port(xml_reader, sect_pr)
        elif kind == _X_TYPE:
            _set_attr(sect_pr, key, _shared_value(_M_SECTION_START, _xml_to_section_start, _val(inner)))
        elif kind == _X_BOOL:
            _set_attr(sect_pr, key, _bool_val(inner, xml_reader))
        elif kind == _X_NOT_BOOL:
            _set_attr(sect_pr, key, not _bool_val(inner, xml_reader))
        elif kind == _X_VALIGN:
            _set_attr(sect_pr, key, _shared_value(_M_PAGE_VALIGN, _xml_to_page_vertical_alignment, _val(inner)))
        elif kind == _X_TEXT_DIR:
            v = _val(inner)
            r = _M_TEXT_DIR.get(v, _MISS)
            if r is _MISS:
                r = _convert_ci(_M_TEXT_DIR, _xml_to_text_orientation, v, c_info)
            _set_attr(sect_pr, key, _from_text_orientation(r))
        elif kind == _X_FN_COLS:
            n = _int_val(inner, xml_reader)
            if n > 0:
                _set_attr(sect_pr, key, n)
                c_info.is_docx_extensions = True
        elif kind == _X_BORDERS:
            _SectBase.read_borders(xml_reader, sect_pr)
        elif kind == _X_PAPER:
            _SectBase.read_paper_source(xml_reader, sect_pr)
        elif kind == _X_LN_NUM:
            _SectBase.read_line_number_type(xml_reader, sect_pr, c_info)
        elif kind == _X_PG_NUM:
            _SectBase.read_page_number_type(reader, sect_pr)
        elif kind == _X_BR:
            xml_reader.run_text_builder.append(_NrxRunReaderBase.read_break(xml_reader, _RunPr()))
        elif kind == _X_P:
            _SectBase.resilent_para_read(reader)
        elif kind == _X_TBL:
            from aspose.words_foss.rw.docx.reader import docxtablereader
            docxtablereader.read(reader)
        else:
            _nrxsettingsreader.read_multiple_pages_type(reader, reader.document.doc_pr)
    return None

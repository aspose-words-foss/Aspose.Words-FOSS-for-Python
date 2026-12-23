"""Fast paths of the port's readers of the numbering part (``numbering.xml``)."""
from __future__ import annotations

import re

from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_nodes, _fast_styles

_DECLINED = _fast_paths.DECLINED
_next_child = _fast_paths.next_child
_on_element = _fast_styles._on_element
_val = _fast_styles._val
_int_val = _fast_styles._int_val
_bool_val = _fast_styles._bool_val
_hex_int = _fast_styles._hex_int
_HEX8 = _fast_styles._HEX8
_ON_OFF = _fast_nodes._ON_OFF
_shared_value = _fast_nodes.shared_value
_DIGITS18 = re.compile(r"[0-9]{1,18}", re.ASCII).fullmatch
_INT_MIN = -2147483648

_DocxNumberingReader = None
_ListDef = _ListLevel = _List = _ListLevelOverride = None
_HYBRID = _SINGLE_LEVEL = _NUMBER_NONE = _CUSTOM = _WORD_2013 = None
_STYLE_NIL = _STYLE_NO_LIST = 0
_hex_8_to_int = _xml_to_list_level = _get_value_or_null = None
_docx_to_list_type = _docx_to_number_style = _docx_to_list_trailing_character = _docx_to_list_level_alignment = None
_M_LIST_TYPE: dict = {}
_M_NUMBER_STYLE: dict = {}
_M_TRAILING: dict = {}

(_L_START, _L_NUM_FMT, _L_RESTART, _L_P_STYLE, _L_IS_LGL, _L_SUFF, _L_TEXT, _L_PIC_BULLET, _L_LEGACY, _L_JC, _L_PPR,
 _L_RPR, _L_ALTERNATE) = range(13)
_LEVEL_CHILDREN = {"start": _L_START, "numFmt": _L_NUM_FMT, "lvlRestart": _L_RESTART, "pStyle": _L_P_STYLE,
                   "isLgl": _L_IS_LGL, "suff": _L_SUFF, "lvlText": _L_TEXT, "lvlPicBulletId": _L_PIC_BULLET,
                   "legacy": _L_LEGACY, "lvlJc": _L_JC, "pPr": _L_PPR, "rPr": _L_RPR,
                   "AlternateContent": _L_ALTERNATE}


def _bind():
    """Take the port's classes and functions (first call)."""
    global _DocxNumberingReader, _ListDef, _ListLevel, _List, _ListLevelOverride, _HYBRID, _SINGLE_LEVEL
    global _NUMBER_NONE, _CUSTOM, _WORD_2013, _STYLE_NIL, _STYLE_NO_LIST, _hex_8_to_int, _xml_to_list_level
    global _get_value_or_null, _docx_to_list_type, _docx_to_number_style, _docx_to_list_trailing_character
    global _docx_to_list_level_alignment
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.model.lists import list as list_mod
    from aspose.words_foss.model.lists.listdef import ListDef
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listleveloverride import ListLevelOverride
    from aspose.words_foss.model.lists.listtype import ListType
    from aspose.words_foss.model.nrx import docxenum, nrxxmlutil
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.rw.docx import docxnumberingenum
    from aspose.words_foss.rw.docx.reader.docxnumberingreader import DocxNumberingReader
    _ListDef, _ListLevel, _List, _ListLevelOverride = ListDef, ListLevel, list_mod.List, ListLevelOverride
    _HYBRID, _SINGLE_LEVEL = ListType.HybridMultiLevel, ListType.SingleLevel
    _NUMBER_NONE, _CUSTOM = NumberStyle.None_, NumberStyle.Custom
    _WORD_2013 = MsWordVersionCore.Word2013
    _STYLE_NIL, _STYLE_NO_LIST = styleindex.Nil, styleindex.NoList
    _hex_8_to_int, _xml_to_list_level = nrxxmlutil.hex_8_to_int, nrxxmlutil.xml_to_list_level
    _get_value_or_null = dictionaryextension.get_value_or_null
    _docx_to_list_type = docxnumberingenum.docx_to_list_type
    _docx_to_number_style = docxenum.docx_to_number_style
    _docx_to_list_trailing_character = docxnumberingenum.docx_to_list_trailing_character
    _docx_to_list_level_alignment = docxnumberingenum.docx_to_list_level_alignment
    _DocxNumberingReader = DocxNumberingReader
    return DocxNumberingReader


def _ok(num_reader) -> bool:
    """Whether *num_reader* is exactly ``DocxNumberingReader`` (binds this module on the first call)."""
    if type(num_reader) is _DocxNumberingReader:
        return True
    return _DocxNumberingReader is None and type(num_reader) is _bind()


def _hex8(v):
    """``nrxxmlutil.hex_8_to_int(v)``."""
    if v is not None and _HEX8(v) is not None:
        return _hex_int(v)
    return _hex_8_to_int(v)


def _attr_bool(xml_reader, inner, i, a):
    """``value_as_bool`` of attribute *a* (index *i*)."""
    b = _ON_OFF.get(a.value)
    if b is None:
        inner._at = i
        inner._view = a
        b = xml_reader.value_as_bool
    return b


def read_abstract_num(num_reader, reader):
    """Fast path of ``DocxNumberingReader.read_abstract_num``."""
    if not _ok(num_reader):
        return _DECLINED
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    doc = reader.document
    abstract_num_id = 0
    lstid_specified = False
    restart_numbering_after_break = False
    lsid = 0
    list_type = _HYBRID
    template_code = 0
    name = None
    sti = None
    list_def = None
    attrs = inner._attrs
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        local = a.local
        if local == "abstractNumId":
            v = a.value
            if _DIGITS18(v) is not None:
                abstract_num_id = (((int(v) & 0xFFFFFFFF) + 2 ** 31) & 0xFFFFFFFF) - 2 ** 31
            else:
                inner._at = i
                inner._view = a
                abstract_num_id = xml_reader.value_as_truncated_int
            if num_reader.contains_abstract_num_id(reader, abstract_num_id):
                inner._at = i
                inner._view = a
                return None
        elif local == "restartNumberingAfterBreak":
            reader.compliance_info.mark_as_has_docx_extensions_of(_WORD_2013)
            restart_numbering_after_break = _attr_bool(xml_reader, inner, i, a)
    if attrs:
        inner._at = i
        inner._view = attrs[i]
    lvl_order_number = 0
    while _next_child(inner, "abstractNum"):
        tag = inner._local
        if tag == "lvl":
            if list_def is None:
                list_def = _ListDef(doc, lsid, list_type, template_code)
                list_def.name = name
            ilvl = xml_reader.read_int_attribute("ilvl", 0)
            if not (list_type == _SINGLE_LEVEL and ilvl > 0):
                if ilvl == -1 and lvl_order_number > 0:
                    list_def.levels[0].number_style = _NUMBER_NONE
                    list_def.levels[0].number_format = ""
                    list_def.levels[0].para_pr.clear()
                    reader.xml_reader.ignore_element()
                else:
                    if ilvl == -1 or ilvl >= list_def.levels.count:
                        ilvl = 0
                    num_reader.read_num_level(list_def.levels[ilvl], reader)
                lvl_order_number += 1
        elif tag == "nsid":
            lstid_specified = True
            lsid = _hex_int(_val(inner))
            if lsid != _INT_MIN:
                if list_def is not None:
                    list_def.set_list_def_id(lsid)
        elif tag == "multiLevelType":
            list_type = _shared_value(_M_LIST_TYPE, _docx_to_list_type, _val(inner))
        elif tag == "tmpl":
            template_code = _hex8(_val(inner))
        elif tag == "name":
            name = _val(inner)
        elif tag == "styleLink" or tag == "numStyleLink":
            sti = _val(inner)
        else:
            xml_reader.ignore_element()
    existing_list_def = doc.lists.get_list_def_by_list_def_id(lsid)
    if existing_list_def is not None:
        reader.abstract_num_id_to_list_def[abstract_num_id] = existing_list_def
    else:
        if list_def is None:
            list_def = _ListDef(doc, lsid, list_type, template_code)
            list_def.name = name
        if not lstid_specified:
            lsid = doc.lists.make_unique_list_def_id()
            list_def.set_list_def_id(lsid)
        if sti is not None:
            list_def.list_style_istd = reader.resolve_style_id_to_istd(sti, _STYLE_NO_LIST)
        list_def.is_restart_at_each_section = restart_numbering_after_break
        doc.lists.add_list_def(list_def)
        reader.abstract_num_id_to_list_def[abstract_num_id] = list_def
    return None


def read_num_level(num_reader, level, reader):
    """Fast path of ``DocxNumberingReader.read_num_level``."""
    if not _ok(num_reader):
        return _DECLINED
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    is_tentative = False
    i = -1
    for a in inner._attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        local = a.local
        if local == "tplc":
            v = a.value
            if _HEX8(v) is None:
                inner._at = i
                inner._view = a
                _hex_8_to_int(v)
        elif local == "tentative":
            is_tentative = _attr_bool(xml_reader, inner, i, a)
    inner._at = -1
    inner._view = None
    level.IsTentative = is_tentative
    level.start_at = 0
    num_reader.read_level_children(level, reader)
    return None


def read_level_children(num_reader, level, reader):
    """Fast path of ``DocxNumberingReader.read_level_children``."""
    if not _ok(num_reader):
        return _DECLINED
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    compliance_info = reader.compliance_info
    tag = inner._local
    num_reader._DocxNumberingReader__is_level_start_read = False
    children = _LEVEL_CHILDREN
    while _next_child(inner, tag):
        kind = children.get(inner._local)
        if kind is None:
            xml_reader.ignore_element()
        elif kind == _L_START:
            level.set_start_at_safe(_int_val(inner, xml_reader))
            num_reader._DocxNumberingReader__is_level_start_read = True
        elif kind == _L_NUM_FMT:
            level.number_style = _shared_value(_M_NUMBER_STYLE, _docx_to_number_style, _val(inner))
            if level.number_style == _CUSTOM:
                fmt = ""
                for a in inner._attrs:
                    if a.local == "format":
                        fmt = a.value
                        break
                level.custom_number_style = fmt
        elif kind == _L_TEXT:
            attrs = inner._attrs
            i = -1
            for a in attrs:
                i += 1
                if a.prefix == "xmlns":
                    continue
                local = a.local
                if local == "val":
                    v = a.value
                    level.set_number_format_safe(v if "%" not in v else _xml_to_list_level(v))
                elif local == "null":
                    if _attr_bool(xml_reader, inner, i, a):
                        level.set_number_format_safe("")
            if attrs:
                inner._at = i
                inner._view = attrs[i]
        elif kind == _L_JC:
            level.alignment = _docx_to_list_level_alignment(_val(inner), compliance_info)
        elif kind == _L_PPR:
            num_reader._DocxNumberingReader__para_pr_reader.read(reader, level.para_pr, level.run_pr)
        elif kind == _L_RPR:
            num_reader._DocxNumberingReader__run_pr_reader.read(reader, level.run_pr)
        elif kind == _L_P_STYLE:
            level.para_style_istd = reader.resolve_style_id_to_istd(_val(inner), _STYLE_NIL)
        elif kind == _L_SUFF:
            level.trailing_character = _shared_value(_M_TRAILING, _docx_to_list_trailing_character, _val(inner))
        elif kind == _L_RESTART:
            level.set_restart_after_level_safe(_int_val(inner, xml_reader) - 1)
        elif kind == _L_IS_LGL:
            level.is_legal = _bool_val(inner, xml_reader)
        elif kind == _L_PIC_BULLET:
            level.picture_bullet_id = _int_val(inner, xml_reader)
            translation = reader.picture_bullet_translation
            bullet_id = level.picture_bullet_id
            translated_id = translation.index(bullet_id) if bullet_id in translation else -1
            if translated_id >= 0:
                level.picture_bullet_id = translated_id
        elif kind == _L_LEGACY:
            while xml_reader.move_to_next_attribute():
                attr_name = xml_reader.local_name
                if attr_name == "legacy":
                    level.legacy = xml_reader.value_as_bool
                elif attr_name == "legacySpace":
                    level.legacy_space = xml_reader.get_value_as_twips(compliance_info)
                elif attr_name == "legacyIndent":
                    level.legacy_indent = xml_reader.get_value_as_twips(compliance_info)
        else:
            num_reader.read_alternate_content(level, reader)
    return None


def read_num(num_reader, reader):
    """Fast path of ``DocxNumberingReader.read_num``."""
    if not _ok(num_reader):
        return _DECLINED
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    doc = reader.document
    ilfo = xml_reader.read_int_attribute("numId", 0)
    lst = doc.lists.get_list_by_list_id(ilfo)
    if lst is None:
        lst = _List(doc, ilfo)
    lst.durable_id = xml_reader.read_int_attribute("durableId", 0)
    while _next_child(inner, "num"):
        tag = inner._local
        if tag == "abstractNumId":
            list_def = _get_value_or_null(reader.abstract_num_id_to_list_def, _int_val(inner, xml_reader))
            if list_def is not None:
                lst.list_def_id = list_def.list_def_id
        elif tag == "lvlOverride":
            ilvl = xml_reader.read_int_attribute("ilvl", 0)
            level_override = _ListLevelOverride(doc, ilvl)
            level_override.IsStartAt = False
            level_override.IsFormatting = False
            while _next_child(inner, "lvlOverride"):
                override_tag = inner._local
                if override_tag == "startOverride":
                    level_override.IsStartAt = True
                    level_override.StartAtRaw = _int_val(inner, xml_reader)
                elif override_tag == "lvl":
                    level_override.IsFormatting = True
                    num_reader.read_num_level(level_override.list_level, reader)
                else:
                    xml_reader.ignore_element()
            if (not num_reader._DocxNumberingReader__is_level_start_read
                    and level_override.IsStartAt
                    and _ListLevel.is_start_at_valid(level_override.StartAtRaw)):
                level_override.list_level.start_at = level_override.StartAtRaw
            lst.overrides.add(level_override)
        else:
            xml_reader.ignore_element()
    num_reader.validate_overrides(lst)
    doc.lists.add_list(lst)
    return None

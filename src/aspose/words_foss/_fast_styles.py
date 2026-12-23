"""Fast paths of the port's readers of the styles part and the theme fonts."""
from __future__ import annotations

import re

from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_nodes

_DECLINED = _fast_paths.DECLINED
_next_child = _fast_paths.next_child
_ON_OFF = _fast_nodes._ON_OFF
_xml_int = _fast_nodes._xml_int
_HEX8 = re.compile(r"[0-9A-Fa-f]{1,8}", re.ASCII).fullmatch
_INT_MIN = -2147483648

_DocxXmlReader = None
_XmlTextReader = None
_DocxStylesReader = None
_DocxThemeReader = None
_LatentStyle = None
_STI_USER = None
_xml_to_style_identifier = None
_docx_to_style_type = None
_PARAGRAPH = None
_Style = None
_TableStyle = None
_NrxUnresolvedStylePart = None
_set_style_name_and_identifiers = None
_try_hex_to_int = None
_cellattr = None
_docxrowprreader = None
_docxtableprreader = None
_docxreaderfactory = None
_ConditionalStyle = None
_OVERRIDE_NONE = None
_xml_to_table_style_override_type = None
_ParaPr = None
_RunPr = None
_TablePr = None
_CellPr = None
_ThemeFonts = None
_ThemeSupplementalFont = None
_FontInfo = None
_FontPitch = None
_hex_to_bytes = None

_style_identifiers: dict = {}


def _bind():
    """Take the port's classes and functions (first call)."""
    global _DocxXmlReader, _XmlTextReader, _DocxStylesReader, _DocxThemeReader, _LatentStyle, _STI_USER
    global _xml_to_style_identifier, _docx_to_style_type, _PARAGRAPH, _Style, _TableStyle, _NrxUnresolvedStylePart
    global _set_style_name_and_identifiers, _try_hex_to_int, _cellattr, _docxrowprreader, _docxtableprreader
    global _docxreaderfactory, _ConditionalStyle, _OVERRIDE_NONE, _xml_to_table_style_override_type, _ParaPr, _RunPr
    global _TablePr, _CellPr, _ThemeFonts, _ThemeSupplementalFont, _FontInfo, _FontPitch, _hex_to_bytes
    from dotnet.xml.xmltextreader import XmlTextReader
    from aspose.words_foss.model.fonts.fontinfo import FontInfo
    from aspose.words_foss.model.fonts.fontpitch import FontPitch
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.model.nrx.docxenum import docx_to_style_type
    from aspose.words_foss.model.nrx.nrxxmlutil import hex_to_bytes, try_hex_to_int
    from aspose.words_foss.model.styles import styleconvertutil
    from aspose.words_foss.model.styles.conditionalstyle import ConditionalStyle
    from aspose.words_foss.model.styles.latentstyle import LatentStyle
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
    from aspose.words_foss.model.styles.styletype import StyleType
    from aspose.words_foss.model.styles.tablestyle import TableStyle
    from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.themes.themefonts import ThemeFonts
    from aspose.words_foss.model.themes.themesupplementalfont import ThemeSupplementalFont
    from aspose.words_foss.rw.docx.reader import docxreaderfactory, docxrowprreader, docxtableprreader
    from aspose.words_foss.rw.docx.reader.docxstylesreader import DocxStylesReader
    from aspose.words_foss.rw.docx.reader.docxthemereader import DocxThemeReader
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from aspose.words_foss.rw.nrx.reader.nrxstyleutil import set_style_name_and_identifiers
    from aspose.words_foss.rw.nrx.reader.nrxunresolvedstylepart import NrxUnresolvedStylePart
    _XmlTextReader, _DocxStylesReader, _DocxThemeReader = XmlTextReader, DocxStylesReader, DocxThemeReader
    _LatentStyle, _STI_USER = LatentStyle, StyleIdentifier.User
    _xml_to_style_identifier = styleconvertutil.xml_to_style_identifier
    _docx_to_style_type, _PARAGRAPH = docx_to_style_type, StyleType.Paragraph
    _Style, _TableStyle, _NrxUnresolvedStylePart = Style, TableStyle, NrxUnresolvedStylePart
    _set_style_name_and_identifiers, _try_hex_to_int = set_style_name_and_identifiers, try_hex_to_int
    _cellattr, _docxrowprreader, _docxtableprreader = cellattr, docxrowprreader, docxtableprreader
    _docxreaderfactory = docxreaderfactory
    _ConditionalStyle, _OVERRIDE_NONE = ConditionalStyle, TableStyleOverrideType.None_
    _xml_to_table_style_override_type = styleconvertutil.xml_to_table_style_override_type
    _ParaPr, _RunPr, _TablePr, _CellPr = ParaPr, RunPr, TablePr, CellPr
    _ThemeFonts, _ThemeSupplementalFont = ThemeFonts, ThemeSupplementalFont
    _FontInfo, _FontPitch, _hex_to_bytes = FontInfo, FontPitch, hex_to_bytes
    _DocxXmlReader = DocxXmlReader
    return DocxXmlReader


def _on_element(xml_reader):
    """The ``XmlTextReader`` of *xml_reader* when a path of this module may take it, else None."""
    if type(xml_reader) is not _DocxXmlReader:
        if _DocxXmlReader is not None or type(xml_reader) is not _bind():
            return None
    if xml_reader._AnyXmlReader__use_full_element_name is not False:
        return None
    inner = xml_reader._AnyXmlReader__reader
    if type(inner) is not _XmlTextReader or inner._view is not None or inner._at != -1:
        return None
    return inner


def _val(inner):
    """``read_val()`` of the reader on a child element."""
    for a in inner._attrs:
        if a.local == "val":
            return a.value
    return None


def _bool_val(inner, xml_reader):
    """``xml_reader.read_bool_val()`` on a child element."""
    v = _val(inner)
    if not v:
        return True
    b = _ON_OFF.get(v)
    return xml_reader.read_bool_val() if b is None else b


def _int_val(inner, xml_reader):
    """``xml_reader.read_int_val()`` on a child element."""
    v = _val(inner)
    if not v:
        return 0
    n = _xml_int(v)
    return xml_reader.read_int_val() if n is None else n


def _hex_int(v):
    """``nrxxmlutil.try_hex_to_int(v)``."""
    if v is not None and _HEX8(v) is not None:
        n = int(v, 16)
        return n - 0x100000000 if n > 0x7FFFFFFF else n
    return _try_hex_to_int(v)


_LSD_BOOLS = frozenset(("locked", "qFormat", "semiHidden", "unhideWhenUsed"))
_LATENT_INTS = {"count": "known_styles_count", "defUIPriority": "default_ui_priority"}
_LATENT_BOOLS = {"defLockedState": "default_locked_state", "defQFormat": "default_quick_format",
                 "defSemiHidden": "default_semi_hidden", "defUnhideWhenUsed": "default_unhide_when_used"}


def _style_identifier(name: str):
    """``styleconvertutil.xml_to_style_identifier(name)``, remembered for built-in names."""
    sti = _style_identifiers.get(name)
    if sti is None:
        sti = _xml_to_style_identifier(name)
        if sti != _STI_USER:
            _style_identifiers[name] = sti
    return sti


def _lsd(inner, latent_styles, locked, q_format, semi_hidden, ui_priority, unhide_when_used):
    """Fast path of one ``w:lsdException`` (the reader on it), the defaults given."""
    name = ""
    attrs = inner._attrs
    for a in attrs:
        if a.prefix == "xmlns":
            continue
        n = a.local
        if n == "name":
            name = a.value
        elif n == "uiPriority":
            ui_priority = _xml_int(a.value)
            if ui_priority is None:
                return _DECLINED
        elif n in _LSD_BOOLS:
            b = _ON_OFF.get(a.value)
            if b is None:
                return _DECLINED
            if n == "locked":
                locked = b
            elif n == "qFormat":
                q_format = b
            elif n == "semiHidden":
                semi_hidden = b
            else:
                unhide_when_used = b
    if attrs:
        inner._at = len(attrs) - 1
        inner._view = attrs[-1]
    sti = _style_identifier(name)
    if sti != _STI_USER:
        latent_styles.add(_LatentStyle(sti, locked, q_format, semi_hidden, ui_priority, unhide_when_used))
    return None


def read_lsd_exception(reader):
    """Fast path of ``DocxStylesReader.read_lsd_exception``."""
    inner = _on_element(reader.xml_reader)
    if inner is None:
        return _DECLINED
    ls = reader.document.styles.latent_styles
    return _lsd(inner, ls, ls.default_locked_state, ls.default_quick_format, ls.default_semi_hidden,
                ls.default_ui_priority, ls.default_unhide_when_used)


def read_latent_styles(reader):
    """Fast path of ``DocxStylesReader.read_latent_styles``."""
    inner = _on_element(reader.xml_reader)
    if inner is None:
        return _DECLINED
    settings = []
    for a in inner._attrs:
        if a.prefix == "xmlns":
            continue
        n = a.local
        prop = _LATENT_INTS.get(n)
        if prop is not None:
            v = _xml_int(a.value)
        else:
            prop = _LATENT_BOOLS.get(n)
            if prop is None:
                continue
            v = _ON_OFF.get(a.value)
        if v is None:
            return _DECLINED
        settings.append((prop, v))
    ls = reader.document.styles.latent_styles
    for prop, v in settings:
        setattr(ls, prop, v)
    defaults = (ls.default_locked_state, ls.default_quick_format, ls.default_semi_hidden, ls.default_ui_priority,
                ls.default_unhide_when_used)
    while _next_child(inner, "latentStyles"):
        if inner._local == "lsdException" and _lsd(inner, ls, *defaults) is _DECLINED:
            _DocxStylesReader._read_lsd_exception_port(reader)
    return None


_STYLE_BOOLS = {"autoRedefine": "automatically_update", "hidden": "hidden", "unhideWhenUsed": "unhide_when_used",
                "qFormat": "is_quick_style", "semiHidden": "semi_hidden", "locked": "locked", "personal": "personal",
                "personalCompose": "personal_compose", "personalReply": "personal_reply"}


def read_style(styles_reader, reader, unresolved_parts):
    """Fast path of ``DocxStylesReader_partial_part_1.read_style``."""
    if type(styles_reader) is not _DocxStylesReader:
        if _DocxStylesReader is not None:
            return _DECLINED
        _bind()
        if type(styles_reader) is not _DocxStylesReader:
            return _DECLINED
    xml_reader = reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    is_custom_style = False
    style_id = None
    style_type = _PARAGRAPH
    is_default = False
    for a in inner._attrs:
        if a.prefix == "xmlns":
            continue
        n = a.local
        if n == "customStyle" or n == "default":
            b = _ON_OFF.get(a.value)
            if b is None:
                return _DECLINED
            if n == "customStyle":
                is_custom_style = b
            else:
                is_default = b
        elif n == "styleId":
            style_id = a.value
        elif n == "type":
            style_type = _docx_to_style_type(a.value)
        else:
            return _DECLINED

    styles = reader.document.styles
    style = _Style.create(style_type)
    unresolved_style_part = _NrxUnresolvedStylePart(style)
    name = None
    aliases = None
    while _next_child(inner, "style"):
        n = inner._local
        if n == "name":
            name = _val(inner)
        elif n == "aliases":
            aliases = _val(inner)
        elif n == "basedOn":
            unresolved_style_part.BasedOn = _val(inner)
        elif n == "next":
            unresolved_style_part.Next = _val(inner)
        elif n == "link":
            unresolved_style_part.Link = _val(inner)
        elif n in _STYLE_BOOLS:
            setattr(style, _STYLE_BOOLS[n], _bool_val(inner, xml_reader))
        elif n == "uiPriority":
            style.priority = _int_val(inner, xml_reader)
        elif n == "rsid":
            rsid = _hex_int(_val(inner))
            if rsid != _INT_MIN:
                style.rsid = rsid
        elif n == "pPr":
            styles_reader._DocxStylesReader__para_pr_reader.read(reader, style.para_pr, style.run_pr)
        elif n == "rPr":
            styles_reader._DocxStylesReader__run_pr_reader.read(reader, style.run_pr)
        else:
            _table_style_element(styles_reader, reader, xml_reader, inner, style)

    if not (name is not None and len(name) > 0) and (style_id is not None and len(style_id) > 0):
        name = style_id
    if not styles.has_free_istd():
        return None
    if name is not None and len(name) > 0:
        _set_style_name_and_identifiers(name, styles, is_custom_style, not is_custom_style, True, style)
        if not (style_id is not None and len(style_id) > 0):
            style_id = name
        reader.add_style_id_to_istd_mapping(style_id, style.istd)
    aliases_array = None
    if aliases is not None:
        aliases_array = aliases.split(",")
    style_name = style.name
    if style_name is not None and len(style_name) > 0:
        styles.add_for_load(style, aliases_array)
        unresolved_parts.append(unresolved_style_part)
    if is_default:
        reader.default_styles[int(style.type_)] = style
    return None


def _table_style_element(styles_reader, reader, xml_reader, inner, style):
    """The port's ``DocxStylesReader.read_table_style_element(reader, style)``."""
    table_style = style if isinstance(style, _TableStyle) else None
    if table_style is None:
        xml_reader.ignore_element()
        return
    local_name = inner._local
    if local_name == "tblPr":
        _docxtableprreader.read_style_tbl_pr(reader, table_style.table_pr)
    elif local_name == "trPr":
        _docxrowprreader.read(reader, table_style.row_pr)
    elif local_name == "tcPr":
        _docxreaderfactory.cell_pr_reader().read(reader, table_style.cell_pr)
        table_style.cell_pr.remove(_cellattr.Orientation)
    elif local_name == "tblStylePr":
        table_style.add_conditional_style(styles_reader.read_conditional_style(reader))
    else:
        xml_reader.ignore_element()


def read_conditional_style(styles_reader, reader):
    """Fast path of ``DocxStylesReader.read_conditional_style``."""
    inner = _on_element(reader.xml_reader)
    if inner is None:
        return _DECLINED
    override_type = _OVERRIDE_NONE
    for a in inner._attrs:
        if a.prefix != "xmlns" and a.local == "type":
            override_type = _xml_to_table_style_override_type(a.value)
    conditional_style = _ConditionalStyle(override_type)
    while _next_child(inner, "tblStylePr"):
        n = inner._local
        if n == "pPr":
            conditional_style.para_pr = _ParaPr()
            styles_reader._DocxStylesReader__para_pr_reader.read(reader, conditional_style.para_pr,
                                                                 conditional_style.run_pr)
        elif n == "rPr":
            conditional_style.run_pr = _RunPr()
            styles_reader._DocxStylesReader__run_pr_reader.read(reader, conditional_style.run_pr)
        elif n == "tblPr":
            conditional_style.table_pr = _TablePr()
            _docxtableprreader.read_style_tbl_pr(reader, conditional_style.table_pr)
        elif n == "trPr":
            conditional_style.row_pr = _TablePr()
            _docxrowprreader.read(reader, conditional_style.row_pr)
        elif n == "tcPr":
            conditional_style.cell_pr = _CellPr()
            _docxreaderfactory.cell_pr_reader().read(reader, conditional_style.cell_pr)
    return conditional_style


def _supplemental_font(inner, theme_fonts):
    """Fast path of one ``a:font`` of a theme font list (the reader on it)."""
    script = None
    typeface = None
    attrs = inner._attrs
    for a in attrs:
        if a.prefix == "xmlns":
            continue
        n = a.local
        if n == "script":
            script = a.value
        elif n == "typeface":
            typeface = a.value
        else:
            return _DECLINED
    if attrs:
        inner._at = len(attrs) - 1
        inner._view = attrs[-1]
    if script is not None and len(script) > 0:
        font = _ThemeSupplementalFont(script, typeface)
        theme_fonts.supplemental_fonts[font.script] = font
    return None


def read_supplemental_font(theme_reader, theme_fonts):
    """Fast path of ``DocxThemeReader.read_supplemental_font``."""
    inner = _on_element(theme_reader.xml_reader)
    if inner is None:
        return _DECLINED
    return _supplemental_font(inner, theme_fonts)


_FONT_NAMES = frozenset(("charset", "panose", "pitchFamily", "typeface"))


def _font(inner):
    """Fast path of one ``a:latin`` / ``a:ea`` / ``a:cs`` (the reader on it)."""
    attrs = inner._attrs
    for a in attrs:
        if a.prefix == "xmlns":
            continue
        n = a.local
        if n not in _FONT_NAMES or ((n == "charset" or n == "pitchFamily") and _xml_int(a.value) is None):
            return _DECLINED
    font = _FontInfo()
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        inner._at = i
        inner._view = a
        n = a.local
        if n == "charset":
            font.charset = _xml_int(a.value)
        elif n == "panose":
            font.panose = _hex_to_bytes(a.value, _FontInfo.PanoseLength)
        elif n == "pitchFamily":
            font.pitch = _FontPitch(_xml_int(a.value))
        else:
            font.set_name(a.value)
    if attrs:
        inner._at = i
        inner._view = attrs[i]
    return font


def read_font(theme_reader):
    """Fast path of ``DocxThemeReader.read_font``."""
    inner = _on_element(theme_reader.xml_reader)
    if inner is None:
        return _DECLINED
    return _font(inner)


def read_fonts(theme_reader):
    """Fast path of ``DocxThemeReader.read_fonts``."""
    if type(theme_reader) is not _DocxThemeReader:
        if _DocxThemeReader is not None:
            return _DECLINED
        _bind()
        if type(theme_reader) is not _DocxThemeReader:
            return _DECLINED
    xml_reader = theme_reader.xml_reader
    inner = _on_element(xml_reader)
    if inner is None:
        return _DECLINED
    fonts = _ThemeFonts()
    elem_name = inner._local
    while _next_child(inner, elem_name):
        local = inner._local
        if local == "font":
            if _supplemental_font(inner, fonts) is _DECLINED:
                theme_reader._read_supplemental_font_port(fonts)
        elif local == "cs" or local == "ea" or local == "latin":
            font = _font(inner)
            if font is _DECLINED:
                font = theme_reader._read_font_port()
            if local == "cs":
                fonts.ComplexScriptFontInfo = font
            elif local == "ea":
                fonts.EastAsianFontInfo = font
            else:
                fonts.LatinFontInfo = font
        elif local == "extLst":
            if not inner._empty:
                theme_reader.warn_not_supported_and_ignore_element(xml_reader)
        else:
            theme_reader.warn_unexpected_and_ignore_element(xml_reader)
    return fonts

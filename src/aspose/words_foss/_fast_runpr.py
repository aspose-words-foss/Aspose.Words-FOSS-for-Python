"""Fast paths of the port's reader of run properties (``w:rPr``)."""
from __future__ import annotations

from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_attrs, _fast_nodes, _fast_styles

_DECLINED = _fast_paths.DECLINED
_next_child = _fast_paths.next_child
_on_element = _fast_styles._on_element
_ON_OFF = _fast_nodes._ON_OFF
_xml_int = _fast_nodes._xml_int
_MISS = _fast_nodes._MISS
_MEMO_LIMIT = _fast_nodes._MEMO_LIMIT
_remember = _fast_nodes._remember
_new_color = _fast_nodes.new_color
_color_value = _fast_nodes.color_value
_set_attr = _fast_attrs.set_attr
_remove = _fast_attrs.remove
_pr_ok = _fast_attrs.pr_ok

_DocxRunPrReader = None
_DrColor = None
_ComplexFontName = None
_MAX_FONT_NAME = 0
_THEME_NONE = None
_TRUE = None
_FALSE = None
_set_font_name_if_has_chars = None
_xml_to_highlight = None
_docx_tag_to_locale = None
_xml_to_hint = None
_xml_to_underline = None
_xml_to_theme_font = None
_get_namespace = None
_W14_MARKUP = None
_ISO_STRICT = None
_DEFAULT_PARAGRAPH_FONT = 0
_LANGUAGE_NOT_SET = None
_NOT_SET_INT = 0
_cfn_name: dict = {}
_cfn_theme: dict = {}
_K_ISTD = _K_COLOR = _K_THEME_COLOR = _K_THEME_SHADE = _K_THEME_TINT = _K_LOCALE = _K_HINT = 0
_K_UNDERLINE = _K_UNDERLINE_COLOR = _K_HIGHLIGHT = 0
_FONT_ATTRS: dict = {}
_LANG_ATTRS: dict = {}
_COLOR_ATTRS: dict = {}
_U_ATTRS: dict = {}
_CHILDREN: dict = {}

_M_LOCALE: dict = {}
_M_HINT: dict = {}
_M_UNDERLINE: dict = {}
_M_THEME_FONT: dict = {}
_M_VERT_ALIGN: dict = {}
_M_EFFECT: dict = {}
_M_EM: dict = {}
_M_HIGHLIGHT: dict = {}

_TOGGLE, _SHADOW, _UNITS, _STYLE, _SCALE, _HIGHLIGHT, _ENUM, _FONTS, _COLOR, _LANG, _UNDERLINE, _BORDER, \
    _SHADING = range(13)
_READS_VAL = _HIGHLIGHT

_TOGGLES = {"b": "Bold", "bCs": "BoldBi", "i": "Italic", "iCs": "ItalicBi", "caps": "AllCaps",
            "smallCaps": "SmallCaps", "strike": "StrikeThrough", "dstrike": "DoubleStrikeThrough",
            "outline": "Outline", "emboss": "Emboss", "imprint": "Engrave", "noProof": "NoProofing",
            "vanish": "Hidden", "snapToGrid": "SnapToGrid", "webHidden": "WebHidden", "rtl": "Bidi",
            "cs": "ComplexScript", "specVanish": "SpecialHidden"}
_UNIT_CHILDREN = {"sz": "Size", "szCs": "SizeBi", "kern": "Kerning", "position": "Position", "spacing": "Spacing"}


def _bind():
    """Take the port's classes, functions and keys (first call)."""
    global _DocxRunPrReader, _DrColor, _ComplexFontName, _MAX_FONT_NAME, _THEME_NONE
    global _TRUE, _FALSE, _set_font_name_if_has_chars, _xml_to_highlight, _docx_tag_to_locale
    global _xml_to_hint, _xml_to_underline, _xml_to_theme_font, _get_namespace, _W14_MARKUP, _ISO_STRICT
    global _DEFAULT_PARAGRAPH_FONT, _LANGUAGE_NOT_SET, _NOT_SET_INT, _cfn_name, _cfn_theme
    global _K_ISTD, _K_COLOR, _K_THEME_COLOR, _K_THEME_SHADE, _K_THEME_TINT, _K_LOCALE, _K_HINT
    global _K_UNDERLINE, _K_UNDERLINE_COLOR, _K_HIGHLIGHT
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base.language import Language
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
    from aspose.words_foss.model.fonts.fontinfo import FontInfo
    from aspose.words_foss.model.formatting import fontattr as fa
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.nrx import nrxrunenum, nrxxmlutil
    from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
    from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
    from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.rw.docx.reader.docxrunprreader import DocxRunPrReader
    if _fast_nodes._DocxXmlReader is None:
        _fast_nodes._bind()
    _DrColor, _ComplexFontName = DrColor, ComplexFontName
    _MAX_FONT_NAME, _THEME_NONE = FontInfo.MaxFontNameLength, ThemeFontCore.None_
    _TRUE, _FALSE = AttrBoolEx.True_, AttrBoolEx.False_
    _set_font_name_if_has_chars = nrxxmlutil.set_font_name_if_has_chars
    _xml_to_highlight, _docx_tag_to_locale = nrxrunenum.xml_to_highlight, localeconverter.docx_tag_to_locale
    _xml_to_hint, _xml_to_underline = nrxrunenum.xml_to_hint, nrxrunenum.xml_to_underline
    _xml_to_theme_font = nrxrunenum.xml_to_theme_font
    _get_namespace, _W14_MARKUP = DocxNamespaces.get_namespace, DocxNamespace.W14Markup
    _ISO_STRICT, _DEFAULT_PARAGRAPH_FONT = OoxmlComplianceCore.IsoStrict, styleindex.DefaultParagraphFont
    _LANGUAGE_NOT_SET, _NOT_SET_INT = Language.LanguageNotSet, int(Language.LanguageNotSet)
    _cfn_name = dict(ComplexFontName("x").__dict__)
    _cfn_theme = dict(ComplexFontName(ThemeFontCore.MinorAscii).__dict__)
    _K_ISTD, _K_COLOR, _K_THEME_COLOR, _K_THEME_SHADE, _K_THEME_TINT = fa.Istd, fa.Color, fa.ThemeColor, \
        fa.ThemeShade, fa.ThemeTint
    _K_LOCALE, _K_HINT, _K_UNDERLINE, _K_UNDERLINE_COLOR = fa.LocaleId, fa.CharacterCategoryHint, fa.Underline, \
        fa.UnderlineColor
    _K_HIGHLIGHT = fa.HighlightColor
    _FONT_ATTRS.update({"ascii": (fa.NameAscii, False), "hAnsi": (fa.NameOther, False),
                        "eastAsia": (fa.NameFarEast, False), "cs": (fa.NameBi, False),
                        "asciiTheme": (fa.NameAscii, True), "hAnsiTheme": (fa.NameOther, True),
                        "eastAsiaTheme": (fa.NameFarEast, True), "cstheme": (fa.NameBi, True),
                        "csTheme": (fa.NameBi, True)})
    _LANG_ATTRS.update({"val": fa.LocaleId, "eastAsia": fa.LocaleIdFarEast, "bidi": fa.LocaleIdBi})
    _COLOR_ATTRS.update({"themeColor": fa.ThemeColor, "themeShade": fa.ThemeShade, "themeTint": fa.ThemeTint})
    _U_ATTRS.update({"themeColor": fa.UnderlineThemeColor, "themeShade": fa.UnderlineThemeShade,
                     "themeTint": fa.UnderlineThemeTint})
    children = {n: (_TOGGLE, getattr(fa, k), None, None) for n, k in _TOGGLES.items()}
    children.update({n: (_UNITS, getattr(fa, k), None, None) for n, k in _UNIT_CHILDREN.items()})
    children.update({
        "shadow": (_SHADOW, fa.Shadow, None, None), "rStyle": (_STYLE, fa.Istd, None, None),
        "w": (_SCALE, fa.Scaling, None, None), "highlight": (_HIGHLIGHT, fa.HighlightColor, None, None),
        "vertAlign": (_ENUM, fa.VerticalAlignment, _M_VERT_ALIGN, nrxrunenum.xml_to_run_vertical_alignment),
        "effect": (_ENUM, fa.TextEffect, _M_EFFECT, nrxrunenum.xml_to_text_effect),
        "em": (_ENUM, fa.EmphasisMark, _M_EM, nrxrunenum.xml_to_emphasis_mark),
        "rFonts": (_FONTS, 0, None, None), "color": (_COLOR, 0, None, None), "lang": (_LANG, 0, None, None),
        "u": (_UNDERLINE, 0, None, None), "bdr": (_BORDER, fa.Border, None, None),
        "shd": (_SHADING, fa.Shading, None, None)})
    _CHILDREN.update(children)
    _DocxRunPrReader = DocxRunPrReader
    return DocxRunPrReader


def _locale_value(tag):
    """What ``DocxRunPrReader.set_locale`` stores for *tag*."""
    if tag == "x-none":
        return _LANGUAGE_NOT_SET
    return _docx_tag_to_locale(tag)


def _highlight(v):
    """``nrxrunenum.xml_to_highlight(v)``."""
    argb = _M_HIGHLIGHT.get(v)
    if argb is not None:
        return _new_color(argb)
    color = _xml_to_highlight(v)
    if type(color) is _DrColor and len(color.__dict__) == 1 and len(_M_HIGHLIGHT) < _MEMO_LIMIT:
        _M_HIGHLIGHT[v] = color._DrColor__argb
    return color


def _fonts(inner, pr) -> None:
    """Fast path of ``DocxRunPrReader.read_fonts`` (the reader on ``w:rFonts``)."""
    attrs = inner._attrs
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        n = a.local
        spec = _FONT_ATTRS.get(n)
        if spec is not None:
            v = a.value
            if not v:
                continue
            inner._at = i
            inner._view = a
            key, theme = spec
            if theme:
                core = _M_THEME_FONT.get(v, _MISS)
                if core is _MISS:
                    core = _remember(_M_THEME_FONT, _xml_to_theme_font, v)
                if core == _THEME_NONE:
                    _set_font_name_if_has_chars(pr, key, v, True)
                    continue
                name = _ComplexFontName.__new__(_ComplexFontName)
                d = name.__dict__
                d.update(_cfn_theme)
                d["_ComplexFontName__theme_font_core"] = core
            else:
                if 2 * len(v) > _MAX_FONT_NAME and \
                        len(v.encode("utf-16-le", "surrogatepass")) // 2 > _MAX_FONT_NAME:
                    _set_font_name_if_has_chars(pr, key, v, False)
                    continue
                name = _ComplexFontName.__new__(_ComplexFontName)
                d = name.__dict__
                d.update(_cfn_name)
                d["_ComplexFontName__name"] = v
            _set_attr(pr, key, name)
        elif n == "hint":
            inner._at = i
            inner._view = a
            v = a.value
            hint = _M_HINT.get(v, _MISS)
            if hint is _MISS:
                hint = _remember(_M_HINT, _xml_to_hint, v)
            _set_attr(pr, _K_HINT, hint)
    if attrs:
        inner._at = i
        inner._view = attrs[i]


def _color(inner, pr) -> None:
    """Fast path of ``DocxRunPrReader.read_run_pr_color`` (the reader on ``w:color``)."""
    _remove(pr, _K_COLOR)
    _remove(pr, _K_THEME_COLOR)
    _remove(pr, _K_THEME_SHADE)
    _remove(pr, _K_THEME_TINT)
    attrs = inner._attrs
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        n = a.local
        if n == "val":
            inner._at = i
            inner._view = a
            _set_attr(pr, _K_COLOR, _color_value(a.value))
        else:
            key = _COLOR_ATTRS.get(n)
            if key is not None:
                _set_attr(pr, key, a.value)
    if attrs:
        inner._at = i
        inner._view = attrs[i]


def _lang(inner, pr) -> None:
    """Fast path of ``DocxRunPrReader.read_lang`` (the reader on ``w:lang``)."""
    specified = False
    attrs = inner._attrs
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        key = _LANG_ATTRS.get(a.local)
        if key is not None:
            inner._at = i
            inner._view = a
            v = a.value
            locale = _M_LOCALE.get(v, _MISS)
            if locale is _MISS:
                locale = _remember(_M_LOCALE, _locale_value, v)
            _set_attr(pr, key, locale)
            specified = True
    if attrs:
        inner._at = i
        inner._view = attrs[i]
    if not specified:
        _set_attr(pr, _K_LOCALE, _NOT_SET_INT)


def _underline(inner, pr) -> None:
    """Fast path of ``DocxRunPrReader.read_underline`` (the reader on ``w:u``)."""
    attrs = inner._attrs
    i = -1
    for a in attrs:
        i += 1
        if a.prefix == "xmlns":
            continue
        n = a.local
        if n == "val":
            inner._at = i
            inner._view = a
            v = a.value
            u = _M_UNDERLINE.get(v, _MISS)
            if u is _MISS:
                u = _remember(_M_UNDERLINE, _xml_to_underline, v)
            _set_attr(pr, _K_UNDERLINE, u)
        elif n == "color":
            inner._at = i
            inner._view = a
            _set_attr(pr, _K_UNDERLINE_COLOR, _color_value(a.value))
        else:
            key = _U_ATTRS.get(n)
            if key is not None:
                _set_attr(pr, key, a.value)
    if attrs:
        inner._at = i
        inner._view = attrs[i]


def _leaf(xml_reader, run_pr):
    """The ``XmlTextReader`` for a leaf path, or None (declined)."""
    if _DocxRunPrReader is None:
        _bind()
    inner = _on_element(xml_reader)
    if inner is None or not _pr_ok(run_pr):
        return None
    return inner


def read_fonts(run_pr_reader, xml_reader, run_pr):
    """Fast path of ``DocxRunPrReader_partial_part_1.read_fonts``."""
    inner = _leaf(xml_reader, run_pr)
    if inner is None:
        return _DECLINED
    _fonts(inner, run_pr)
    return None


def read_run_pr_color(xml_reader, run_pr):
    """Fast path of ``DocxRunPrReader.read_run_pr_color``."""
    inner = _leaf(xml_reader, run_pr)
    if inner is None:
        return _DECLINED
    _color(inner, run_pr)
    return None


def read_lang(xml_reader, run_pr):
    """Fast path of ``DocxRunPrReader.read_lang``."""
    inner = _leaf(xml_reader, run_pr)
    if inner is None:
        return _DECLINED
    _lang(inner, run_pr)
    return None


def read_underline(xml_reader, run_pr):
    """Fast path of ``DocxRunPrReader.read_underline``."""
    inner = _leaf(xml_reader, run_pr)
    if inner is None:
        return _DECLINED
    _underline(inner, run_pr)
    return None


def read(run_pr_reader, reader, run_pr):
    """Fast path of ``DocxRunPrReader_partial_part_1.read``."""
    if type(run_pr_reader) is not _DocxRunPrReader:
        if _DocxRunPrReader is not None or type(run_pr_reader) is not _bind():
            return _DECLINED
    xml_reader = reader.xml_reader
    if reader.load_options.skip_formatting:
        return _DECLINED
    inner = _on_element(xml_reader)
    if inner is None or not _pr_ok(run_pr):
        return _DECLINED
    children = _CHILDREN
    while _next_child(inner, "rPr"):
        if inner._prefix == "w14":
            reader.compliance_info.is_docx_extensions = True
            _DocxRunPrReader.read_w_14_child(reader, run_pr)
            if xml_reader.is_end_element("rPr"):
                break
            run_pr_reader.read_child(reader, run_pr, False)
            continue
        spec = children.get(inner._local)
        if spec is None:
            run_pr_reader.read_child(reader, run_pr, False)
            continue
        kind, key, memory, conversion = spec
        if kind <= _READS_VAL:
            v = None
            for a in inner._attrs:
                if a.local == "val":
                    v = a.value
                    break
            if kind == _TOGGLE:
                if v:
                    b = _ON_OFF.get(v)
                    if b is None:
                        run_pr_reader.read_child(reader, run_pr, False)
                        continue
                    _set_attr(run_pr, key, _TRUE if b else _FALSE)
                else:
                    _set_attr(run_pr, key, _TRUE)
            elif kind == _UNITS:
                if v:
                    n = _xml_int(v)
                    if n is None:
                        run_pr_reader.read_child(reader, run_pr, False)
                        continue
                    _set_attr(run_pr, key, n)
                else:
                    _set_attr(run_pr, key, 0)
            elif kind == _STYLE:
                _set_attr(run_pr, key, reader.resolve_style_id_to_istd(v, _DEFAULT_PARAGRAPH_FONT))
            elif kind == _SHADOW:
                if inner._ns != _get_namespace(_W14_MARKUP, reader.compliance_info.compliance == _ISO_STRICT):
                    if v:
                        b = _ON_OFF.get(v)
                        if b is None:
                            run_pr_reader.read_child(reader, run_pr, False)
                            continue
                        _set_attr(run_pr, key, _TRUE if b else _FALSE)
                    else:
                        _set_attr(run_pr, key, _TRUE)
            elif kind == _SCALE:
                if v:
                    n = _xml_int(v)
                    if n is None:
                        run_pr_reader.read_child(reader, run_pr, False)
                        continue
                    _set_attr(run_pr, key, n)
            else:
                _set_attr(run_pr, key, _highlight(v))
        elif kind == _ENUM:
            v = None
            for a in inner._attrs:
                if a.local == "val":
                    v = a.value
                    break
            r = memory.get(v, _MISS)
            if r is _MISS:
                r = _remember(memory, conversion, v)
            _set_attr(run_pr, key, r)
        elif kind == _FONTS:
            _fonts(inner, run_pr)
        elif kind == _COLOR:
            _color(inner, run_pr)
        elif kind == _LANG:
            _lang(inner, run_pr)
        elif kind == _UNDERLINE:
            _underline(inner, run_pr)
        elif kind == _BORDER:
            border = _fast_nodes.read_border(xml_reader)
            if border is None:
                run_pr_reader.read_child(reader, run_pr, False)
                continue
            _set_attr(run_pr, key, border)
        else:
            shading = _fast_nodes.read_shading(xml_reader)
            if shading is None:
                run_pr_reader.read_child(reader, run_pr, False)
                continue
            _set_attr(run_pr, key, shading)
    return None

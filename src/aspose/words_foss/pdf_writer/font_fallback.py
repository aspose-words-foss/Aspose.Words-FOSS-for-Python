"""Per-character font fallback for the PDF writer (EMBED_NONE mode).

A run is drawn with the face :func:`font_sources.select_font` chose for its
font; a character that face has no glyph for is taken from the first face of
a chain that has it (as Word's font slots plus Aspose's
``FontFallbackSettings``):

1. the run's *slot* font for the character's script (:func:`slot_font`) -
   East Asian characters use ``w:rFonts/@w:eastAsia``, complex scripts
   (Arabic, Hebrew, Thai, Indic ...) ``w:rFonts/@w:cs``;
2. the run's own face (for East Asian characters only when it is a CJK
   font itself; the other faces of its family for the rest);
3. fallback families by Unicode block / script (:data:`SCRIPT_FAMILIES`,
   :data:`CJK_FAMILIES`): Cyrillic / Greek / Latin -> DejaVu / Noto / Liberation,
   CJK -> SimSun / Microsoft YaHei / MS Mincho / Malgun Gothic / Noto Sans CJK
   / Source Han ..., Arabic / Hebrew -> Arial / Times New Roman / Noto ...;
4. any installed face that has the glyph (:meth:`FontIndex.face_with_char`).

Nothing found: East Asian characters are still written in a CID font with a
predefined Adobe CMap that only names a font (the viewer supplies it);
other characters stay in the run's font by glyph name (``pdf_fonts``).

CJK text is written as ``/Type0`` fonts with a predefined UCS-2 CMap; the
character collection (Adobe-GB1 / Japan1 / Korea1 / CNS1) is chosen per
character: Hangul -> Korea1, kana -> Japan1, other CJK characters by the
run's East Asian language, then by the text around them, then by the run's
font (name, OS/2 code pages), Simplified Chinese last.

The face found only gives the layout: the PDF names the font the document
requests for the character's slot (:attr:`Fallback.pdf_name`), and names the
face itself only when the run has no font for that slot.  East Asian
characters are named after the slot font only when it can have them, else
after a usual font of their collection (:func:`cjk_pdf_name`, as Word's font
linking).

This module only decides; ``pdf_fonts`` writes the fonts.
"""

from __future__ import annotations

import bisect
from dataclasses import dataclass
from typing import Callable, Optional

from aspose.words_foss.pdf_writer.font_sources import (
    WEIGHT_BOLD,
    WEIGHT_REGULAR,
    FaceInfo,
    FontChoice,
    FontIndex,
    generic_class_of_name,
    is_symbol_font,
    normalized_font_name,
)

# ---------------------------------------------------------------------------
# Scripts (by Unicode block)
# ---------------------------------------------------------------------------

_SCRIPT_RANGES: tuple[tuple[int, int, str], ...] = (
    (0x0000, 0x02FF, "latin"), (0x0300, 0x036F, "latin"),
    (0x0370, 0x03FF, "greek"), (0x0400, 0x052F, "cyrillic"), (0x0530, 0x058F, "armenian"),
    (0x0590, 0x05FF, "hebrew"), (0x0600, 0x06FF, "arabic"), (0x0700, 0x074F, "syriac"),
    (0x0750, 0x077F, "arabic"), (0x0780, 0x07BF, "thaana"), (0x07C0, 0x07FF, "nko"),
    (0x08A0, 0x08FF, "arabic"),
    (0x0900, 0x097F, "devanagari"), (0x0980, 0x09FF, "bengali"), (0x0A00, 0x0A7F, "gurmukhi"),
    (0x0A80, 0x0AFF, "gujarati"), (0x0B00, 0x0B7F, "oriya"), (0x0B80, 0x0BFF, "tamil"),
    (0x0C00, 0x0C7F, "telugu"), (0x0C80, 0x0CFF, "kannada"), (0x0D00, 0x0D7F, "malayalam"),
    (0x0D80, 0x0DFF, "sinhala"), (0x0E00, 0x0E7F, "thai"), (0x0E80, 0x0EFF, "lao"),
    (0x0F00, 0x0FFF, "tibetan"), (0x1000, 0x109F, "myanmar"), (0x10A0, 0x10FF, "georgian"),
    (0x1100, 0x11FF, "hangul"), (0x1200, 0x139F, "ethiopic"), (0x13A0, 0x13FF, "cherokee"),
    (0x1780, 0x17FF, "khmer"), (0x1800, 0x18AF, "mongolian"),
    (0x1C80, 0x1C8F, "cyrillic"), (0x1D00, 0x1DBF, "latin"), (0x1DC0, 0x1DFF, "latin"),
    (0x1E00, 0x1EFF, "latin"), (0x1F00, 0x1FFF, "greek"),
    (0x2000, 0x2BFF, "symbols"), (0x2C60, 0x2C7F, "latin"), (0x2D00, 0x2D2F, "georgian"),
    (0x2D80, 0x2DDF, "ethiopic"), (0x2DE0, 0x2DFF, "cyrillic"), (0x2E00, 0x2E7F, "symbols"),
    (0x2E80, 0x2FFF, "han"), (0x3000, 0x303F, "cjk"), (0x3040, 0x30FF, "kana"),
    (0x3100, 0x312F, "bopomofo"), (0x3130, 0x318F, "hangul"), (0x3190, 0x319F, "han"),
    (0x31A0, 0x31BF, "bopomofo"), (0x31C0, 0x31EF, "han"), (0x31F0, 0x31FF, "kana"),
    (0x3200, 0x33FF, "cjk"), (0x3400, 0x4DBF, "han"), (0x4DC0, 0x4DFF, "symbols"),
    (0x4E00, 0x9FFF, "han"), (0xA000, 0xA4CF, "yi"), (0xA640, 0xA69F, "cyrillic"),
    (0xA720, 0xA7FF, "latin"), (0xA8E0, 0xA8FF, "devanagari"), (0xA960, 0xA97F, "hangul"),
    (0xAB30, 0xAB6F, "latin"), (0xAC00, 0xD7FF, "hangul"), (0xE000, 0xF8FF, "private"),
    (0xF900, 0xFAFF, "han"), (0xFB00, 0xFB06, "latin"), (0xFB1D, 0xFB4F, "hebrew"),
    (0xFB50, 0xFDFF, "arabic"), (0xFE30, 0xFE4F, "cjk"), (0xFE70, 0xFEFF, "arabic"),
    (0xFF00, 0xFF60, "cjk"), (0xFF61, 0xFF9F, "kana"), (0xFFA0, 0xFFDC, "hangul"),
    (0xFFE0, 0xFFEF, "cjk"),
    (0x1F000, 0x1FAFF, "emoji"), (0x20000, 0x3FFFF, "han"),
)
_SCRIPT_STARTS = [r[0] for r in _SCRIPT_RANGES]

#: Scripts written with a CJK font (and, in the BMP, as a CID font).
CJK_SCRIPTS = frozenset({"han", "kana", "hangul", "bopomofo", "cjk"})
#: Right-to-left scripts (put in visual order by ``complex_text``; Arabic shaped with presentation forms).
RTL_SCRIPTS = frozenset({"hebrew", "arabic", "syriac", "thaana", "nko"})
#: Scripts that need shaping (joining, reordering, mark positioning): Word's complex scripts, whose
#: characters take the ``w:cs`` slot font (:func:`slot_font`).
COMPLEX_SCRIPTS = RTL_SCRIPTS | frozenset({
    "devanagari", "bengali", "gurmukhi", "gujarati", "oriya", "tamil", "telugu", "kannada",
    "malayalam", "sinhala", "thai", "lao", "tibetan", "myanmar", "khmer", "mongolian",
})

SCRIPT_TITLES = {"han": "Han (CJK ideographs)", "kana": "Japanese kana", "cjk": "CJK punctuation / fullwidth",
                 "nko": "N'Ko", "private": "private-use", "symbols": "symbol"}


def script_of(cp: int) -> str:
    i = bisect.bisect_right(_SCRIPT_STARTS, cp) - 1
    if i >= 0:
        start, end, script = _SCRIPT_RANGES[i]
        if start <= cp <= end:
            return script
    return "other"


def script_title(script: str) -> str:
    return SCRIPT_TITLES.get(script, script.capitalize())


def is_cid_char(cp: int) -> bool:
    """Written with a CJK CID font (UCS-2 CMaps: the BMP only)."""
    return cp <= 0xFFFF and script_of(cp) in CJK_SCRIPTS


# ---------------------------------------------------------------------------
# CJK character collections
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CidCollection:
    ordering: str  # Adobe-<ordering>
    cmap: str  # predefined Unicode (UCS-2) CMap
    supplement: int
    default_serif: str  # font named when the document names none that can have the characters
    default_sans: str


# why: the defaults are fonts of a plain Windows 11; MS Mincho, Batang, MingLiU are optional features there.
COLLECTIONS: dict[str, CidCollection] = {
    "GB1": CidCollection("GB1", "UniGB-UCS2-H", 4, "SimSun", "Microsoft YaHei"),
    "Japan1": CidCollection("Japan1", "UniJIS-UCS2-H", 4, "MS Gothic", "MS Gothic"),
    "Korea1": CidCollection("Korea1", "UniKS-UCS2-H", 1, "Malgun Gothic", "Malgun Gothic"),
    "CNS1": CidCollection("CNS1", "UniCNS-UCS2-H", 3, "Microsoft JhengHei", "Microsoft JhengHei"),
}

# East Asian language (LCID) -> collection.
_LANG_ORDERING = {
    2052: "GB1", 4100: "GB1", 1028: "CNS1", 3076: "CNS1", 5124: "CNS1", 1041: "Japan1", 1042: "Korea1",
}

#: Installed CJK fonts tried, by collection (Windows, macOS, Linux names).
CJK_FAMILIES: dict[str, tuple[str, ...]] = {
    "GB1": ("simsun", "nsimsun", "microsoft yahei", "dengxian", "simhei", "kaiti", "fangsong",
            "noto sans cjk sc", "noto serif cjk sc", "noto sans sc", "noto serif sc",
            "source han sans sc", "source han sans cn", "source han serif sc", "source han serif cn",
            "pingfang sc", "heiti sc", "songti sc", "stsong", "stheiti",
            "wenquanyi zen hei", "wenquanyi micro hei", "ar pl uming cn", "ar pl ukai cn",
            "droid sans fallback"),
    "CNS1": ("pmingliu", "mingliu", "microsoft jhenghei", "dfkai-sb",
             "noto sans cjk tc", "noto serif cjk tc", "noto sans tc", "noto serif tc",
             "noto sans cjk hk", "noto sans hk", "source han sans tc", "source han sans tw",
             "source han serif tc", "pingfang tc", "heiti tc", "ar pl uming tw", "ar pl uming hk"),
    "Japan1": ("ms mincho", "ms pmincho", "ms gothic", "ms pgothic", "yu mincho", "yu gothic",
               "meiryo", "noto sans cjk jp", "noto serif cjk jp", "noto sans jp", "noto serif jp",
               "source han sans jp", "source han sans", "source han serif jp", "source han serif",
               "hiragino mincho pron", "hiragino kaku gothic pron", "hiragino sans",
               "ipamincho", "ipagothic", "ipaexmincho", "ipaexgothic", "takaomincho", "takaogothic"),
    "Korea1": ("batang", "malgun gothic", "gulim", "dotum", "gungsuh",
               "noto sans cjk kr", "noto serif cjk kr", "noto sans kr", "noto serif kr",
               "source han sans kr", "source han sans k", "source han serif kr",
               "apple sd gothic neo", "applegothic", "nanumgothic", "nanummyeongjo",
               "un dotum", "un batang"),
}
_CJK_NAMES = frozenset(n for names in CJK_FAMILIES.values() for n in names) | {"arial unicode ms"}
_SERIF_CJK = ("song", "mincho", "ming", "batang", "myeongjo", "serif", "kai", "fangsong", "gungsuh")

# Latin fonts whose names have a fragment of the table below.
_LATIN_GOTHIC = ("century gothic", "franklin gothic", "copperplate gothic", "letter gothic", "showcard gothic",
                 "news gothic", "trade gothic")

# Name fragments that tell a font's collection.
_NAME_ORDERING: tuple[tuple[tuple[str, ...], str], ...] = (
    (("malgun", "batang", "gulim", "dotum", "gungsuh", "nanum", " kr ", "-kr", " k ", "korea",
      "apple sd gothic", "applegothic", "un dotum", "un batang"), "Korea1"),
    (("mingliu", "jhenghei", " tc ", "-tc", " hk ", "-hk", " tw ", "-tw", "dfkai", "heiti tc",
      "pingfang tc", "pingfang hk"), "CNS1"),
    (("mincho", "gothic", "meiryo", " jp ", "-jp", "hiragino", "ipa", "takao", "osaka", "yu ",
      "ms ui"), "Japan1"),
    (("simsun", "simhei", "yahei", "dengxian", "kaiti", "fangsong", " sc ", "-sc", " cn ", "-cn",
      "song", "hei", "wenquanyi", "droid sans fallback", "pingfang sc", "lisu", "youyuan", "fzshuti", "fzyaoti",
      "stxingkai", "stxinwei", "stliti", "stcaiyun", "sthupo"), "GB1"),
)


def ordering_of_lang(lcid: int) -> Optional[str]:
    return _LANG_ORDERING.get(int(lcid or 0))


def ordering_of_name(name: str) -> Optional[str]:
    n = " ".join((name or "").lower().split()) + " "
    if any(t in n for t in _LATIN_GOTHIC):
        return None
    for triggers, ordering in _NAME_ORDERING:
        if any(t in n for t in triggers):
            return ordering
    return None


def is_cjk_name(name: str) -> bool:
    """The name alone tells an East Asian font: a known one, or a name in an East Asian script."""
    return (normalized_font_name(name) in _CJK_NAMES or ordering_of_name(name) is not None
            or any(script_of(ord(ch)) in CJK_SCRIPTS for ch in name))


def ordering_of_face(face: Optional[FaceInfo]) -> Optional[str]:
    if face is None:
        return None
    for name in (face.typo_family, face.family, face.ps_name):
        found = ordering_of_name(name)
        if found:
            return found
    cp = face.code_pages
    # ulCodePageRange1: 17 = 932 JIS, 18 = 936 GBK, 19 = 949 Wansung, 20 = 950 Big5, 21 = Johab.
    bits = [o for bit, o in ((18, "GB1"), (17, "Japan1"), (19, "Korea1"), (21, "Korea1"), (20, "CNS1"))
            if cp & (1 << bit)]
    return bits[0] if len(set(bits)) == 1 else None


def is_cjk_face(face: FaceInfo) -> bool:
    return face.has_char(0x4E00) or face.has_char(0x3042) or face.has_char(0xAC00)


@dataclass(frozen=True)
class ScriptHints:
    """Per-run inputs of the chain (from the LDM font)."""

    far_east: str = ""  # w:rFonts/@w:eastAsia
    far_east_lang: int = 0  # w:lang/@w:eastAsia (LCID)
    bidi: str = ""  # w:rFonts/@w:cs
    name: str = ""  # w:rFonts/@w:ascii / @w:hAnsi (the run's font)


NO_HINTS = ScriptHints()


def slot_font(script: str, hints: ScriptHints) -> str:
    """The font the document requests for characters of *script*: the run's
    font slot (ECMA-376 17.3.2.26 ``w:rFonts``) - ``w:eastAsia`` for East
    Asian scripts, ``w:cs`` for complex scripts, ``w:ascii`` / ``w:hAnsi``
    for the rest; ``""`` when the run names none, or names a symbol font
    (its codes are not Unicode text of that script)."""
    if script in CJK_SCRIPTS:
        name = hints.far_east
    elif script in COMPLEX_SCRIPTS:
        name = hints.bidi
    else:
        name = hints.name
    name = " ".join((name or "").split())
    return "" if is_symbol_font(name) else name


def text_ordering(text: str) -> Optional[str]:
    """Collection suggested by the text around a Han character: kana means
    Japanese, Hangul Korean (``None``: no hint)."""
    for ch in text:
        cp = ord(ch)
        if 0x3040 <= cp <= 0x30FF or 0xFF66 <= cp <= 0xFF9F:
            return "Japan1"
        if 0xAC00 <= cp <= 0xD7A3:
            return "Korea1"
    return None


def cid_ordering(cp: int, hints: ScriptHints, face: Optional[FaceInfo], context: Optional[str]) -> str:
    script = script_of(cp)
    if script == "hangul":
        return "Korea1"
    if script == "kana":
        return "Japan1"
    found = ordering_of_lang(hints.far_east_lang) or context
    if found:
        return found
    if script == "bopomofo":
        return "CNS1"
    name = slot_font(script, hints) or hints.name
    # why: a face found by fallback tells about this machine, not about the text.
    own = face is not None and normalized_font_name(name) in face.aliases
    return ordering_of_name(name) or (ordering_of_face(face) if own else None) or "GB1"


def cjk_pdf_name(index: FontIndex, cp: int, hints: ScriptHints, face: Optional[FaceInfo], ordering: str) -> str:
    """Font the PDF names for an East Asian character: the run's font when it can have the character (installed
    and has it, or not installed and has an East Asian name), else a usual font of the collection - *face*, the one
    found here, when it is such a font."""
    name = slot_font(script_of(cp), hints) or hints.name
    installed = index.family_faces(name)
    if any(f.has_char(cp) for f in installed) if installed else is_cjk_name(name):
        return name
    # why: an unknown font without the glyph shows nothing, while a usual CJK font is there or is substituted.
    coll = COLLECTIONS[ordering]
    for usual in (coll.default_serif, coll.default_sans):
        if face is not None and normalized_font_name(usual) in face.aliases:
            return usual
    return coll.default_serif if generic_class_of_name(name) == "serif" else coll.default_sans


# ---------------------------------------------------------------------------
# Fallback families for the other scripts
# ---------------------------------------------------------------------------

_SANS = ("dejavu sans", "noto sans", "liberation sans", "arial", "arimo", "segoe ui", "freesans",
         "verdana", "tahoma")
_SERIF = ("dejavu serif", "noto serif", "liberation serif", "times new roman", "tinos", "freeserif")
_MONO = ("dejavu sans mono", "noto sans mono", "liberation mono", "courier new", "cousine", "freemono")

SCRIPT_FAMILIES: dict[str, tuple[str, ...]] = {
    "hebrew": ("arial", "times new roman", "david", "segoe ui", "noto sans hebrew", "noto serif hebrew",
               "liberation sans", "dejavu sans", "freesans"),
    "arabic": ("arial", "times new roman", "tahoma", "segoe ui", "noto naskh arabic", "noto sans arabic",
               "dejavu sans", "freeserif"),
    "syriac": ("estrangelo edessa", "noto sans syriac"),
    "thaana": ("mv boli", "noto sans thaana"),
    "devanagari": ("mangal", "nirmala ui", "noto sans devanagari", "noto serif devanagari", "lohit devanagari"),
    "bengali": ("vrinda", "nirmala ui", "noto sans bengali", "lohit bengali"),
    "tamil": ("latha", "nirmala ui", "noto sans tamil", "lohit tamil"),
    "thai": ("tahoma", "leelawadee ui", "leelawadee", "cordia new", "noto sans thai", "garuda", "loma"),
    "lao": ("lao ui", "leelawadee ui", "noto sans lao"),
    "georgian": ("sylfaen", "noto sans georgian", "dejavu sans"),
    "armenian": ("sylfaen", "noto sans armenian", "dejavu sans"),
    "ethiopic": ("nyala", "ebrima", "noto sans ethiopic", "abyssinica sil"),
    "tibetan": ("microsoft himalaya", "noto serif tibetan"),
    "khmer": ("khmer ui", "daunpenh", "noto sans khmer"),
    "myanmar": ("myanmar text", "noto sans myanmar", "padauk"),
    "mongolian": ("mongolian baiti", "noto sans mongolian"),
    "symbols": ("segoe ui symbol", "dejavu sans", "symbola", "noto sans symbols", "noto sans symbols2",
                "noto sans math", "cambria math", "arial unicode ms"),
    "emoji": ("segoe ui emoji", "noto color emoji", "apple color emoji", "segoe ui symbol", "symbola"),
}
_GENERIC_LISTS = {"sans": _SANS, "serif": _SERIF + _SANS, "mono": _MONO + _SANS}


def _families_for(script: str, generic: str, ordering: Optional[str]) -> tuple[str, ...]:
    if script in CJK_SCRIPTS:
        first = ordering or "GB1"
        order = [first] + [o for o in ("GB1", "Japan1", "CNS1", "Korea1") if o != first]
        fams: list[str] = []
        for o in order:
            names = CJK_FAMILIES[o]
            if generic == "serif":
                names = tuple(sorted(names, key=lambda n: not any(t in n for t in _SERIF_CJK)))
            fams.extend(names)
        return tuple(fams)
    base = _GENERIC_LISTS.get(generic, _SANS)
    extra = SCRIPT_FAMILIES.get(script, ())
    if not extra and script not in ("latin", "greek", "cyrillic", "other", "private"):
        extra = (f"noto sans {script}", f"noto serif {script}")
    if script in ("latin", "greek", "cyrillic"):
        return base
    return extra + base + ("arial unicode ms",)


def _style_sorted(faces: list[FaceInfo], bold: bool, italic: bool) -> list[FaceInfo]:
    target = WEIGHT_BOLD if bold else WEIGHT_REGULAR
    return sorted(
        faces,
        key=lambda f: ((f.italic != italic) * 2 + (f.styled_bold(bold) != bold),
                       abs(f.nearest_weight(target) - target), f.path, f.index),
    )


_CANDIDATES: dict[tuple, list[FaceInfo]] = {}


def _candidates(index: FontIndex, script: str, generic: str, bold: bool, italic: bool,
                ordering: Optional[str]) -> list[FaceInfo]:
    key = (id(index), script if script not in CJK_SCRIPTS else "cjk", generic, bold, italic, ordering)
    found = _CANDIDATES.get(key)
    if found is None:
        found, seen = [], set()
        for family in _families_for(script, generic, ordering):
            for face in _style_sorted(index.family_faces(family), bold, italic):
                if face.key not in seen:
                    seen.add(face.key)
                    found.append(face)
        _CANDIDATES[key] = found
    return found


# ---------------------------------------------------------------------------
# The chain
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Fallback:
    """Where a character is drawn from."""

    face: Optional[FaceInfo]  # None: no installed font has it
    script: str
    slot_missing: str = ""  # the run's slot font (eastAsia / cs) that is not installed
    # The font the PDF names for the character: the run's font for its slot (slot_font), "" when the document
    # names none - then the face found here is named; East Asian characters: cjk_pdf_name. The face only gives the
    # layout (/Widths); the viewer draws with the named font or its own substitute (see FontChoice.base_font).
    pdf_name: str = ""


def resolve(
    index: FontIndex,
    primary: FontChoice,
    cp: int,
    hints: ScriptHints,
    primary_has: Callable[[int], bool],
    ordering: Optional[str] = None,
) -> Fallback:
    """The face that draws *cp* in a run whose font resolved to *primary*.

    *primary_has* tells whether the primary face can draw *cp* (its own glyph
    or an equivalent one, see ``pdf_fonts._FaceGlyphs``); *ordering* is the
    CJK collection preferred for the character.
    """
    script = script_of(cp)
    cjk = script in CJK_SCRIPTS
    bold, italic = primary.bold, primary.italic
    generic = primary.face.generic or generic_class_of_name(primary.requested)
    named = slot_font(script, hints)
    # The run's own font (ascii / hAnsi) is *primary* already; East Asian and complex scripts try their slot font.
    slot = named if cjk or script in COMPLEX_SCRIPTS else ""
    slot_missing = ""
    if slot:
        choice = index.select(slot, bold, italic)
        if choice is not None:
            for face in _style_sorted(index.family_faces(choice.family_name), bold, italic):
                if face.has_char(cp):
                    return Fallback(face, script, pdf_name=named)
        if choice is None or choice.substituted:
            slot_missing = slot
    if cjk:
        if primary.face.has_char(cp) and is_cjk_face(primary.face):
            return Fallback(primary.face, script, slot_missing, named)
    elif primary_has(cp):
        return Fallback(primary.face, script, pdf_name=named)
    else:
        for face in _style_sorted(index.family_faces(primary.family_name), bold, italic):
            if face.has_char(cp):
                return Fallback(face, script, pdf_name=named)
    for face in _candidates(index, script, generic, bold, italic, ordering):
        if face.has_char(cp):
            return Fallback(face, script, slot_missing, named)
    if cjk and primary_has(cp):
        return Fallback(primary.face, script, slot_missing, named)
    face = index.face_with_char(cp, bold, italic, generic)
    return Fallback(face, script, slot_missing, named)

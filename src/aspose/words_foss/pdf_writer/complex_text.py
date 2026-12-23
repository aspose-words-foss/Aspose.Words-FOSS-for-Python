"""Complex-script text drawn with non-embedded fonts (EMBED_NONE): bidirectional order,
Arabic letter forms, Indic / Myanmar pre-base vowel signs.

A non-embedded font is named, not shipped: the PDF only says *which characters* are drawn, one
glyph per code at the advance given in ``/Widths``, and the viewer draws the glyph its own copy of
the font has for that character.  What an OpenType shaping engine does with the font's GSUB / GPOS
tables is out of reach; what can be done has to be expressed with characters:

* **Bidirectional text** (Unicode Standard Annex #9).  The embedding level of every character is
  resolved per paragraph by the port's ``BidiAlgorithm`` (Aspose's implementation, with Word's
  number separators: '+', '-', '/' join numbers only in Hebrew text); the paragraph level is the
  paragraph's ``bidi`` setting (rule HL1 - Word does not guess it from the text).  Lines are broken in logical order,
  then each line is put in visual order (L1 trailing blanks at the paragraph level, L2 reversal),
  right-to-left characters drawn right to left with combining marks kept after their base (L3) and
  mirrored glyphs (L4, the port's mirror table).
* **Arabic letter forms.**  The contextual forms and the lam-alef ligatures exist as characters
  (Arabic Presentation Forms-A / -B) that the usual Arabic fonts map (Arial, Times New Roman, Tahoma,
  Segoe UI, DejaVu Sans, Noto Sans Arabic); the port's ``BidiParagraph.perform_arabic_shaping``
  picks them from the joining types (Unicode ArabicShaping.txt).  The layout uses the widths of the
  presentation-form glyphs.
* **Pre-base vowel signs.**  In the Indic scripts and Myanmar some vowel signs (and the Myanmar
  medial ra) are stored after the consonant cluster but written before it (OpenType script
  development specifications: Devanagari etc. "reorder pre-base matras", Myanmar "pre-base
  reordering"): they are drawn before the cluster.

Not possible without the font, and not imitated: conjuncts, half forms, reph, below-base forms,
Myanmar stacked consonants (U+1039) and kinzi, mark positioning (GPOS) and font-specific
ligatures are glyph substitutions / positions of one particular font - there are no characters for
them, so the virama and the stacked consonants show as separate glyphs.

Text extraction keeps the logical text: the ToUnicode entry of a presentation form gives its
letters (``extracted_text``), a reordered cluster is marked with ``/ActualText`` (PDF 32000-1
14.9.4).  Right-to-left text stays in visual order in the content stream, as in Word's PDFs; text
extractors put it back in logical order.

Every function degrades to "no change" when the port's bidi package is not importable.
"""

from __future__ import annotations

import unicodedata
from typing import Optional, Sequence

try:  # the port (Aspose.Words FOSS for .NET, ported): always present in the merged package
    from aspose.foundation.bidi import bidichars
    from aspose.foundation.bidi.bidialgorithm import BidiAlgorithm
    from aspose.foundation.bidi.bidialgorithm_partial_part_2 import _apply_algorithm
    from aspose.foundation.bidi.bidicharactermirrorresolver import get_bidi_character_mirror
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
    from aspose.foundation.bidi.bidiparagraph import BidiParagraph
    from aspose.foundation.bidi.bidisourcerun import BidiSourceRun
    from aspose.foundation.bidi.letterform import LetterForm
    from aspose.foundation.bidi.unicodearabicshapingresolver import get_arabic_character_by_letter_form
    from aspose.foundation.bidi.unicodecharacterdataresolver import get_bidi_character_type

    PORT_BIDI = True
except ImportError:  # pragma: no cover - FOSS without the port
    PORT_BIDI = False

# ---------------------------------------------------------------------------
# Bidi character types
# ---------------------------------------------------------------------------

# Windows primary language ids (MS-LCID: LANGID & 0x3FF) of the run's complex-script language
# (w:lang/@w:bidi) that the port's BidiSourceRun(text, hebrewScript, arabicScript) distinguishes:
# '+', '-', '/' are number separators for Word only in Hebrew text (ISO 29500 Annex I.2, see the port's
# BidiAlgorithm.adjust_level_of_numeric_runs), ET is ignored next to Arabic text.
LANG_PRIMARY_MASK = 0x3FF
LANG_ARABIC = 0x01
LANG_HEBREW = 0x0D


def _bidi_type(ch: str) -> Optional["BidiCharacterType"]:
    if not PORT_BIDI:
        return None
    if ord(ch) > 0xFFFF:  # the port's table is per UTF-16 unit
        cls = unicodedata.bidirectional(ch)
        return BidiCharacterType.R if cls in ("R", "AL") else BidiCharacterType.L
    return get_bidi_character_type(ch)


def needs_bidi(text: str, rtl: bool = False) -> bool:
    """Whether *text* (in a paragraph of direction *rtl*) has to be put in visual order: a
    right-to-left paragraph, or right-to-left letters / embeddings.  Left-to-right text without them
    resolves to level 0 throughout (numbers alone stay in order)."""
    if not PORT_BIDI:
        return False
    if rtl:
        return True
    strong_rtl = (BidiCharacterType.R, BidiCharacterType.AL, BidiCharacterType.RLE, BidiCharacterType.RLO)
    return any(ord(ch) >= 0x0590 and _bidi_type(ch) in strong_rtl for ch in text)


def paragraph_levels(parts: Sequence[tuple[str, int]], rtl: bool) -> list[int]:
    """Embedding level of every character of the paragraph text ``"".join(text for text, _ in parts)``.

    *parts* are the paragraph's runs in logical order as ``(text, LCID of the run's complex-script
    language)``; *rtl* is the paragraph direction.  The port's ``BidiAlgorithm`` resolves the levels
    as ``BidiAlgorithm.apply(runs, rtl, False, False)`` does (X1-X10, W1-W7 with Word's number
    separators, N1-N2, I1-I2, L1 at the paragraph end); the levels are read per character instead of
    ``get_result()``'s runs, because lines are reordered one by one.  (``convertToMsWordOrder`` is not
    used: it gives a number inside right-to-left text the level of that text, for Aspose's renderer,
    which draws numbers left to right by itself - the UAX #9 levels say that with the level.)
    """
    text = "".join(t for t, _ in parts)
    if not PORT_BIDI or not text:
        return [0] * len(text)
    sources = []
    for t, lcid in parts:
        if not t:
            continue
        primary = int(lcid or 0) & LANG_PRIMARY_MASK
        sources.append(BidiSourceRun(t, primary == LANG_HEBREW, primary == LANG_ARABIC))
    algorithm = BidiAlgorithm(sources, bool(rtl), False, False)
    _apply_algorithm(algorithm)
    levels: list[int] = []
    unit = 0
    for ch in text:
        levels.append(algorithm.get_embedding_level(unit))
        unit += 2 if ord(ch) > 0xFFFF else 1
    return levels


def is_blank(ch: str) -> bool:
    """Whitespace for rule L1 (types WS / S / B): reset to the paragraph level at a line end."""
    return ch.isspace()


def line_levels(levels: Sequence[int], text: str, base_level: int) -> list[int]:
    """UAX #9 L1 on one line: blanks at the end of the line, and before a tab, take the paragraph
    level *base_level*."""
    out = list(levels)
    trailing = True
    for i in range(len(text) - 1, -1, -1):
        ch = text[i]
        if ch == "\t":
            out[i] = base_level
            trailing = True
        elif trailing and is_blank(ch):
            out[i] = base_level
        else:
            trailing = False
    return out


def visual_order(levels: Sequence[int]) -> list[int]:
    """UAX #9 L2: the indexes of the units of one line (logical order, one level each) in visual
    order - from the highest level down to the lowest odd level, every maximal sequence at that level
    or higher is reversed."""
    order = list(range(len(levels)))
    if not order:
        return order
    highest = max(levels)
    lowest = min(levels)
    lowest_odd = lowest if lowest % 2 else lowest + 1
    for level in range(highest, lowest_odd - 1, -1):
        i = 0
        n = len(order)
        while i < n:
            if levels[order[i]] >= level:
                j = i
                while j < n and levels[order[j]] >= level:
                    j += 1
                order[i:j] = order[i:j][::-1]
                i = j
            else:
                i += 1
    return order


def _is_mark(ch: str) -> bool:
    return unicodedata.category(ch) in ("Mn", "Me")


def mirrored(ch: str) -> str:
    """The mirrored character drawn for *ch* at a right-to-left level (UAX #9 L4, Bidi_Mirroring_Glyph
    by the port's table)."""
    if not PORT_BIDI or ord(ch) > 0xFFFF:
        return ch
    return get_bidi_character_mirror(ch)


def rtl_drawing_text(text: str) -> str:
    """Characters of a right-to-left run (logical order) in drawing order, left to right: the
    clusters (a base character and its combining marks) reversed, every mark kept after its base -
    zero-advance mark glyphs are drawn over the glyph before them (UAX #9 L3) - and mirrored
    characters (L4)."""
    clusters: list[list[str]] = []
    for ch in text:
        if clusters and _is_mark(ch):
            clusters[-1].append(ch)
        else:
            clusters.append([mirrored(ch)])
    return "".join("".join(c) for c in reversed(clusters))


def visual_pieces(text: str, levels: Sequence[int]) -> list[tuple[int, int, int]]:
    """``(start, end, level)`` of the same-level pieces of one line (logical order, *levels* after
    L1), listed in visual order (L2)."""
    pieces: list[tuple[int, int, int]] = []
    start = 0
    for i in range(1, len(text) + 1):
        if i == len(text) or levels[i] != levels[start]:
            pieces.append((start, i, levels[start]))
            start = i
    order = visual_order([p[2] for p in pieces])
    return [pieces[k] for k in order]


# ---------------------------------------------------------------------------
# Arabic letter forms
# ---------------------------------------------------------------------------

def _has_arabic(text: str) -> bool:
    return any(0x0600 <= ord(ch) <= 0x08FF for ch in text)


def _units(text: str) -> str:
    """*text* as UTF-16 code units (the port shapes per unit, like C#)."""
    if all(ord(ch) <= 0xFFFF for ch in text):
        return text
    return "".join(
        ch if ord(ch) <= 0xFFFF
        else chr(0xD800 + ((ord(ch) - 0x10000) >> 10)) + chr(0xDC00 + ((ord(ch) - 0x10000) & 0x3FF))
        for ch in text
    )


def _from_units(units: str) -> str:
    if not any(0xD800 <= ord(u) <= 0xDFFF for u in units):
        return units
    return units.encode("utf-16-le", "surrogatepass").decode("utf-16-le", "replace")


_ALEFS = frozenset("آأإا")


def _lam_alef_ligatures() -> dict[str, str]:
    """Lam-alef ligature -> its alef (the port's ``bidichars`` names)."""
    if not PORT_BIDI:
        return {}
    b = bidichars
    return {
        b.ARABIC_LAM_ALEF_MADDA_ABOVE_ISOLATED: b.ARABIC_ALEF_MADDA_ABOVE,
        b.ARABIC_LAM_ALEF_MADDA_ABOVE_FINAL: b.ARABIC_ALEF_MADDA_ABOVE,
        b.ARABIC_LAM_ALEF_HAMZA_ABOVE_ISOLATED: b.ARABIC_ALEF_HAMZA_ABOVE,
        b.ARABIC_LAM_ALEF_HAMZA_ABOVE_FINAL: b.ARABIC_ALEF_HAMZA_ABOVE,
        b.ARABIC_LAM_ALEF_HAMZA_BELOW_ISOLATED: b.ARABIC_ALEF_HAMZA_BELOW,
        b.ARABIC_LAM_ALEF_HAMZA_BELOW_FINAL: b.ARABIC_ALEF_HAMZA_BELOW,
        b.ARABIC_LAM_ALEF_ISOLATED: b.ARABIC_ALEF,
        b.ARABIC_LAM_ALEF_FINAL: b.ARABIC_ALEF,
    }


LAM_ALEF: dict[str, str] = _lam_alef_ligatures()


def shape_runs(texts: Sequence[str]) -> list[str]:
    """Arabic letters of the run texts *texts* (one paragraph, logical order) replaced by their
    contextual presentation forms, joining across run boundaries (Word joins letters of differently
    formatted runs); a lam-alef ligature belongs to the lam's run, its alef is dropped."""
    joined = "".join(texts)
    if not PORT_BIDI or not _has_arabic(joined):
        return list(texts)
    logical = _units(joined)
    shaped = BidiParagraph.perform_arabic_shaping(joined)
    owner: list[int] = []
    for k, t in enumerate(texts):
        owner.extend([k] * len(_units(t)))
    out: list[list[str]] = [[] for _ in texts]
    i = j = 0
    lam_pending = False
    while j < len(shaped) and i < len(logical):
        ch = shaped[j]
        if ch in LAM_ALEF and logical[i] == bidichars.ARABIC_LAM:
            out[owner[i]].append(ch)
            lam_pending = True
            i += 1
            j += 1
        elif lam_pending and logical[i] in _ALEFS:
            lam_pending = False  # merged into the ligature
            i += 1
        else:
            out[owner[i]].append(ch)
            i += 1
            j += 1
    return [_from_units("".join(chars)) for chars in out]


def shape_text(text: str) -> str:
    """:func:`shape_runs` for one piece of text."""
    return shape_runs([text])[0]


_LOGICAL: dict[int, str] = {}


def _logical_table() -> dict[int, str]:
    if _LOGICAL or not PORT_BIDI:
        return _LOGICAL
    for base in range(0x0620, 0x08FF + 1):
        ch = chr(base)
        for form in (LetterForm.Initial, LetterForm.Medial, LetterForm.Final, LetterForm.Isolated):
            shaped = get_arabic_character_by_letter_form(ch, form)
            if shaped != ch:
                _LOGICAL.setdefault(ord(shaped), ch)
    for ligature, alef in LAM_ALEF.items():
        # Drawn only in right-to-left runs, i.e. in visual order: alef (left) then lam (right).
        _LOGICAL[ord(ligature)] = alef + bidichars.ARABIC_LAM
    return _LOGICAL


def extracted_text(cp: int) -> str:
    """The text a drawn character stands for (its ToUnicode entry): the letters of an Arabic
    presentation form produced by :func:`shape_runs`, the character itself otherwise.  A ligature
    lists its letters in drawing order, like the right-to-left run it is drawn in, so an extractor
    that reverses the run to logical order gets them right (verified with pdfium)."""
    if 0xFB50 <= cp <= 0xFEFC:
        return _logical_table().get(cp, chr(cp))
    return chr(cp)


def presentation_letters(cp: int) -> Optional[str]:
    """The Arabic letters of presentation form *cp* (logical order), ``None`` for other characters."""
    if not 0xFB50 <= cp <= 0xFEFC:
        return None
    text = _logical_table().get(cp)
    if text is None:
        return None
    return text[::-1] if len(text) > 1 else text


# ---------------------------------------------------------------------------
# Pre-base vowel signs (Indic scripts, Myanmar)
# ---------------------------------------------------------------------------

# The nine Indic blocks share the ISCII-based layout (The Unicode Standard, ch. 12): consonants at
# block offsets 0x15-0x39 and 0x58-0x5F, nukta 0x3C, virama 0x4D.
_INDIC_BLOCKS = (0x0900, 0x0980, 0x0A00, 0x0A80, 0x0B00, 0x0B80, 0x0C00, 0x0C80, 0x0D00)
_INDIC_NUKTA, _INDIC_VIRAMA = 0x3C, 0x4D
# Further consonants outside those offsets (UnicodeData: Devanagari U+0978-U+097F).
_INDIC_EXTRA_CONSONANTS = frozenset(range(0x0978, 0x0980))
# Vowel signs written to the left of the consonant cluster: Indic_Positional_Category = Left
# (Unicode IndicPositionalCategory.txt) - "pre-base matras" of the OpenType Indic specifications.
INDIC_PREBASE = frozenset({
    0x093F, 0x094E,  # Devanagari i, prishthamatra e
    0x09BF, 0x09C7, 0x09C8,  # Bengali i, e, ai
    0x0A3F,  # Gurmukhi i
    0x0ABF,  # Gujarati i
    0x0B47,  # Oriya e
    0x0BC6, 0x0BC7, 0x0BC8,  # Tamil e, ee, ai
    0x0D46, 0x0D47, 0x0D48,  # Malayalam e, ee, ai
})
_ZWJ_ZWNJ = frozenset({0x200C, 0x200D})
#: Scripts (``font_fallback.script_of`` names) whose pre-base vowel signs are reordered here.
PREBASE_SCRIPTS = frozenset({
    "devanagari", "bengali", "gurmukhi", "gujarati", "oriya", "tamil", "telugu", "kannada", "malayalam",
    "myanmar",
})

# Myanmar (OpenType "mym2" specification): the vowel sign E (U+1031, Shan E U+1084) and the medial
# ra (U+103C) are written before the base consonant, E first.
MYANMAR_PREBASE_VOWELS = frozenset({0x1031, 0x1084})
MYANMAR_MEDIAL_RA = 0x103C
_MYANMAR_VIRAMA = 0x1039  # invisible stacker: the next consonant is subjoined
_MYANMAR_KINZI = "င်္"


def _indic_block(cp: int) -> Optional[int]:
    for base in _INDIC_BLOCKS:
        if base <= cp < base + 0x80:
            return base
    return None


def _is_indic_consonant(cp: int, block: int) -> bool:
    if _indic_block(cp) != block:
        return False
    off = cp - block
    return 0x15 <= off <= 0x39 or 0x58 <= off <= 0x5F or cp in _INDIC_EXTRA_CONSONANTS


def _is_myanmar_base(cp: int) -> bool:
    # Consonants, independent vowels and the other base letters of the Myanmar block (UnicodeData
    # general category Lo; the digits and U+104E can carry medials too).
    return 0x1000 <= cp <= 0x109F and (
        unicodedata.category(chr(cp)) == "Lo" or 0x1040 <= cp <= 0x1049 or cp in (0x104E, 0x25CC)
    )


def _is_myanmar_dependent(cp: int) -> bool:
    return (0x1000 <= cp <= 0x109F or 0xAA60 <= cp <= 0xAA7F or 0xA9E0 <= cp <= 0xA9FF) and \
        unicodedata.category(chr(cp)) in ("Mn", "Mc")


def _indic_cluster(text: str, i: int) -> tuple[int, Optional[int]]:
    """End of the consonant cluster C [N] (H [ZWJ|ZWNJ] C [N])* starting at *i* and the index of a
    pre-base vowel sign right after it (``None``: none)."""
    n = len(text)
    block = _indic_block(ord(text[i]))
    j = i + 1
    if j < n and ord(text[j]) == block + _INDIC_NUKTA:
        j += 1
    while j < n and ord(text[j]) == block + _INDIC_VIRAMA:
        k = j + 1
        if k < n and ord(text[k]) in _ZWJ_ZWNJ:
            k += 1
        if k < n and _is_indic_consonant(ord(text[k]), block):
            j = k + 1
            if j < n and ord(text[j]) == block + _INDIC_NUKTA:
                j += 1
        else:
            return k, None  # a dead consonant (visible virama) ends the cluster
    if j < n and ord(text[j]) in INDIC_PREBASE and _indic_block(ord(text[j])) == block:
        return j, j
    return j, None


def _myanmar_cluster(text: str, i: int) -> int:
    """End of the Myanmar syllable [kinzi] base (U+1039 base)* dependents* starting at *i*."""
    n = len(text)
    j = i + 3 if text.startswith(_MYANMAR_KINZI, i) else i
    j += 1  # the base
    while j < n:
        cp = ord(text[j])
        if cp == _MYANMAR_VIRAMA and j + 1 < n and _is_myanmar_base(ord(text[j + 1])):
            j += 2
        elif _is_myanmar_dependent(cp) or cp in (0xFE00, 0x200C, 0x200D):
            j += 1
        else:
            break
    return j


def has_prebase(text: str) -> bool:
    return any(ord(ch) in INDIC_PREBASE or ord(ch) in MYANMAR_PREBASE_VOWELS or ord(ch) == MYANMAR_MEDIAL_RA
               for ch in text)


def prebase_segments(text: str) -> list[tuple[str, Optional[str]]]:
    """*text* (logical order) split into ``(drawn text, logical text)`` pieces: a syllable whose
    pre-base vowel sign / medial ra is drawn before its consonants has its logical text as the second
    item, any other piece ``None`` (drawn as stored)."""
    out: list[tuple[str, Optional[str]]] = []
    plain: list[str] = []
    i, n = 0, len(text)
    while i < n:
        cp = ord(text[i])
        block = _indic_block(cp)
        if block is not None and _is_indic_consonant(cp, block):
            end, pre = _indic_cluster(text, i)
            if pre is not None:
                if plain:
                    out.append(("".join(plain), None))
                    plain = []
                out.append((text[pre] + text[i:pre], text[i:pre + 1]))
                i = pre + 1
                continue
            plain.append(text[i:end])
            i = end
            continue
        if _is_myanmar_base(cp) or text.startswith(_MYANMAR_KINZI, i):
            end = _myanmar_cluster(text, i)
            syllable = text[i:end]
            vowels = [ch for ch in syllable if ord(ch) in MYANMAR_PREBASE_VOWELS]
            medial_ra = [ch for ch in syllable if ord(ch) == MYANMAR_MEDIAL_RA]
            if vowels or medial_ra:
                rest = [ch for ch in syllable
                        if ord(ch) not in MYANMAR_PREBASE_VOWELS and ord(ch) != MYANMAR_MEDIAL_RA]
                drawn = "".join(vowels + medial_ra + rest)
                if drawn != syllable:
                    if plain:
                        out.append(("".join(plain), None))
                        plain = []
                    out.append((drawn, syllable))
                    i = end
                    continue
            plain.append(syllable)
            i = end
            continue
        plain.append(text[i])
        i += 1
    if plain:
        out.append(("".join(plain), None))
    return out


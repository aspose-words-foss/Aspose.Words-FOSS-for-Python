"""Non-embedded simple TrueType fonts for fpdf2 (EMBED_NONE mode).

fpdf2 can only *embed* TrueType fonts (``add_font`` writes a subset as a
Type0 / Identity-H font whose codes are glyph ids - meaningless without the
font file).  A document font that is referenced by name only has to be a
simple font with a real encoding instead:

    /Type /Font /Subtype /TrueType /BaseFont /Carlito,Bold
    /FirstChar .. /LastChar .. /Widths [..]
    /Encoding << /Type /Encoding /BaseEncoding /WinAnsiEncoding
                 /Differences [1 /uni0410 /uni0411 ..] >>
    /FontDescriptor << .. no /FontFile* .. >>   /ToUnicode <CMap stream>

Integration with fpdf2 (2.9):

* :class:`AwFont` is registered in ``pdf.fonts`` like any font and selected
  with ``pdf.set_font``.  It is a ``TTFFont`` subclass so fpdf2 takes its
  Unicode text path (no latin-1 encoding, per-fragment ``subset.pick``),
  but it never reads the font file: widths come from the face's ``hmtx``
  (:class:`font_sources.FaceMetrics`), and ``subset.pick`` hands out
  single-byte codes of the font's own encoding.  Every resource holds at most
  255 codes; when one is full, fpdf2's fallback-font hook
  (:meth:`AwFPDF.get_fallback_font`) moves the character to a second
  resource of the same face (``aw-carlito~1``), and so on.
* :class:`AwOutputProducer` writes these fonts itself (fpdf2 would try to
  embed a ``TTFFont``); core fonts and anything else are left to fpdf2.

Nothing is embedded: no ``FontFile``/``FontFile2``/``FontFile3`` streams.
"""

from __future__ import annotations

import logging
import os
from contextlib import contextmanager, nullcontext
from copy import deepcopy
from dataclasses import dataclass, field, replace
from typing import Any, Callable, ContextManager, Iterator, Optional

from fpdf import FPDF
from fpdf.enums import CharVPos, TextEmphasis
from fpdf.fonts import TTFFont
from fpdf.line_break import Fragment
from fpdf.output import OutputProducer
from fpdf.syntax import Name, PDFContentStream, PDFObject

from aspose.words_foss.pdf_writer import complex_text, font_fallback
from aspose.words_foss.pdf_writer.complex_text import PREBASE_SCRIPTS
from aspose.words_foss.pdf_writer.constants import FIT_EPS_MM, FPDF_BASELINE_FONT_RATIO
from aspose.words_foss.pdf_writer.font_fallback import (
    CJK_SCRIPTS,
    COMPLEX_SCRIPTS,
    NO_HINTS,
    RTL_SCRIPTS,
    CidCollection,
    ScriptHints,
    is_cid_char,
    script_of,
    script_title,
)
from aspose.words_foss.pdf_writer.font_sources import (
    WEIGHT_BOLD,
    FaceInfo,
    FaceMetrics,
    FontChoice,
    face_choice,
    font_index,
    normalized_font_name,
)

_log = logging.getLogger("aspose.words_foss.pdf_writer.fonts")
_log.addHandler(logging.NullHandler())

# /ItalicAngle written for a synthesized italic (the face has none): descriptor
# metadata only - viewers draw nothing differently, the glyphs are slanted by
# the text matrix.  A typical italic slant (Microsoft / metric-clone italic
# faces report post.italicAngle -7 .. -16, e.g. Carlito -7, Liberation Sans -12).
SYNTHETIC_ITALIC_ANGLE = -11.0

# ---------------------------------------------------------------------------
# Encoding helpers
# ---------------------------------------------------------------------------


def _winansi() -> dict[int, int]:
    """Unicode code point -> WinAnsiEncoding code."""
    out: dict[int, int] = {}
    for code in range(32, 256):
        if code == 127:
            continue
        try:
            ch = bytes([code]).decode("cp1252")
        except UnicodeDecodeError:
            continue
        out.setdefault(ord(ch), code)
    return out


WINANSI_CODE: dict[int, int] = _winansi()
WINANSI_CHAR: dict[int, int] = {code: cp for cp, code in WINANSI_CODE.items()}

# Codes handed out to characters without a WinAnsi code (or whose WinAnsi
# code is taken): codes WinAnsi leaves undefined first, then the rarely used
# upper Latin-1 letters, then the typographic block, ASCII last.  0 is never
# used (fpdf2 drops it), 32 is always the space (word spacing).
_UNDEFINED = [c for c in range(1, 256) if c != 32 and c not in WINANSI_CHAR]
_POOL: tuple[int, ...] = tuple(
    _UNDEFINED
    + [c for c in range(255, 159, -1) if c not in _UNDEFINED]
    + [c for c in range(159, 127, -1) if c not in _UNDEFINED]
    + [c for c in range(126, 32, -1)]
)
MAX_CODES = 1 + len(_POOL)  # space + pool = 255 per resource

# Characters a font often lacks, and the glyph drawn for them instead
# (the PDF text keeps the original character through /ToUnicode): the Unicode
# space / dash / quote variants, and Word's symbol-font private-use codes
# (U+F000 + code) by the Symbol and Wingdings code charts (Symbol 0xB7 bullet,
# Wingdings 0xA7 small square, 0xD8 arrowhead, 0xFC check mark, 0x6F white
# square, 0x76 diamond).
_EQUIVALENTS: dict[int, tuple[int, ...]] = {
    0x00A0: (0x20,),
    0x2000: (0x20,), 0x2001: (0x20,), 0x2002: (0x20,), 0x2003: (0x20,), 0x2004: (0x20,),
    0x2005: (0x20,), 0x2006: (0x20,), 0x2007: (0x20,), 0x2008: (0x20,), 0x2009: (0x20,),
    0x200A: (0x20,), 0x202F: (0x20,), 0x205F: (0x20,), 0x3000: (0x20,),
    0x2010: (0x2D,), 0x2011: (0x2010, 0x2D), 0x2012: (0x2013, 0x2D), 0x2212: (0x2013, 0x2D),
    0x2013: (0x2D,), 0x2014: (0x2013, 0x2D), 0x2015: (0x2014, 0x2013, 0x2D),
    0x2018: (0x27,), 0x2019: (0x27,), 0x201A: (0x2C,), 0x201B: (0x2018, 0x27),
    0x201C: (0x22,), 0x201D: (0x22,), 0x201E: (0x22,), 0x201F: (0x201C, 0x22),
    0x2022: (0xB7,), 0x2023: (0x2022, 0xB7), 0x2043: (0x2013, 0x2D), 0x25CF: (0x2022, 0xB7),
    0x2219: (0x2022, 0xB7), 0x00AD: (0x2D,),
    # Symbol-font private-use codes typed in a text font (list bullets).
    0xF0B7: (0x2022, 0xB7), 0xF0A7: (0x25AA, 0x25A0, 0x2022, 0xB7), 0xF0D8: (0x27A2, 0x25BA, 0x3E),
    0xF0FC: (0x2713, 0x221A), 0xF06F: (0x25A1, 0x6F), 0xF076: (0x2756, 0x25C6, 0x2022),
}
_ZERO_WIDTH = {0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF}


def glyph_name(cp: int) -> str:
    """Standard glyph name of a code point (AGL name, else ``uniXXXX``)."""
    from fontTools.agl import UV2AGL

    name = UV2AGL.get(cp)
    if name:
        return name
    return f"uni{cp:04X}" if cp <= 0xFFFF else f"u{cp:05X}"


class _FaceGlyphs:
    """Glyph name and width (1/1000 em) drawn for each character of a face,
    shared by all resources of the face (and their FPDFRecorder copies)."""

    def __init__(self, metrics: FaceMetrics) -> None:
        self.metrics = metrics
        self._cache: dict[int, tuple[str, int, bool]] = {}
        self._widths: dict[int, int] = {}  # width of each cached glyph, for text_width

    def __deepcopy__(self, memo: dict) -> "_FaceGlyphs":
        return self

    def glyph(self, cp: int) -> tuple[str, int, bool]:
        """``(glyph name, width, found)`` for *cp*."""
        hit = self._cache.get(cp)
        if hit is not None:
            return hit
        m = self.metrics
        width = m.width(cp)
        if width is not None:
            hit = (glyph_name(cp), width, True)
        else:
            for eq in _EQUIVALENTS.get(cp, ()):
                eq_w = m.width(eq)
                if eq_w is not None:
                    hit = (glyph_name(eq), eq_w, True)
                    break
            else:
                zero = cp in _ZERO_WIDTH
                hit = (glyph_name(cp), 0 if zero else self._form_width(cp), zero)
        self._cache[cp] = hit
        self._widths[cp] = hit[1]
        return hit

    def _form_width(self, cp: int) -> int:
        """Width of a character the face has no glyph for: for an Arabic presentation form
        (``complex_text.shape_runs``) the width of its letters in this face - the nominal glyphs
        approximate the contextual ones, which only the font's GSUB knows (the PDF names the form, the
        viewer draws its own font's glyph); else the face's missing width."""
        m = self.metrics
        letters = complex_text.presentation_letters(cp)
        if letters:
            widths = [m.width(ord(ch)) for ch in letters]
            if all(w is not None for w in widths):
                return sum(widths)  # type: ignore[arg-type]
        return m.missing_width

    def width(self, cp: int) -> int:
        return self.glyph(cp)[1]

    def text_width(self, text: str) -> int:
        """Sum of the widths of *text*'s characters."""
        widths = self._widths
        try:
            return sum(map(widths.__getitem__, map(ord, text)))  # why: C-level loop over cached widths
        except KeyError:
            for ch in text:
                self.glyph(ord(ch))
            return sum(map(widths.__getitem__, map(ord, text)))


# ---------------------------------------------------------------------------
# Font context (warnings), shared by a writer's FPDF objects
# ---------------------------------------------------------------------------


class FontContext:
    """Collects font warnings of one PDF write (substitutions, synthetic
    styles, missing glyphs); each message is logged once."""

    def __init__(self) -> None:
        self.warnings: list[str] = []
        self._missing: set[object] = set()

    def __deepcopy__(self, memo: dict) -> "FontContext":  # never rolled back
        return self

    def warn(self, message: str) -> None:
        if message not in self.warnings:
            self.warnings.append(message)
            _log.warning(message)

    def missing_glyph(self, family: str, cp: int) -> None:
        """A character no installed font has a glyph for, drawn in *family*
        by glyph name (warned once per font and script)."""
        script = script_of(cp)
        if (family, script) not in self._missing:
            self._missing.add((family, script))
            self.warn(
                f"No installed font has glyphs for {script_title(script)} characters "
                f"(first: U+{cp:04X}); they are written in font '{family}' by glyph name only "
                "and show only if the PDF viewer's font has them."
            )

    def complex_script(self, script: str) -> None:
        """Text of a script that needs shaping: what the non-embedded fonts cannot show
        (``complex_text``: right-to-left order, Arabic presentation forms and pre-base vowel signs are
        done; glyph substitutions and positions of the font are not).  Hebrew needs nothing more."""
        if script in self._missing or script == "hebrew":
            return
        self._missing.add(script)
        title = script_title(script)
        if script == "arabic":
            message = (
                "Arabic text is drawn with Unicode presentation forms (contextual letter forms, lam-alef) "
                "in right-to-left order; other ligatures and the mark positioning of the font need the "
                "embedded font, which is not written."
            )
        elif script in RTL_SCRIPTS:
            message = (
                f"{title} text is drawn in right-to-left order, but its letters are not joined: shaping "
                "needs the embedded font, which is not written."
            )
        elif script in PREBASE_SCRIPTS:
            message = (
                f"{title} text: pre-base vowel signs are drawn before their consonants, but conjuncts, "
                "half forms, stacked consonants and mark positioning are glyph substitutions of the font "
                "that cannot be written without embedding it; consonant clusters show as separate "
                "letters (visible virama)."
            )
        else:
            message = (
                f"{title} text needs shaping (glyph substitution and mark positioning of the font), which "
                "cannot be written without embedding the font; it is drawn as separate characters."
            )
        self.warn(message)

    def missing_cjk(self, script: str, cp: int, name: str, ordering: str) -> None:
        """East Asian characters no installed font has, written in a CID font
        that only names *name* (the viewer has to supply it)."""
        if ("cjk", script) not in self._missing:
            self._missing.add(("cjk", script))
            self.warn(
                f"No installed font has glyphs for {script_title(script)} characters "
                f"(first: U+{cp:04X}); they refer to the font '{name}' (Adobe-{ordering}, not embedded) "
                "and show only if the PDF viewer has a font for them."
            )

    def slot_font_missing(self, requested: str, used: str) -> None:
        """The run's East Asian / complex-script font is not installed."""
        if ("slot", requested) not in self._missing:
            self._missing.add(("slot", requested))
            self.warn(f"Font '{requested}' is not installed; its characters use '{used}'.")

    def note_choice(self, choice: FontChoice) -> None:
        requested = choice.requested_display
        used = choice.family_name
        if choice.substituted:
            extra = (
                " (no light weight available)"
                if "light" in choice.requested and "light" not in used.lower()
                else ""
            )
            self.warn(f"Font '{requested}' is not installed; substituted by '{used}'{extra}.")
        if choice.synthetic_bold or choice.synthetic_italic:
            what = " and ".join(
                s for s, on in (("bold", choice.synthetic_bold), ("italic", choice.synthetic_italic)) if on
            )
            self.warn(
                f"Font '{used}' has no {what} face; the {what} style is left to the PDF viewer "
                f"(/BaseFont {choice.base_font})."
            )


# ---------------------------------------------------------------------------
# The fpdf2 font object
# ---------------------------------------------------------------------------


class _Cmap:
    """``font.cmap`` for fpdf2's fallback test (``ord(ch) in font.cmap``):
    true when the character has (or gets) a code in this resource."""

    __slots__ = ("font",)

    def __init__(self, font: "AwFont") -> None:
        self.font = font

    def __contains__(self, cp: object) -> bool:
        return isinstance(cp, int) and self.font.allocate(cp) is not None


class _Subset:
    """``font.subset`` for fpdf2's TTF text rendering: ``pick`` = our code."""

    __slots__ = ("font",)

    def __init__(self, font: "AwFont") -> None:
        self.font = font

    def pick(self, cp: int) -> Optional[int]:
        return self.font.allocate(cp)


class AwFont(TTFFont):
    """One non-embedded simple TrueType font resource of an installed face."""

    def __init__(
        self,
        i: int,
        fontkey: str,
        choice: FontChoice,
        glyphs: _FaceGlyphs,
        ctx: FontContext,
        root_key: Optional[str] = None,
    ) -> None:  # pylint: disable=super-init-not-called - no font file is opened
        face = choice.face
        upm = face.units_per_em or 1000
        self.i = i
        self.type = "TTF"  # fpdf2's Unicode text path
        self.fontkey = fontkey
        self.name = choice.base_font
        self.emphasis = TextEmphasis.coerce(choice.style)
        self.scale = 1000 / upm
        self.up = round(face.underline_position * 1000 / upm)
        self.ut = max(1, round(face.underline_thickness * 1000 / upm))
        self.sp = round(face.strike_position * 1000 / upm)
        self.ss = max(1, round(face.strike_size * 1000 / upm))
        self.color_font = None
        self.is_symbol = False
        self.biggest_size_pt = 0.0
        self.missing_glyphs = []
        self.desc = None
        self.cmap = _Cmap(self)
        self.subset = _Subset(self)
        self.choice = choice
        self.glyphs = glyphs
        self.ctx = ctx
        self.root_key = root_key or fontkey
        # fpdf2 family of this resource (the key without the style letters).
        self.fpdf_family = fontkey[: len(fontkey) - len(choice.style)] if choice.style else fontkey
        self.resource_keys: list[str] = [fontkey]  # used on the root resource only
        self.code_of: dict[int, int] = {32: 32}
        self.cp_of: dict[int, int] = {32: 32}
        self._pool_pos = 0
        # Characters that _parse_chars has put in this (root) resource itself; they always stay there.
        self.own_chars: set[str] = set()

    # -- copying (fpdf2's FPDFRecorder deep-copies the FPDF state) ---------

    _SHARED = ("choice", "glyphs", "ctx")

    def __deepcopy__(self, memo: dict) -> "AwFont":
        copy = type(self).__new__(type(self))
        memo[id(self)] = copy
        for attr in ("i", "type", "fontkey", "name", "emphasis", "scale", "up", "ut", "sp", "ss",
                     "color_font", "is_symbol", "biggest_size_pt", "desc"):
            setattr(copy, attr, getattr(self, attr))
        copy.missing_glyphs = list(self.missing_glyphs)
        copy.cmap = _Cmap(copy)
        copy.subset = _Subset(copy)
        for key, value in self.__dict__.items():
            copy.__dict__[key] = value if key in self._SHARED else deepcopy(value, memo)
        return copy

    def __repr__(self) -> str:
        return f"AwFont(i={self.i}, fontkey={self.fontkey}, base_font={self.name})"

    def close(self) -> None:  # nothing opened
        return None

    # -- codes ------------------------------------------------------------

    @property
    def is_full(self) -> bool:
        return len(self.code_of) >= MAX_CODES

    def allocate(self, cp: int) -> Optional[int]:
        """This resource's code for *cp*, assigned on first use; ``None`` when full."""
        code = self.code_of.get(cp)
        if code is not None:
            return code
        if cp in (10, 13):
            return None
        natural = WINANSI_CODE.get(cp)
        if natural is not None and natural not in self.cp_of:
            code = natural
        else:
            pool = _POOL
            pos = self._pool_pos
            while pos < len(pool) and pool[pos] in self.cp_of:
                pos += 1
            self._pool_pos = pos
            if pos >= len(pool):
                return None
            code = pool[pos]
        self.code_of[cp] = code
        self.cp_of[code] = cp
        if not self.glyphs.glyph(cp)[2]:
            self.ctx.missing_glyph(self.choice.family_name, cp)
        return code

    def overflow_key(self, pdf: FPDF, cp: int) -> Optional[str]:
        """Key of the resource of this face that holds *cp*, opening a new
        resource when the existing ones are full."""
        root = pdf.fonts.get(self.root_key)
        if not isinstance(root, AwFont):
            return None
        for key in root.resource_keys:
            res = pdf.fonts.get(key)
            if isinstance(res, AwFont) and cp in res.code_of:
                return key
        for key in root.resource_keys:
            res = pdf.fonts.get(key)
            if isinstance(res, AwFont) and res.allocate(cp) is not None:
                return key
        family = root.fpdf_family + f"~{len(root.resource_keys)}"
        key = family + root.choice.style
        res = AwFont(next_font_id(pdf), key, root.choice, root.glyphs, root.ctx, root_key=root.fontkey)
        pdf.fonts[key] = res
        root.resource_keys.append(key)
        return key if res.allocate(cp) is not None else None

    # -- fpdf2 font interface ----------------------------------------------

    def get_text_width(
        self, text: str, font_size_pt: float, _shaping: Optional[dict[str, Any]] = None
    ) -> tuple[int, float]:
        return len(text), self.glyphs.text_width(text) * font_size_pt * 0.001

    def escape_text(self, text: str) -> str:
        """*text* holds this font's codes (one char per code): a PDF literal string body."""
        out = []
        for ch in text:
            code = ord(ch)
            if ch in "()\\":
                out.append("\\" + ch)
            elif 32 <= code < 127:
                out.append(ch)
            else:
                out.append(f"\\{code & 0xFF:03o}")
        return "".join(out)

    def encode_text(self, text: str) -> str:
        codes = "".join(chr(c) for c in (self.allocate(ord(ch)) for ch in text) if c)
        return f"({self.escape_text(codes)}) Tj"

    # -- PDF objects ---------------------------------------------------------

    def pdf_dicts(self) -> tuple[dict[str, object], dict[str, object], bytes]:
        """(font dict without the descriptor / ToUnicode refs, descriptor dict, ToUnicode CMap)."""
        choice = self.choice
        codes = sorted(self.cp_of)
        first, last = codes[0], codes[-1]
        widths = [0] * (last - first + 1)
        differences: list[tuple[int, str]] = []
        for code in codes:
            cp = self.cp_of[code]
            name, width, _found = self.glyphs.glyph(cp)
            widths[code - first] = width
            natural_cp = WINANSI_CHAR.get(code)
            if natural_cp != cp or name != glyph_name(cp):
                differences.append((code, name))
        diff_parts: list[str] = []
        prev = None
        for code, name in differences:
            if prev is None or code != prev + 1:
                diff_parts.append(str(code))
            diff_parts.append(Name(name).serialize())
            prev = code
        if diff_parts:
            encoding = (
                "<< /Type /Encoding /BaseEncoding /WinAnsiEncoding /Differences [ "
                + " ".join(diff_parts) + " ] >>"
            )
        else:
            encoding = "/WinAnsiEncoding"
        base = Name(choice.base_font).serialize()
        font_dict: dict[str, object] = {
            "/Type": "/Font",
            "/Subtype": "/TrueType",
            "/BaseFont": base,
            "/FirstChar": first,
            "/LastChar": last,
            "/Widths": "[" + " ".join(str(w) for w in widths) + "]",
            "/Encoding": encoding,
        }
        desc = self.descriptor(base, symbolic=False)
        return font_dict, desc, _to_unicode_cmap(self.cp_of)

    def descriptor(self, base: str, symbolic: bool) -> dict[str, object]:
        """``/FontDescriptor`` entries of the face (no font file)."""
        choice = self.choice
        face = choice.face
        metrics = self.glyphs.metrics
        k = 1000.0 / (face.units_per_em or 1000)
        bold = choice.bold or face.bold
        italic = choice.italic or face.italic
        flags = 4 if symbolic else 32  # Symbolic / Nonsymbolic
        if face.fixed_pitch:
            flags |= 1
        if face.generic == "serif":
            flags |= 2
        if italic:
            flags |= 64
        if choice.bold:
            flags |= 262144  # ForceBold
        instance = face.instance_weight(choice.bold)  # a variable face: the weight measured
        if instance is not None:
            weight = instance
        else:
            weight = max(face.weight, WEIGHT_BOLD) if choice.synthetic_bold else face.weight
        italic_angle = face.italic_angle
        if choice.synthetic_italic and not italic_angle:
            italic_angle = SYNTHETIC_ITALIC_ANGLE
        bbox = [round(v * k) for v in face.bbox]
        # /StemV is not in the font tables: fpdf2's estimate from the weight
        # class (``fonts.TTFFont``: 50 + (usWeightClass / 65)^2), at least 120
        # for bold faces (FPDF's makefont value for bold fonts).  Metadata only.
        stem_v = round(50 + (weight / 65) ** 2) if not bold else max(120, round(50 + (weight / 65) ** 2))
        desc: dict[str, object] = {
            "/Type": "/FontDescriptor",
            "/FontName": base,
            "/Flags": flags,
            "/FontBBox": "[" + " ".join(str(v) for v in bbox) + "]",
            "/ItalicAngle": f"{italic_angle:g}",
            "/Ascent": round(face.ascent * k),
            "/Descent": round(face.descent * k),
            "/CapHeight": round(metrics.cap_height * k),
            "/StemV": stem_v,
            "/FontWeight": weight,
            "/MissingWidth": metrics.missing_width,
        }
        if metrics.x_height:
            desc["/XHeight"] = round(metrics.x_height * k)
        if face.avg_width:
            desc["/AvgWidth"] = round(face.avg_width * k)
        if face.max_width:
            desc["/MaxWidth"] = round(face.max_width * k)
        if face.line_gap > 0:
            desc["/Leading"] = round(face.line_gap * k)
        return desc


def _utf16_hex(text: str) -> str:
    return text.encode("utf-16-be", errors="surrogatepass").hex().upper()


def _to_unicode_cmap(cp_of: dict[int, int]) -> bytes:
    # The text each code stands for: the character drawn, or for an Arabic presentation form the
    # letters it was shaped from (complex_text.extracted_text) - extraction gives the document's text.
    entries = [
        f"<{code:02X}> <{_utf16_hex(complex_text.extracted_text(cp))}>\n" for code, cp in sorted(cp_of.items())
    ]
    blocks = []
    for start in range(0, len(entries), 100):
        chunk = entries[start : start + 100]
        blocks.append(f"{len(chunk)} beginbfchar\n{''.join(chunk)}endbfchar\n")
    return (
        "/CIDInit /ProcSet findresource begin\n"
        "12 dict begin\n"
        "begincmap\n"
        "/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def\n"
        "/CMapName /Adobe-Identity-UCS def\n"
        "/CMapType 2 def\n"
        "1 begincodespacerange\n<00> <FF>\nendcodespacerange\n"
        + "".join(blocks)
        + "endcmap\n"
        "CMapName currentdict /CMap defineresource pop\n"
        "end\n"
        "end"
    ).encode("latin-1")


# ---------------------------------------------------------------------------
# CJK: /Type0 fonts with a predefined UCS-2 CMap
# ---------------------------------------------------------------------------

# /DW of the CID fonts: ideographs, kana, Hangul and fullwidth forms are one
# em wide in CJK fonts.  The predefined CMaps map Unicode to CIDs of the
# Adobe collection, and /W is keyed by CID; the Unicode -> CID tables of the
# collections are not available offline, so the fonts carry only /DW and the
# text is positioned with TJ adjustments by the face's own advances (exact
# whatever /W a viewer assumes).
CID_DEFAULT_WIDTH = 1000


# Placeholder metrics of a CJK font that is only named (not installed), per
# 1000 em: only the advances matter for layout (full width, the CJK
# convention); the vertical values and box are typical of CJK fonts and are
# descriptor metadata only.
_VIRTUAL_CJK_CAP_HEIGHT = 733
_VIRTUAL_CJK_X_HEIGHT = 543


class _VirtualCjkMetrics:
    """Advances of a CJK font that is only named (no installed font has the
    characters): full width, half width for the halfwidth forms."""

    missing_width = CID_DEFAULT_WIDTH
    cap_height = _VIRTUAL_CJK_CAP_HEIGHT
    x_height = _VIRTUAL_CJK_X_HEIGHT

    def __deepcopy__(self, memo: dict) -> "_VirtualCjkMetrics":
        return self

    @staticmethod
    def width(cp: int) -> int:
        if 0xFF61 <= cp <= 0xFFDC or 0xFFE8 <= cp <= 0xFFEE:
            return CID_DEFAULT_WIDTH // 2
        return CID_DEFAULT_WIDTH

    def has(self, cp: int) -> bool:
        return True


def _virtual_face(name: str, generic: str) -> FaceInfo:
    """Index-like description of a CJK font that is not installed (placeholder
    metrics, see ``_VIRTUAL_CJK_CAP_HEIGHT``)."""
    return FaceInfo(
        path=f"<not installed: {name}>", index=0, family=name, subfamily="Regular", typo_family=name,
        full_name=name, ps_name="".join(name.split()), aliases=[name.lower()], weight=400, bold=False,
        italic=False, fixed_pitch=False, generic=generic, fs_type=0, units_per_em=1000, ascent=880,
        descent=-120, line_gap=0, typo_ascent=880, typo_descent=-120, typo_line_gap=0, win_ascent=1000,
        win_descent=300, cap_height=_VIRTUAL_CJK_CAP_HEIGHT, x_height=_VIRTUAL_CJK_X_HEIGHT,
        italic_angle=0.0, bbox=[-150, -300, 1100, 1000],
        avg_width=1000, max_width=1000, underline_position=-125, underline_thickness=50,
        strike_position=300, strike_size=50,
    )


class AwCidFont(AwFont):
    """A non-embedded CJK font resource: ``/Type0`` with a predefined
    Unicode CMap (``UniGB-UCS2-H`` ...) over a ``/CIDFontType2`` that names
    the font, with ``/CIDSystemInfo`` Adobe-GB1 / Japan1 / Korea1 / CNS1,
    ``/DW`` and a descriptor without font file.  Codes are UCS-2 (two bytes,
    big endian); one resource holds any number of characters."""

    def __init__(
        self,
        i: int,
        fontkey: str,
        choice: FontChoice,
        glyphs: "_FaceGlyphs",
        ctx: FontContext,
        collection: CidCollection,
    ) -> None:
        super().__init__(i, fontkey, choice, glyphs, ctx)
        self.collection = collection
        self.code_of = {}
        self.cp_of = {}

    def __repr__(self) -> str:
        return f"AwCidFont(i={self.i}, fontkey={self.fontkey}, base_font={self.name}, {self.collection.cmap})"

    @property
    def is_full(self) -> bool:
        return False

    def allocate(self, cp: int) -> Optional[int]:
        if cp in self.code_of:
            return cp
        if not is_cid_char(cp):
            return None
        self.code_of[cp] = cp
        self.cp_of[cp] = cp
        return cp

    def overflow_key(self, pdf: FPDF, cp: int) -> Optional[str]:
        return None

    def escape_text(self, text: str) -> str:
        """*text* holds UCS-2 codes (one char per code): a literal string body."""
        out = []
        for ch in text:
            for byte in (ord(ch) & 0xFFFF).to_bytes(2, "big"):
                if byte in (0x28, 0x29, 0x5C):
                    out.append("\\" + chr(byte))
                elif 32 <= byte < 127:
                    out.append(chr(byte))
                else:
                    out.append(f"\\{byte:03o}")
        return "".join(out)

    def tj_array(self, text: str) -> str:
        """``[<codes> adj <codes> ...] TJ``: each glyph advances by the face's
        own width (the font dictionary only declares ``/DW``)."""
        width = self.glyphs.width
        parts: list[str] = []
        run: list[str] = []
        for ch in text:
            cp = ord(ch)
            code = self.allocate(cp)
            if code is None:
                continue
            run.append(f"{code:04X}")
            adj = CID_DEFAULT_WIDTH - width(cp)
            if adj:
                parts.append("<" + "".join(run) + ">")
                parts.append(str(adj))
                run = []
        if run:
            parts.append("<" + "".join(run) + ">")
        return f"[{' '.join(parts)}] TJ" if parts else ""

    def encode_text(self, text: str) -> str:
        return self.tj_array(text)

    def pdf_dicts(self) -> tuple[dict[str, object], dict[str, object], bytes]:  # type: ignore[override]
        raise NotImplementedError("use cid_dicts()")

    def cid_dicts(self) -> tuple[dict[str, object], dict[str, object], dict[str, object]]:
        """(Type0 dict, CIDFont dict, descriptor dict); the references
        between them are added by the producer.

        No ``/ToUnicode``: the codes of a predefined ``Uni*-UCS2-H`` CMap are
        Unicode already and readers derive the text from the CMap and the
        Adobe collection (PDF 32000 9.10.2).  pdfminer / pdfplumber look a
        ToUnicode map up by CID instead of by code, so one would break their
        text extraction."""
        coll = self.collection
        base = Name(self.choice.base_font).serialize()
        type0: dict[str, object] = {
            "/Type": "/Font",
            "/Subtype": "/Type0",
            "/BaseFont": base,
            "/Encoding": "/" + coll.cmap,
        }
        cid: dict[str, object] = {
            "/Type": "/Font",
            "/Subtype": "/CIDFontType2",
            "/BaseFont": base,
            "/CIDSystemInfo": (
                f"<< /Registry (Adobe) /Ordering ({coll.ordering}) /Supplement {coll.supplement} >>"
            ),
            "/DW": CID_DEFAULT_WIDTH,
        }
        desc = self.descriptor(base, symbolic=True)
        desc.pop("/MissingWidth", None)
        return type0, cid, desc


def _pdf_text_string(text: str) -> str:
    """A PDF text string (UTF-16BE with byte order mark, hexadecimal; PDF 32000-1 7.9.2.2)."""
    return "<FEFF" + _utf16_hex(text) + ">"


class _AwFragment(Fragment):
    """A fragment drawn with an :class:`AwFont`: pre-base vowel signs (Indic scripts, Myanmar) are
    drawn before their consonants (``complex_text.prebase_segments``), each reordered syllable in a
    ``/Span`` marked-content sequence whose ``/ActualText`` is its logical text (PDF 32000-1 14.9.4),
    so text extraction keeps the stored order.  Widths do not depend on the order."""

    def render_pdf_text_ttf(self, frag_ws: float, word_spacing: float) -> str:
        text = self.string
        if not complex_text.has_prebase(text):
            return super().render_pdf_text_ttf(frag_ws, word_spacing)
        segments = complex_text.prebase_segments(text)
        if all(logical is None for _, logical in segments):
            return super().render_pdf_text_ttf(frag_ws, word_spacing)
        ops = []
        for drawn, logical in segments:
            op = Fragment(list(drawn), self.graphics_state, self.k).render_pdf_text_ttf(frag_ws, word_spacing)
            if logical is not None:
                op = f"/Span << /ActualText {_pdf_text_string(logical)} >> BDC {op} EMC"
            ops.append(op)
        return " ".join(ops)


class _CidFragment(Fragment):
    """A fragment drawn with an :class:`AwCidFont` (TJ with per-glyph advances)."""

    def render_pdf_text_ttf(self, frag_ws: float, word_spacing: float) -> str:
        font = self.font
        if isinstance(font, AwCidFont):
            return font.tj_array(self.string)
        return super().render_pdf_text_ttf(frag_ws, word_spacing)


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------


class _RawDictObject(PDFObject):
    """A PDF dictionary object whose entries are built at serialisation time
    (once the referenced objects have their ids)."""

    def __init__(self, build: Callable[[], dict[str, object]]) -> None:
        super().__init__()
        self._build = build

    def _build_obj_dict(self, security_handler: Any = None) -> dict[str, object]:
        return self._build()


class AwOutputProducer(OutputProducer):
    """fpdf2's producer, writing :class:`AwFont` resources as non-embedded fonts."""

    def _add_fonts(self, *args: Any, **kwargs: Any) -> dict[int, Any]:
        registry = self.fpdf.fonts
        saved = list(registry.items())
        ours = [font for _key, font in saved if isinstance(font, AwFont)]
        if ours:
            registry.clear()
            registry.update((k, f) for k, f in saved if not isinstance(f, AwFont))
        try:
            objs = super()._add_fonts(*args, **kwargs)
        finally:
            if ours:
                registry.clear()
                registry.update(saved)
        for font in sorted(ours, key=lambda f: f.i):
            objs[font.i] = self._add_aw_font(font)
        return objs

    def _add_aw_font(self, font: AwFont) -> PDFObject:
        if isinstance(font, AwCidFont):
            return self._add_cid_font(font)
        font_dict, desc_dict, cmap = font.pdf_dicts()
        desc_obj = _RawDictObject(lambda: desc_dict)
        self._add_pdf_obj(desc_obj, "fonts")
        to_unicode = PDFContentStream(contents=cmap, compress=self.fpdf.compress)
        self._add_pdf_obj(to_unicode, "fonts")

        def build() -> dict[str, object]:
            d = dict(font_dict)
            d["/FontDescriptor"] = desc_obj.ref
            d["/ToUnicode"] = to_unicode.ref
            return d

        font_obj = _RawDictObject(build)
        self._add_pdf_obj(font_obj, "fonts")
        return font_obj

    def _add_cid_font(self, font: "AwCidFont") -> PDFObject:
        type0_dict, cid_dict, desc_dict = font.cid_dicts()
        desc_obj = _RawDictObject(lambda: desc_dict)
        self._add_pdf_obj(desc_obj, "fonts")
        cid_obj = _RawDictObject(lambda: {**cid_dict, "/FontDescriptor": desc_obj.ref})
        self._add_pdf_obj(cid_obj, "fonts")
        font_obj = _RawDictObject(lambda: {**type0_dict, "/DescendantFonts": f"[{cid_obj.ref}]"})
        self._add_pdf_obj(font_obj, "fonts")
        return font_obj


# ---------------------------------------------------------------------------
# FPDF subclass
# ---------------------------------------------------------------------------


def _latin1_text(text: str, symbolic: bool) -> str:
    from aspose.words_foss.pdf_writer.text import latin1_text

    return latin1_text(text, symbolic=symbolic)


@dataclass
class _LinePart:
    """Content drawn for one piece of a text line: ``contents[start:end]`` of
    the page, as fpdf2 wrote it (*raw*), with the baseline fpdf2 gave it (mm)."""

    start: int
    end: int
    raw: bytes
    baseline: float
    visible: bool  # not only blanks: sets the line's baseline
    target: Optional[float] = None  # the baseline its line box asks for (``aw_set_line_box``); None: *baseline*


@dataclass
class _SharedLine:
    """The text line being drawn in a :meth:`AwFPDF.aw_shared_baseline` scope."""

    page: int
    y: float  # line top (fpdf2's cell top), mm
    baseline: Optional[float] = None  # the common baseline (mm); None: only blanks so far
    parts: list[_LinePart] = field(default_factory=list)
    h: float = 0.0  # the cell height fpdf2 advances by (mm)
    height: Optional[float] = None  # Word's height of the line (``aw_set_line_box``); None: *h*
    resized: bool = False  # the cursor has been moved by ``height - h``


class _BaselineScope:
    """One open :meth:`AwFPDF.aw_shared_baseline` scope (scopes nest: a page
    break inside a paragraph draws the footer / header paragraphs)."""

    def __init__(self) -> None:
        self.line: Optional[_SharedLine] = None


class AwFPDF(FPDF):
    """FPDF that can draw with installed (non-embedded) fonts.

    * ``_parse_chars``: text drawn with an installed font is split into
      fragments by the font resource that draws each character - the run's
      face, its further resources (more than 255 codes), the face the
      per-character fallback chain picks (``font_fallback``), CJK
      :class:`AwCidFont` resources.  Widths follow the drawing font, so
      measuring and line breaking see the fallback glyphs too.
    * ``aw_hints``: the run's East Asian / complex-script font and language
      (set by ``font.apply_run_font``), used by the fallback chain.
    * ``normalize_text``: text drawn with a core font is transliterated to
      latin-1 (the core fonts' only charset) instead of raising; Word's
      symbol-font codes (U+F0xx) become core Symbol / ZapfDingbats codes.
    * ``output``: writes :class:`AwFont` resources (:class:`AwOutputProducer`).
    * ``aw_shared_baseline``: the pieces of a line share one baseline
      (``_render_styled_text_line``); ``_do_underline`` / ``_do_strikethrough``
      use the run's size for small caps (``aw_set_decoration_size``).
    * ``aw_bidi_lines``: lines fpdf2 breaks itself (``multi_cell``) are drawn
      in visual order (``complex_text``); :class:`_AwFragment` draws pre-base
      vowel signs before their consonants, with ``/ActualText``.
    """

    def __init__(self, *args: Any, font_context: Optional[FontContext] = None, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._aw_ctx = font_context or FontContext()
        self.aw_hints: ScriptHints = NO_HINTS
        self._aw_fallbacks = _FallbackCache()
        self._aw_baseline_scopes: list[_BaselineScope] = []
        self._aw_out_log: Optional[list[tuple[int, int, int, float]]] = None
        self._aw_decoration_size_pt: Optional[float] = None
        self._aw_line_box: Optional[tuple[float, float]] = None  # see ``aw_set_line_box``
        # Direction of the paragraph whose lines fpdf2 breaks itself (multi_cell: table cells,
        # headings): its lines are put in visual order when drawn; None: drawn as given.
        self._aw_bidi_rtl: Optional[bool] = None

    def aw_set_script_hints(self, hints: ScriptHints) -> None:
        self.aw_hints = NO_HINTS if hints == NO_HINTS else hints

    # -- one baseline per text line -------------------------------------
    #
    # Word puts all text of a line on one baseline, set by the line's largest
    # ascent; super/subscript are offsets from it.  fpdf2 does so only within
    # one ``write`` / ``cell`` call (``y + h/2 + 0.3 * max font size``), but a
    # paragraph is drawn piece by piece (one call per run or small-caps part),
    # so each piece got the baseline of its own size and smaller text sat
    # higher.  In a scope, the pieces drawn on the same line (page, cell top)
    # are moved down to the lowest of their fpdf2 baselines - the one of the
    # tallest text.  Blanks follow the line but do not lower it: in Word's
    # output a larger space between smaller words keeps the words' line
    # (ideal PDFs: AllStyles2013 "Comment Reference", 8 pt words around an
    # 11 pt space, has the 8 pt line pitch).  A piece is moved by wrapping its
    # finished content in a translation (``q 1 0 0 1 0 dy cm .. Q``: text,
    # underline, strike line and highlight move together); when a later piece
    # is taller, the earlier pieces of the line are re-wrapped.  A lone piece
    # is never touched, unless its line box says otherwise.
    #
    # Line boxes (``aw_set_line_box``): Word's line is as high as its tallest
    # text needs under the paragraph's line spacing - the single line height
    # of each run's font at its size, the largest on the line, times the
    # "multiple" (at least the "at least" value; "exactly" fixes it) - while
    # fpdf2 advances every line by the paragraph's one cell height.  A piece
    # drawn with a line box names the height its text needs and where Word
    # puts its baseline below the line top (``ParagraphRenderer.line_box_mm``:
    # top + the font's ascent for single / multiple spacing, ideal PDFs:
    # TestPrivateFile "Executive Summary" 94.49 + Calibri Light 16 pt's
    # 15.23 = 109.72; fpdf2 centres the text in its cell, ``y + h/2 + 0.3 *
    # size``, 0.2-0.7 pt higher); the line's height is the largest of its
    # text pieces', its baseline the lowest (largest ascent), and the cursor
    # moves by the difference to the cell height when the next line starts
    # right below it or the scope ends.  Text drawn without a line box keeps
    # fpdf2's cell.

    @contextmanager
    def aw_shared_baseline(self) -> Iterator[None]:
        """Draw the text lines of one paragraph with a common baseline per line."""
        self._aw_baseline_scopes.append(_BaselineScope())
        saved_box = self._aw_line_box
        try:
            yield
            self._aw_resize_line()
        finally:
            self._aw_baseline_scopes.pop()
            self._aw_line_box = saved_box

    def aw_set_line_box(self, box: Optional[tuple[float, float]]) -> None:
        """The (height, baseline below the line top) in mm the text drawn next
        needs on its line (see "Line boxes" above); ``None``: fpdf2's cell."""
        self._aw_line_box = box

    def _aw_resize_line(self) -> None:
        """Give the scope's current line its height: when the cursor is right
        below it (fpdf2's cell height), move the cursor by what the line's
        text needs more (or less)."""
        line = self._aw_baseline_scopes[-1].line
        if line is None or line.resized or line.height is None or line.page != self.page:
            return
        extra = line.height - line.h
        if abs(extra) > FIT_EPS_MM and abs(self.y - (line.y + line.h)) <= FIT_EPS_MM:
            self.y += extra
            line.resized = True

    @contextmanager
    def aw_line_content(self, baseline: float) -> Iterator[None]:
        """Content drawn inside (a highlight box) belongs to the text line at
        the cursor, placed for *baseline* (mm): it moves with that line's text."""
        page, y = self.page, self.y
        start = len(self.pages[page].contents) if page else 0
        yield
        contents = self.pages[page].contents if page else b""
        end = len(contents)
        if end > start and contents[end - 1] == 0x0A:  # the newline ``_out`` appends stays outside
            end -= 1
        if self._aw_baseline_scopes and self.page == page and end > start:
            self._aw_join_line(page, y, start, end, baseline, visible=False)

    def _out(self, s: str | bytes) -> None:
        if self._aw_out_log is None:
            super()._out(s)
            return
        page = self.page
        start = len(self.pages[page].contents) if page else 0
        super()._out(s)
        # Without the newline ``_out`` appends.
        self._aw_out_log.append((page, start, len(self.pages[page].contents) - 1, self.y))

    # -- bidirectional lines of fpdf2's own line breaking ----------------------

    @contextmanager
    def aw_bidi_lines(self, rtl: Optional[bool]) -> Iterator[None]:
        """The lines drawn inside (``multi_cell``, which breaks them itself in logical order) belong to a
        paragraph of direction *rtl* and are put in visual order (``_aw_visual_line``); ``None``: the
        text is drawn as given (the run renderer's lines are in visual order already)."""
        saved, self._aw_bidi_rtl = self._aw_bidi_rtl, rtl
        try:
            yield
        finally:
            self._aw_bidi_rtl = saved

    def _aw_visual_line(self, text_line: Any, rtl: bool) -> Any:
        """*text_line* (logical order) with its fragments in visual order: the line's characters get
        their embedding levels (``complex_text.paragraph_levels``, here from the line alone - fpdf2
        hands over one line at a time), L1, then L2 on the same-level pieces; right-to-left pieces
        are drawn reversed with mirrored characters (``complex_text.rtl_drawing_text``)."""
        frags = list(text_line.fragments)
        text = "".join(frag.string for frag in frags)
        if not complex_text.needs_bidi(text, rtl):
            return text_line
        base = 1 if rtl else 0
        levels = complex_text.line_levels(complex_text.paragraph_levels([(text, 0)], rtl), text, base)
        bounds = []  # (start, end, fragment) of every fragment
        pos = 0
        for frag in frags:
            bounds.append((pos, pos + len(frag.string), frag))
            pos += len(frag.string)
        ordered = []
        for start, end, level in complex_text.visual_pieces(text, levels):
            parts = [
                frag.clone(characters=list(text[max(start, a):min(end, b)]), link=frag.link)
                for a, b, frag in bounds
                if a < end and b > start
            ]
            if level % 2:
                parts = parts[::-1]
                for part in parts:
                    part.characters = list(complex_text.rtl_drawing_text(part.string))
            ordered.extend(parts)
        return text_line._replace(fragments=tuple(ordered))

    def _render_styled_text_line(  # type: ignore[override]
        self, text_line: Any, h: Optional[float] = None, *args: Any, **kwargs: Any
    ) -> bool:
        if self._aw_bidi_rtl is not None and text_line.fragments:
            text_line = self._aw_visual_line(text_line, self._aw_bidi_rtl)
        if not self._aw_baseline_scopes or not text_line.fragments:
            return super()._render_styled_text_line(text_line, h, *args, **kwargs)
        # (read first: a page break inside draws headers with their own boxes)
        box = self._aw_line_box
        self._aw_resize_line()  # this text may start the line below a resized one
        outer, self._aw_out_log = self._aw_out_log, []
        try:
            result = super()._render_styled_text_line(text_line, h, *args, **kwargs)
            written = self._aw_out_log
        finally:
            self._aw_out_log = outer
        if written:
            # fpdf2 writes the line's text (and its underlines) with one final
            # ``_out``; anything before it is a page break (header, footer)
            # or a font selection that must stay outside the translation.
            page, start, end, y = written[-1]
            max_size = max(frag.font_size for frag in text_line.fragments)
            cell_h = h if h is not None else max_size  # fpdf2's default
            visible = any(not ch.isspace() for frag in text_line.fragments for ch in frag.characters)
            baseline = y + 0.5 * cell_h + FPDF_BASELINE_FONT_RATIO * max_size  # where fpdf2 put it
            target = None if box is None else y + box[1]
            self._aw_join_line(
                page, y, start, end, baseline, visible, target, cell_h, box[0] if box else cell_h,
            )
        return result

    def _aw_join_line(
        self, page: int, y: float, start: int, end: int, baseline: float, visible: bool,
        target: Optional[float] = None, cell_h: float = 0.0, height: Optional[float] = None,
    ) -> None:
        """Add ``contents[start:end]`` of *page*, drawn on the line at *y* with
        *baseline*, to the current scope's line and place it on the line's
        baseline; *visible* content (not only blanks) can lower that baseline
        (to its *target* when its line box gives one) and sets the line's
        *height* (fpdf2 advances by *cell_h*)."""
        scope = self._aw_baseline_scopes[-1]
        line = scope.line
        if line is None or line.page != page or abs(line.y - y) > FIT_EPS_MM:
            line = scope.line = _SharedLine(page, y)
        part = _LinePart(start, end, bytes(self.pages[page].contents[start:end]), baseline, visible, target)
        line.parts.append(part)
        line.h = max(line.h, cell_h)
        if visible and height is not None:
            line.height = height if line.height is None else max(line.height, height)
        wanted = baseline if target is None else target
        if visible and (line.baseline is None or wanted > line.baseline + FIT_EPS_MM):
            line.baseline = wanted  # taller text: the line's baseline goes down
            for earlier in line.parts[:-1]:
                self._aw_place(line, earlier)
        self._aw_place(line, part)

    def _aw_place(self, line: _SharedLine, part: _LinePart) -> None:
        """Rewrite *part* moved from its own baseline to the line's."""
        if line.baseline is None:  # only blanks so far: they stay until text comes
            return
        shift = line.baseline - part.baseline  # up (< 0) for a taller blank or a line box above fpdf2's cell
        new = part.raw
        if abs(shift) > FIT_EPS_MM:
            new = b"q 1 0 0 1 0 %.2f cm %s Q" % (-shift * self.k, part.raw)
        contents = self.pages[line.page].contents
        if not isinstance(contents, bytearray):
            contents = self.pages[line.page].contents = bytearray(contents)
        old_end = part.end
        if bytes(contents[part.start:old_end]) == new:
            return
        contents[part.start:old_end] = new
        grown = len(new) - (old_end - part.start)
        part.end += grown
        for later in line.parts:  # parts written after it (other content may lie between)
            if later is not part and later.start >= old_end:
                later.start += grown
                later.end += grown

    # -- underline / strike line of small caps ----------------------------

    def aw_set_decoration_size(self, size_pt: Optional[float]) -> None:
        """Size (pt) the underline and strike line of the following text are
        drawn for, ``None``: the drawn size.  Small caps draw their lowercase
        letters smaller, but they stay one run of the run's size: Word draws
        one continuous line under / through all of it, at the run's size."""
        self._aw_decoration_size_pt = size_pt

    def _aw_decoration(self, draw: Callable[..., str], *args: Any) -> str:
        size = self._aw_decoration_size_pt
        if size is None:
            return draw(*args)
        drawn, self.font_size_pt = self.font_size_pt, size
        try:
            return draw(*args)
        finally:
            self.font_size_pt = drawn

    def _do_underline(self, x: float, y: float, w: float, font: Any = None) -> str:  # type: ignore[override]
        return self._aw_decoration(super()._do_underline, x, y, w, font)

    def _do_strikethrough(self, x: float, y: float, w: float, font: Any = None) -> str:  # type: ignore[override]
        return self._aw_decoration(super()._do_strikethrough, x, y, w, font)

    def set_font(self, family: Optional[str] = None, style: str = "", size: float = 0) -> None:  # type: ignore[override]
        """fpdf2's ``set_font``; a core font it adds is numbered with ``len(fonts) + 1``, which can repeat the
        number of one of our fonts (see :func:`next_font_id`) - renumber it so every font has its own ``/F<i>``."""
        before = set(self.fonts)
        super().set_font(family, style, size)
        for key in set(self.fonts) - before:
            font = self.fonts[key]
            if any(other is not font and getattr(other, "i", None) == font.i for other in self.fonts.values()):
                font.i = max(getattr(other, "i", 0) for other in self.fonts.values()) + 1

    def _aw_primary(self) -> Optional[AwFont]:
        """Root resource of the font selected with ``set_font`` (fpdf2 leaves
        ``current_font`` on the last drawn fragment's font); ``None`` for a
        core font."""
        font = self.fonts.get((self.font_family or "") + (self.font_style or ""))
        if not isinstance(font, AwFont) or isinstance(font, AwCidFont):
            font = self.current_font
            if not isinstance(font, AwFont) or isinstance(font, AwCidFont):
                return None
        root = self.fonts.get(font.root_key)
        return root if isinstance(root, AwFont) else font

    _VPOS_SCALE = {CharVPos.SUB: "sub_scale", CharVPos.SUP: "sup_scale", CharVPos.NOM: "nom_scale",
                   CharVPos.DENOM: "denom_scale"}

    def _aw_split_root(self, text: str, markdown: bool) -> Optional[AwFont]:
        """Root resource :meth:`_parse_chars` splits *text* by; ``None`` when fpdf2 parses it itself."""
        if (markdown or self.text_shaping or self._fallback_font_ids
                or (self.str_alias_nb_pages and self.str_alias_nb_pages in text)):
            return None
        return self._aw_primary()

    def get_string_width(self, s: str, normalized: bool = False, markdown: bool = False) -> float:  # type: ignore[override]
        """fpdf2's width; a string whose characters all sit in the root resource is measured without fragments."""
        root = self._aw_split_root(s, markdown) if s and self.font_family else None
        if root is None or not (normalized or self.is_ttf_font) or not root.own_chars.issuperset(s):
            return super().get_string_width(s, normalized, markdown)
        # why: the one fragment _parse_chars would give, measured as Fragment.get_width does
        size = self.font_size_pt
        scale = self._VPOS_SCALE.get(self.char_vpos)
        if scale is not None:
            size *= getattr(self, scale)
        w = root.glyphs.text_width(s) * size * 0.001
        char_spacing = self.char_spacing
        if self.font_stretching != 100:
            w *= self.font_stretching * 0.01
            char_spacing *= self.font_stretching * 0.01
        if self.char_spacing != 0:
            w += char_spacing * len(s)
        return w / self.k

    def _parse_chars(  # type: ignore[override]
        self,
        text: str,
        markdown: bool,
        *,
        _initial_emphasis: Optional[tuple[bool, bool, bool, bool]] = None,
    ) -> Iterator[Fragment]:
        """Split *text* into fragments by :class:`AwFont` resource (fpdf2
        only splits plain text by font when its own fallback fonts are set).
        Anything else is fpdf2's own parsing."""
        root = self._aw_split_root(text, markdown)
        if root is None:
            yield from super()._parse_chars(text, markdown, _initial_emphasis=_initial_emphasis)
            return
        own = root.own_chars
        if text and own.issuperset(text):  # why: one fragment in the root resource, as the loop below gives
            yield self._resource_fragment(list(text), root.fontkey)
            return
        current: Optional[str] = None
        chars: list[str] = []
        context: Optional[str] = None
        context_done = False
        glyph = root.glyphs.glyph
        for ch in text:
            cp = ord(ch)
            if cp == 10 and current is not None:
                key = current
            elif cp < 0x20 or (cp < 0x0590 and glyph(cp)[2]):
                key = self._aw_simple_key(root, cp)
                if key == root.fontkey and (cp in root.code_of or cp == 10):
                    own.add(ch)
            else:
                if not context_done:
                    context, context_done = font_fallback.text_ordering(text), True
                key = self._aw_fallback_key(root, cp, context)
            if key != current and chars:
                yield self._resource_fragment(chars, current)  # type: ignore[arg-type]
                chars = []
            current = key
            chars.append(ch)
        if chars:
            yield self._resource_fragment(chars, current)  # type: ignore[arg-type]

    # -- resources -----------------------------------------------------------

    def _aw_simple_key(self, root: AwFont, cp: int) -> str:
        """Key of the resource of *root*'s face that holds *cp*."""
        if cp in root.code_of or cp == 10 or root.allocate(cp) is not None:
            return root.fontkey
        return root.overflow_key(self, cp) or root.fontkey

    def _aw_fallback_key(self, root: AwFont, cp: int, context: Optional[str]) -> str:
        """Key of the resource that draws *cp* (per-character fallback)."""
        choice = root.choice
        hints = self.aw_hints
        cache = self._aw_fallbacks
        cache_key = (choice.face.key, choice.bold, choice.italic, choice.requested, hints, cp, context)
        fb = cache.get(cache_key)
        if fb is None:
            ordering = font_fallback.cid_ordering(cp, hints, None, context) if is_cid_char(cp) else None
            fb = font_fallback.resolve(
                cache.index, choice, cp, hints, lambda c: root.glyphs.glyph(c)[2], ordering
            )
            if fb.script in CJK_SCRIPTS:
                ordering = font_fallback.cid_ordering(cp, hints, fb.face, context)
                fb = replace(fb, pdf_name=font_fallback.cjk_pdf_name(cache.index, cp, hints, fb.face, ordering))
            cache[cache_key] = fb
        ctx = self._aw_ctx
        face = fb.face
        if face is not None:
            if fb.script in COMPLEX_SCRIPTS:
                ctx.complex_script(fb.script)
            if fb.slot_missing and (
                fb.script in COMPLEX_SCRIPTS or font_fallback.ordering_of_name(fb.slot_missing)
            ):
                ctx.slot_font_missing(fb.slot_missing, face.typo_family or face.family)
        if is_cid_char(cp) and (face is None or font_fallback.is_cjk_face(face)):
            ordering = font_fallback.cid_ordering(cp, hints, face, context)
            key = self._aw_cid_key(root, face, ordering, fb.pdf_name)
            if key is not None:
                if face is None:
                    ctx.missing_cjk(fb.script, cp, self.fonts[key].choice.family_name, ordering)
                return key
        # The run's own face under the run's own name: the run's resource. Otherwise a resource of the face
        # found, named after the run's font for the character's slot (fb.pdf_name; the face's own name when the
        # run has none) - one resource per (PDF name, face, style). No face has the character: it stays in the
        # run's face (by glyph name, its missing width), still under the slot's name.
        own_name = not fb.pdf_name or normalized_font_name(fb.pdf_name) == normalized_font_name(choice.pdf_family_name)
        if face is None:
            face = choice.face
        if face == choice.face and own_name:
            return self._aw_simple_key(root, cp)
        face_root = self._aw_face_root(face, choice.bold, choice.italic, fb.pdf_name)
        return self._aw_simple_key(face_root or root, cp)

    def _aw_unique_key(self, family: str, style: str, face: FaceInfo, cls: type) -> tuple[str, Optional[AwFont]]:
        """``(key, existing font)`` for a resource of *face*: the family key,
        or a per-file one when that key belongs to another face."""
        key = family + style
        font = self.fonts.get(key)
        if font is None or (type(font) is cls and font.choice.face == face):
            return key, font
        stem = "".join(ch if ch.isalnum() else "-" for ch in os.path.basename(face.path).lower())
        key = f"{family}~{stem}-{face.index}" + style
        font = self.fonts.get(key)
        return key, font if isinstance(font, AwFont) else None

    def _aw_face_root(self, face: FaceInfo, bold: bool, italic: bool, pdf_name: str = "") -> Optional[AwFont]:
        """Root resource of a fallback face named *pdf_name* in the PDF (the
        face's own name when empty), registered on first use."""
        choice = face_choice(face, bold, italic, pdf_name=pdf_name)
        key, font = self._aw_unique_key(choice.fpdf_family, choice.style, face, AwFont)
        if font is not None:
            root = self.fonts.get(font.root_key)
            return root if isinstance(root, AwFont) else font
        glyphs = _face_glyphs(choice)
        if glyphs is None:
            return None
        self._aw_ctx.note_choice(choice)
        font = AwFont(next_font_id(self), key, choice, glyphs, self._aw_ctx)
        self.fonts[key] = font
        return font

    def _aw_cid_key(
        self, root: AwFont, face: Optional[FaceInfo], ordering: str, pdf_name: str
    ) -> Optional[str]:
        """Key of the CID font of *face* for *ordering*, named *pdf_name*
        (``font_fallback.cjk_pdf_name``).  *face* ``None``: no installed CJK
        font has the character - a font that is only named."""
        bold, italic = root.choice.bold, root.choice.italic
        if face is None:
            generic = root.choice.face.generic or "sans"
            face = _virtual_faces(pdf_name, generic)
            choice = face_choice(face, bold, italic, reason="not installed")
            glyphs: Optional[_FaceGlyphs] = _VIRTUAL_GLYPHS
        else:
            choice = face_choice(face, bold, italic, pdf_name=pdf_name)
            glyphs = _face_glyphs(choice)
            if glyphs is None:
                return None
        family = choice.fpdf_family + "~cid-" + ordering.lower()
        key, font = self._aw_unique_key(family, choice.style, face, AwCidFont)
        if font is None:
            if choice.reason != "not installed":  # (a missing CJK font is warned by the caller)
                self._aw_ctx.note_choice(choice)
            font = AwCidFont(
                next_font_id(self), key, choice, glyphs, self._aw_ctx,  # type: ignore[arg-type]
                font_fallback.COLLECTIONS[ordering],
            )
            self.fonts[key] = font
        return key

    def _resource_fragment(self, chars: list[str], key: str) -> Fragment:
        gstate = self._get_current_graphics_state()
        font = self.fonts[key]
        if font is not gstate.current_font and isinstance(font, AwFont):
            gstate.font_family = font.fpdf_family
            gstate.font_style = font.choice.style
            gstate.current_font = font
        if isinstance(font, AwCidFont):
            return _CidFragment(chars, gstate, self.k)
        if isinstance(font, AwFont):
            return _AwFragment(chars, gstate, self.k)
        return Fragment(chars, gstate, self.k)

    def get_fallback_font(self, char: str, style: str = "") -> Optional[str]:
        font = self.current_font
        if isinstance(font, AwFont):
            key = font.overflow_key(self, ord(char))
            if key is not None:
                return key
        return super().get_fallback_font(char, style)

    def normalize_text(self, text: str) -> str:
        if not self.is_ttf_font and self.current_font is not None:
            family = self.font_family
            symbolic = family in ("symbol", "zapfdingbats")
            if symbolic:
                text = _core_symbol_text(text, family, self._aw_ctx)
            text = _latin1_text(text, symbolic=symbolic)
        return super().normalize_text(text)

    def output(self, *args: Any, **kwargs: Any) -> Any:  # type: ignore[override]
        kwargs.setdefault("output_producer_class", AwOutputProducer)
        return super().output(*args, **kwargs)


class _FallbackCache(dict):
    """(face key, style, requested font, hints, code point, text collection)
    -> :class:`font_fallback.Fallback` for one PDF write (the font index of
    the write; shared, not copied, by fpdf2's recorder)."""

    def __init__(self) -> None:
        super().__init__()
        self._index: Any = None

    def __deepcopy__(self, memo: dict) -> "_FallbackCache":
        return self

    @property
    def index(self) -> Any:
        if self._index is None:
            self._index = font_index()
        return self._index


_VIRTUAL_GLYPHS = _FaceGlyphs(_VirtualCjkMetrics())  # type: ignore[arg-type]
_VIRTUAL_FACES: dict[tuple[str, str], FaceInfo] = {}


def _virtual_faces(name: str, generic: str) -> FaceInfo:
    face = _VIRTUAL_FACES.get((name, generic))
    if face is None:
        face = _VIRTUAL_FACES[(name, generic)] = _virtual_face(name, generic)
    return face


def _core_symbol_text(text: str, family: str, ctx: FontContext) -> str:
    from aspose.words_foss.pdf_writer.text import core_symbol_text

    mapped, unmapped = core_symbol_text(text, family)
    for cp in unmapped:
        ctx.warn(
            f"Symbol-font character U+{cp:04X} has no equivalent in the PDF core font "
            f"'{'ZapfDingbats' if family == 'zapfdingbats' else 'Symbol'}'; it is drawn as '?'."
        )
    return mapped


def set_script_hints(
    pdf: Any, far_east: str = "", far_east_lang: int = 0, bidi: str = "", name: str = ""
) -> None:
    """Set the run's font slots (East Asian / complex-script / ascii font) and
    East Asian language for the fallback chain (no-op on a plain FPDF)."""
    setter = getattr(pdf, "aw_set_script_hints", None)
    if setter is not None:
        setter(ScriptHints(far_east or "", int(far_east_lang or 0), bidi or "", name or ""))


def shared_baseline(pdf: Any) -> ContextManager[None]:
    """:meth:`AwFPDF.aw_shared_baseline` (no-op on a plain FPDF)."""
    scope = getattr(pdf, "aw_shared_baseline", None)
    return scope() if scope is not None else nullcontext()


def bidi_lines(pdf: Any, rtl: Optional[bool]) -> ContextManager[None]:
    """:meth:`AwFPDF.aw_bidi_lines` (no-op on a plain FPDF)."""
    scope = getattr(pdf, "aw_bidi_lines", None)
    return scope(rtl) if scope is not None else nullcontext()


def line_content(pdf: Any, baseline: float) -> ContextManager[None]:
    """:meth:`AwFPDF.aw_line_content` (no-op on a plain FPDF)."""
    content = getattr(pdf, "aw_line_content", None)
    return content(baseline) if content is not None else nullcontext()


def set_decoration_size(pdf: Any, size_pt: Optional[float]) -> None:
    """:meth:`AwFPDF.aw_set_decoration_size` (no-op on a plain FPDF)."""
    setter = getattr(pdf, "aw_set_decoration_size", None)
    if setter is not None:
        setter(size_pt)


def set_line_box(pdf: Any, box: Optional[tuple[float, float]]) -> None:
    """:meth:`AwFPDF.aw_set_line_box` (no-op on a plain FPDF)."""
    setter = getattr(pdf, "aw_set_line_box", None)
    if setter is not None:
        setter(box)


def font_context(pdf: Any) -> Optional[FontContext]:
    """The :class:`FontContext` of *pdf* (an :class:`AwFPDF` or a recorder of
    one), ``None`` for a plain FPDF (core fonts only)."""
    ctx = getattr(pdf, "_aw_ctx", None)
    return ctx if isinstance(ctx, FontContext) else None


def next_font_id(pdf: Any) -> int:
    """A font number not used yet in *pdf*: fpdf2 names the page resource ``/F<i>`` after it, so two fonts with
    the same number would share one resource name and a viewer would draw one with the other's dictionary.
    ``len(pdf.fonts) + 1`` is not enough once fonts are added in several places (resources split by code range,
    CID fonts, one face standing in for several requested fonts)."""
    return max((getattr(f, "i", 0) for f in pdf.fonts.values()), default=0) + 1


def register_font(pdf: Any, choice: FontChoice) -> Optional[str]:
    """Make *choice* available to ``pdf.set_font``; returns its fpdf2 family
    (the style letters are ``choice.style``), or ``None`` when *pdf* cannot
    draw installed fonts."""
    ctx = font_context(pdf)
    if ctx is None:
        return None
    family = choice.fpdf_family
    key = family + choice.style
    font = pdf.fonts.get(key)
    if font is None:
        glyphs = _face_glyphs(choice)
        if glyphs is None:
            return None
        ctx.note_choice(choice)
        pdf.fonts[key] = AwFont(next_font_id(pdf), key, choice, glyphs, ctx)
    elif not isinstance(font, AwFont):
        return None
    return family


_GLYPHS: dict[tuple[str, int, Optional[int]], _FaceGlyphs] = {}


def _face_glyphs(choice: FontChoice) -> Optional[_FaceGlyphs]:
    # A variable face is measured at the requested style's weight (regular / bold instance).
    weight = choice.face.instance_weight(choice.bold)
    key = (choice.face.path, choice.face.index, weight)
    glyphs = _GLYPHS.get(key)
    if glyphs is None:
        try:
            glyphs = _FaceGlyphs(choice.face.metrics(weight))
        except Exception as exc:  # noqa: BLE001 - unreadable font file: core fonts
            _log.warning("Font file %s could not be read: %s", choice.face.path, exc)
            return None
        _GLYPHS[key] = glyphs
    return glyphs

"""Font discovery, index and selection for the PDF writer (EMBED_NONE mode).

Fonts come only from the machine: the system font folders of Windows, Linux
and macOS plus the folders listed in the environment variable
``AW_FONTS_FOLDERS`` (``os.pathsep``-separated).  Every TrueType / OpenType
face found there is described once - names, style, ``fsType``, PANOSE class,
vertical metrics, character coverage - and the descriptions are cached on
disk (``~/.cache/aw_foss_fonts``, or the temp folder), keyed by file path,
mtime and size, so later runs only re-read changed files.  Advance widths are
read lazily, when a face is actually used.

:func:`select_font` maps a run's font (name + bold/italic) to an installed
face: the exact family, then the substitution table (metric-compatible
clones first: Calibri -> Carlito, Arial -> Liberation Sans, ...), then a
font of the same generic class (sans / serif / mono, by name), then any sans
font.  ``None`` means "no font file at all" - the caller keeps the core PDF
fonts.  Symbol fonts (Symbol, Wingdings, ...) always return ``None``: their
private-use codes are drawn with the core Symbol / ZapfDingbats fonts.

Nothing here embeds or copies font data.
"""

from __future__ import annotations

import bisect
import json
import logging
import os
import sys
import tempfile
import threading
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterable, Optional

_log = logging.getLogger(__name__)

FONTS_FOLDERS_ENV = "AW_FONTS_FOLDERS"
_CACHE_VERSION = 4
_FONT_EXTENSIONS = (".ttf", ".otf", ".ttc", ".otc")

# ---------------------------------------------------------------------------
# Font folders
# ---------------------------------------------------------------------------


def system_font_folders() -> list[str]:
    """The usual system / per-user font folders of the current platform."""
    home = Path.home()
    if sys.platform.startswith("win"):
        windir = os.environ.get("WINDIR") or os.environ.get("SystemRoot") or r"C:\Windows"
        folders = [os.path.join(windir, "Fonts")]
        local = os.environ.get("LOCALAPPDATA")
        if local:
            folders.append(os.path.join(local, "Microsoft", "Windows", "Fonts"))
        return folders
    if sys.platform == "darwin":
        return ["/System/Library/Fonts", "/Library/Fonts", str(home / "Library" / "Fonts")]
    return [
        "/usr/share/fonts",
        "/usr/local/share/fonts",
        str(home / ".fonts"),
        str(home / ".local" / "share" / "fonts"),
    ]


_FONT_FOLDERS_CACHE: dict[str, tuple[str, ...]] = {}


def font_folders() -> tuple[str, ...]:
    """System folders plus the ``AW_FONTS_FOLDERS`` ones (user folders first)."""
    env_val = os.environ.get(FONTS_FOLDERS_ENV, "")
    cached = _FONT_FOLDERS_CACHE.get(env_val)
    if cached is not None:
        return cached
    user = [p for p in env_val.split(os.pathsep) if p.strip()]
    seen: set[str] = set()
    out: list[str] = []
    for folder in user + system_font_folders():
        key = os.path.normcase(os.path.abspath(folder))
        if key not in seen:
            seen.add(key)
            out.append(folder)
    res = tuple(out)
    if len(_FONT_FOLDERS_CACHE) >= 8192:
        _FONT_FOLDERS_CACHE.clear()
    _FONT_FOLDERS_CACHE[env_val] = res
    return res


def _font_files(folders: Iterable[str]) -> list[str]:
    files: list[str] = []
    seen: set[str] = set()
    for folder in folders:
        if not os.path.isdir(folder):
            continue
        for root, _dirs, names in os.walk(folder, followlinks=True):
            for name in sorted(names):
                if not name.lower().endswith(_FONT_EXTENSIONS):
                    continue
                path = os.path.join(root, name)
                real = os.path.realpath(path)
                if real in seen:
                    continue
                seen.add(real)
                files.append(path)
    return files


# ---------------------------------------------------------------------------
# Face description (index entry)
# ---------------------------------------------------------------------------

# OpenType OS/2 usWeightClass of the regular and the bold style (400 Normal, 700 Bold): the weight a
# requested style is looked up / a variable font is measured at.
WEIGHT_REGULAR = 400
WEIGHT_BOLD = 700


@dataclass
class FaceInfo:
    """One face of a font file, as stored in the index (no glyph data)."""

    path: str
    index: int  # face number inside a .ttc / .otc collection
    family: str  # name id 1 (legacy family, e.g. "Calibri Light")
    subfamily: str  # name id 2
    typo_family: str  # name id 16, else id 1
    full_name: str  # name id 4
    ps_name: str  # name id 6
    aliases: list[str]  # every family name (ids 1/16, all languages), lower case
    weight: int
    bold: bool
    italic: bool
    fixed_pitch: bool
    generic: str  # "sans" / "serif" / "mono" / "" (unknown)
    fs_type: int
    units_per_em: int
    ascent: int  # hhea
    descent: int  # hhea (negative)
    line_gap: int  # hhea
    typo_ascent: int
    typo_descent: int
    typo_line_gap: int
    win_ascent: int
    win_descent: int
    cap_height: int  # 0 = unknown (estimated when the face is loaded)
    x_height: int
    italic_angle: float
    bbox: list[int]
    avg_width: int
    max_width: int
    underline_position: int
    underline_thickness: int
    strike_position: int
    strike_size: int
    coverage: list[int] = field(default_factory=list)  # flat [start, end, start, end, ...]
    code_pages: int = 0  # OS/2 ulCodePageRange1 (bit 17 Japanese, 18 Simpl. Chinese, ...)
    superscript_size: int = 0  # OS/2 ySuperscriptYSize (0 = not given)
    subscript_size: int = 0  # OS/2 ySubscriptYSize (0 = not given)
    # Variable font: [min, max] of its 'wght' axis (fvar); [] for a static face. The other fields
    # describe the default instance (Noto Sans SC / Hebrew variable: Thin, usWeightClass 100).
    weight_range: list[int] = field(default_factory=list)

    def __deepcopy__(self, memo: dict) -> "FaceInfo":  # immutable once indexed
        return self

    def __hash__(self) -> int:
        return hash((self.path, self.index))

    def __eq__(self, other: object) -> bool:
        return isinstance(other, FaceInfo) and (self.path, self.index) == (other.path, other.index)

    @property
    def key(self) -> tuple[str, int]:
        return self.path, self.index

    def has_char(self, cp: int) -> bool:
        cov = self.coverage
        i = bisect.bisect_right(cov, cp)
        # Inside a range when *cp* falls after a start (odd insertion point)
        # or exactly on an end.
        return (i % 2 == 1) or (i > 0 and cov[i - 1] == cp and i % 2 == 0)

    def line_height_em(self) -> float:
        """Word's "single" line height per em: winAscent + winDescent + hhea lineGap."""
        upm = self.units_per_em or 1000
        asc = self.win_ascent or self.ascent
        desc = self.win_descent or -self.descent
        return (asc + desc + max(0, self.line_gap)) / upm

    def instance_weight(self, bold: bool) -> Optional[int]:
        """Weight a variable face is drawn at for the style (regular 400, bold 700, within its
        axis); ``None`` for a static face."""
        if not self.weight_range:
            return None
        lo, hi = self.weight_range
        return min(max(WEIGHT_BOLD if bold else WEIGHT_REGULAR, lo), hi)

    def nearest_weight(self, target: int) -> int:
        """The weight of this face closest to *target* (any weight of a variable face's axis)."""
        if not self.weight_range:
            return self.weight
        lo, hi = self.weight_range
        return min(max(target, lo), hi)

    def styled_bold(self, bold: bool) -> bool:
        """Whether the face draws the style *bold*: a bold face, or a variable face whose weight
        axis reaches the bold weight."""
        if self.weight_range:
            return self.nearest_weight(WEIGHT_BOLD if bold else WEIGHT_REGULAR) >= WEIGHT_BOLD
        return self.bold

    def metrics(self, weight: Optional[int] = None) -> "FaceMetrics":
        return load_metrics(self, weight)


def _ranges(codepoints: Iterable[int]) -> list[int]:
    out: list[int] = []
    for cp in sorted(set(codepoints)):
        if out and cp == out[-1] + 1:
            out[-1] = cp
        else:
            out.extend((cp, cp))
    return out


def _name(table: Any, name_id: int) -> str:
    try:
        value = table.getDebugName(name_id)
    except Exception:  # noqa: BLE001 - broken name records
        value = None
    return value or ""


def _generic_class(panose: Any, fixed: bool, names: str) -> str:
    if fixed or (panose is not None and getattr(panose, "bProportion", 0) == 9):
        return "mono"
    names = names.lower()
    if "mono" in names or "courier" in names or "console" in names:
        return "mono"
    if panose is not None and getattr(panose, "bFamilyType", 0) == 2:
        serif_style = getattr(panose, "bSerifStyle", 0)
        if serif_style in (11, 12, 13):
            return "sans"
        if 2 <= serif_style <= 10:
            return "serif"
    if "sans" in names or "gothic" in names:
        return "sans"
    if "serif" in names or "roman" in names or "mincho" in names:
        return "serif"
    return ""


def _describe(font: Any, path: str, index: int) -> Optional[FaceInfo]:
    if "cmap" not in font or "head" not in font or "hmtx" not in font:
        return None
    cmap = font.getBestCmap() or {}
    if not cmap:
        return None
    name = font["name"] if "name" in font else None
    family = _name(name, 1) if name else ""
    if not family:
        return None
    typo_family = (_name(name, 16) if name else "") or family
    aliases: set[str] = {family.lower(), typo_family.lower()}
    if name is not None:
        for rec in name.names:
            if rec.nameID in (1, 16):
                try:
                    aliases.add(rec.toUnicode().strip().lower())
                except Exception:  # noqa: BLE001 - undecodable record
                    pass
    head = font["head"]
    hhea = font["hhea"] if "hhea" in font else None
    os2 = font["OS/2"] if "OS/2" in font else None
    post = font["post"] if "post" in font else None
    weight = int(getattr(os2, "usWeightClass", 0) or 0) or (WEIGHT_BOLD if head.macStyle & 1 else WEIGHT_REGULAR)
    weight_range: list[int] = []
    if "fvar" in font:
        for axis in font["fvar"].axes:
            if axis.axisTag == "wght":
                weight_range = [int(axis.minValue), int(axis.maxValue)]
    fs_sel = int(getattr(os2, "fsSelection", 0) or 0)
    bold = bool(fs_sel & 0x20) or bool(head.macStyle & 1) or weight >= 600
    italic = bool(fs_sel & 0x01) or bool(head.macStyle & 2)
    fixed = bool(getattr(post, "isFixedPitch", 0))
    ascent = int(getattr(hhea, "ascent", 0) or 0)
    descent = int(getattr(hhea, "descent", 0) or 0)
    upm = int(head.unitsPerEm or 1000)
    return FaceInfo(
        path=path,
        index=index,
        family=family,
        subfamily=_name(name, 2) if name else "",
        typo_family=typo_family,
        full_name=_name(name, 4) if name else family,
        ps_name=_name(name, 6) if name else "",
        aliases=sorted(a for a in aliases if a),
        weight=weight,
        bold=bold,
        italic=italic,
        fixed_pitch=fixed,
        generic=_generic_class(getattr(os2, "panose", None), fixed, f"{family} {typo_family}"),
        fs_type=int(getattr(os2, "fsType", 0) or 0),
        units_per_em=upm,
        ascent=ascent,
        descent=descent,
        line_gap=int(getattr(hhea, "lineGap", 0) or 0),
        typo_ascent=int(getattr(os2, "sTypoAscender", ascent) or 0),
        typo_descent=int(getattr(os2, "sTypoDescender", descent) or 0),
        typo_line_gap=int(getattr(os2, "sTypoLineGap", 0) or 0),
        win_ascent=int(getattr(os2, "usWinAscent", ascent) or 0),
        win_descent=int(getattr(os2, "usWinDescent", -descent) or 0),
        cap_height=int(getattr(os2, "sCapHeight", 0) or 0) if getattr(os2, "version", 0) >= 2 else 0,
        x_height=int(getattr(os2, "sxHeight", 0) or 0) if getattr(os2, "version", 0) >= 2 else 0,
        italic_angle=float(getattr(post, "italicAngle", 0.0) or 0.0),
        bbox=[int(head.xMin), int(head.yMin), int(head.xMax), int(head.yMax)],
        avg_width=int(getattr(os2, "xAvgCharWidth", 0) or 0),
        max_width=int(getattr(hhea, "advanceWidthMax", 0) or 0),
        # Estimates (-0.1 / 0.05 / 0.25 / 0.05 em) only for fonts without a
        # post / OS/2 table.
        underline_position=int(getattr(post, "underlinePosition", -upm // 10) or 0),
        underline_thickness=int(getattr(post, "underlineThickness", upm // 20) or 0),
        strike_position=int(getattr(os2, "yStrikeoutPosition", upm // 4) or 0),
        strike_size=int(getattr(os2, "yStrikeoutSize", upm // 20) or 0),
        coverage=_ranges(cmap),
        code_pages=int(getattr(os2, "ulCodePageRange1", 0) or 0) if getattr(os2, "version", 0) >= 1 else 0,
        superscript_size=int(getattr(os2, "ySuperscriptYSize", 0) or 0),
        subscript_size=int(getattr(os2, "ySubscriptYSize", 0) or 0),
        weight_range=weight_range,
    )


def _read_file(path: str) -> list[FaceInfo]:
    from fontTools.ttLib import TTCollection, TTFont

    faces: list[FaceInfo] = []
    try:
        if path.lower().endswith((".ttc", ".otc")):
            coll = TTCollection(path, lazy=True)
            fonts = list(coll.fonts)
        else:
            fonts = [TTFont(path, lazy=True)]
    except Exception as exc:  # noqa: BLE001 - unreadable / not a font
        _log.debug("skipping font file %s: %s", path, exc)
        return faces
    for idx, font in enumerate(fonts):
        try:
            face = _describe(font, path, idx)
        except Exception as exc:  # noqa: BLE001 - broken tables
            _log.debug("skipping face %s#%d: %s", path, idx, exc)
            face = None
        finally:
            try:
                font.close()
            except Exception:  # noqa: BLE001
                pass
        if face is not None:
            faces.append(face)
    return faces


# ---------------------------------------------------------------------------
# On-disk cache
# ---------------------------------------------------------------------------


def _cache_file() -> Optional[Path]:
    candidates = []
    xdg = os.environ.get("XDG_CACHE_HOME")
    if xdg:
        candidates.append(Path(xdg) / "aw_foss_fonts")
    try:
        candidates.append(Path.home() / ".cache" / "aw_foss_fonts")
    except RuntimeError:  # no home directory
        pass
    candidates.append(Path(tempfile.gettempdir()) / "aw_foss_fonts")
    for folder in candidates:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            if os.access(folder, os.W_OK):
                return folder / f"index-v{_CACHE_VERSION}.json"
        except OSError:
            continue
    return None


def _load_cache(path: Optional[Path]) -> dict[str, Any]:
    if path is None or not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text("utf-8"))
    except (OSError, ValueError):
        return {}
    if not isinstance(data, dict) or data.get("version") != _CACHE_VERSION:
        return {}
    files = data.get("files")
    return files if isinstance(files, dict) else {}


def _save_cache(path: Optional[Path], files: dict[str, Any]) -> None:
    if path is None:
        return
    try:
        fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=".index-", suffix=".tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump({"version": _CACHE_VERSION, "files": files}, fh)
        os.replace(tmp, path)
    except OSError as exc:
        _log.debug("font index cache not written: %s", exc)


# ---------------------------------------------------------------------------
# Index
# ---------------------------------------------------------------------------


class FontIndex:
    """All faces of the given folders, looked up by family name."""

    def __init__(self, faces: list[FaceInfo]) -> None:
        self.faces = faces
        self._by_name: dict[str, list[FaceInfo]] = {}
        self._by_other: dict[str, list[FaceInfo]] = {}
        for face in faces:
            for alias in face.aliases:
                self._by_name.setdefault(alias, []).append(face)
            for other in (face.full_name, face.ps_name):
                if other:
                    self._by_other.setdefault(_norm(other), []).append(face)
        self._select_cache: dict[tuple[str, bool, bool], Optional[FontChoice]] = {}
        self._char_cache: dict[tuple[int, bool, bool, str], Optional[FaceInfo]] = {}
        self._char_orders: dict[tuple[bool, bool, str], list[FaceInfo]] = {}

    def __deepcopy__(self, memo: dict) -> "FontIndex":
        return self

    def __bool__(self) -> bool:
        return bool(self.faces)

    @classmethod
    def build(cls, folders: tuple[str, ...]) -> "FontIndex":
        cache_path = _cache_file()
        cached = _load_cache(cache_path)
        files: dict[str, Any] = {}
        changed = False
        for path in _font_files(folders):
            try:
                st = os.stat(path)
            except OSError:
                continue
            entry = cached.get(path)
            if entry and entry.get("mtime_ns") == st.st_mtime_ns and entry.get("size") == st.st_size:
                files[path] = entry
                continue
            faces = _read_file(path)
            files[path] = {
                "mtime_ns": st.st_mtime_ns,
                "size": st.st_size,
                "faces": [asdict(f) for f in faces],
            }
            changed = True
        # Keep the cache entries of other folder sets (another AW_FONTS_FOLDERS).
        merged = {p: e for p, e in cached.items() if p in files or os.path.exists(p)}
        changed = changed or len(merged) != len(cached)
        merged.update(files)
        if changed:
            _save_cache(cache_path, merged)
        faces: list[FaceInfo] = []
        for path in sorted(files):
            for raw in files[path].get("faces", ()):
                try:
                    faces.append(FaceInfo(**raw))
                except TypeError:  # cache written by another version
                    faces.extend(_read_file(path))
                    break
        return cls(faces)

    def family_faces(self, name: str) -> list[FaceInfo]:
        """Faces whose (legacy or typographic) family is *name*."""
        key = _norm(name)
        return list(self._by_name.get(key) or self._by_other.get(key) or ())

    def faces_of_class(self, generic: str) -> list[FaceInfo]:
        return sorted(
            (f for f in self.faces if f.generic == generic),
            key=lambda f: (f.family.lower(), f.path, f.index),
        )

    def select(self, name: str, bold: bool = False, italic: bool = False) -> Optional["FontChoice"]:
        key = (_norm(name), bool(bold), bool(italic))
        if key not in self._select_cache:
            self._select_cache[key] = _select(self, *key, display=" ".join((name or "").split()))
        return self._select_cache[key]

    def face_with_char(self, cp: int, bold: bool = False, italic: bool = False,
                       generic: str = "") -> Optional[FaceInfo]:
        """Any installed face that has *cp* (last step of the fallback chain):
        the run's style and generic class first, then by family name."""
        key = (cp, bool(bold), bool(italic), generic)
        cache = self._char_cache
        if key in cache:
            return cache[key]
        order_key = (bool(bold), bool(italic), generic)
        orders = self._char_orders
        ordered = orders.get(order_key)
        if ordered is None:
            ordered = sorted(
                (f for f in self.faces if f.coverage),
                key=lambda f: (
                    (f.italic != italic) * 2 + (f.bold != bold),
                    f.generic != generic,
                    f.family.lower(), f.path, f.index,
                ),
            )
            orders[order_key] = ordered
        found = next((f for f in ordered if f.has_char(cp)), None)
        cache[key] = found
        return found


_INDEXES: dict[tuple[str, ...], FontIndex] = {}
_INDEX_LOCK = threading.Lock()


def font_index() -> FontIndex:
    """The (process-wide, lazily built) index of the current font folders."""
    folders = font_folders()
    index = _INDEXES.get(folders)
    if index is None:
        with _INDEX_LOCK:
            index = _INDEXES.get(folders)
            if index is None:
                index = FontIndex.build(folders)
                _INDEXES[folders] = index
    return index


def real_fonts_available() -> bool:
    """True when at least one font file was found (text is then drawn with
    real fonts; otherwise with the latin-1 core PDF fonts)."""
    return bool(font_index())


# ---------------------------------------------------------------------------
# Selection
# ---------------------------------------------------------------------------


def _norm(name: str) -> str:
    return " ".join((name or "").replace("\u00a0", " ").split()).lower()


def normalized_font_name(name: str) -> str:
    """*name* as font tables key it: lower case, single spaces."""
    return _norm(name)


# Fonts whose characters are private-use symbol codes (Word's symbol fonts,
# whose cmap is the (3, 0) "Symbol" one) -> the core PDF font they are drawn
# with (see ``text.symbol_font_text``).  Exact family names: a Unicode font
# whose name merely contains such a word ("Segoe UI Symbol") is a text font.
SYMBOL_FONT_CORE_FAMILY: dict[str, str] = {
    "symbol": "Symbol",
    "wingdings": "ZapfDingbats",
    "wingdings 2": "ZapfDingbats",
    "wingdings 3": "ZapfDingbats",
    "webdings": "ZapfDingbats",
    "marlett": "ZapfDingbats",
    "zapfdingbats": "ZapfDingbats",
    "zapf dingbats": "ZapfDingbats",
    "itc zapf dingbats": "ZapfDingbats",
    "dingbats": "ZapfDingbats",
}

# Requested family -> substitutes in order (metric-compatible clones first).
SUBSTITUTES: dict[str, tuple[str, ...]] = {
    "calibri": ("carlito",),
    "calibri light": ("carlito",),  # no light clone: regular Carlito (warned)
    "cambria": ("caladea",),
    "cambria math": ("caladea", "cambria"),
    "arial": ("liberation sans", "arimo", "helvetica", "nimbus sans", "nimbus sans l", "freesans"),
    "helvetica": ("arial", "liberation sans", "arimo", "nimbus sans", "nimbus sans l", "freesans"),
    "arial narrow": ("liberation sans narrow", "arial", "liberation sans", "arimo"),
    "times new roman": ("liberation serif", "tinos", "times", "nimbus roman", "nimbus roman no9 l", "freeserif"),
    "times": ("times new roman", "liberation serif", "tinos", "nimbus roman", "freeserif"),
    "courier new": ("liberation mono", "cousine", "courier", "nimbus mono ps", "nimbus mono l", "freemono"),
    "courier": ("courier new", "liberation mono", "cousine", "nimbus mono ps", "freemono"),
    "segoe ui": ("selawik", "open sans", "noto sans", "dejavu sans", "liberation sans", "arial"),
    "tahoma": ("dejavu sans", "verdana", "liberation sans", "arial"),
    "verdana": ("dejavu sans", "tahoma", "liberation sans", "arial"),
    "georgia": ("gelasio", "dejavu serif", "liberation serif", "times new roman"),
    "consolas": ("inconsolata", "dejavu sans mono", "liberation mono", "courier new"),
    "symbol": (),
}

# Requested family -> its metric-compatible clones: fonts designed with the same advance widths, so text set with a
# clone has the same line breaks and positions as with the original. Sources: Carlito ("metric-compatible with
# Calibri") and Caladea ("metric-compatible with Cambria") by Google/Huerta Tipografica; Liberation Sans/Serif/Mono
# ("metric-compatible with Arial, Times New Roman, Courier New", Red Hat) and Arimo/Tinos/Cousine (ChromeOS core fonts,
# same metrics as Liberation). Documents which substitutes keep even the in-line spacing exact (FontChoice.base_font).
METRIC_COMPATIBLE: dict[str, frozenset[str]] = {
    "calibri": frozenset({"carlito"}),
    "cambria": frozenset({"caladea"}),
    "arial": frozenset({"liberation sans", "arimo"}),
    "helvetica": frozenset({"liberation sans", "arimo"}),
    "times new roman": frozenset({"liberation serif", "tinos"}),
    "courier new": frozenset({"liberation mono", "cousine"}),
}

# Generic class -> preferred families (Arial / Times / Courier metrics first).
GENERIC_FAMILIES: dict[str, tuple[str, ...]] = {
    "sans": ("arial", "liberation sans", "arimo", "helvetica", "nimbus sans", "dejavu sans",
             "noto sans", "open sans", "roboto", "freesans", "verdana", "segoe ui"),
    "serif": ("times new roman", "liberation serif", "tinos", "nimbus roman", "dejavu serif",
              "noto serif", "freeserif", "georgia", "cambria", "caladea"),
    "mono": ("courier new", "liberation mono", "cousine", "nimbus mono ps", "dejavu sans mono",
             "noto sans mono", "freemono", "consolas"),
}

_MONO_TRIGGERS = ("courier", "consolas", "menlo", "monaco", "mono", "lucida console", "andale",
                  "typewriter", "fixed", "code")
_SERIF_TRIGGERS = ("times", "serif", "georgia", "cambria", "garamond", "palatino", "bookman",
                   "minion", "century", "constantia", "didot", "roman", "baskerville", "caslon",
                   "book antiqua", "mincho", "song", "ming")


def generic_class_of_name(name: str) -> str:
    """"mono" / "serif" / "sans" guessed from a font name (sans by default)."""
    n = _norm(name)
    if any(t in n for t in _MONO_TRIGGERS):
        return "mono"
    if "sans" not in n and any(t in n for t in _SERIF_TRIGGERS):
        return "serif"
    return "sans"


def is_symbol_font(name: str) -> bool:
    return _norm(name) in SYMBOL_FONT_CORE_FAMILY


@dataclass(frozen=True)
class FontChoice:
    """The installed face chosen for a requested font name and style."""

    requested: str  # normalised requested name
    requested_display: str  # as the document names it
    family_name: str  # the matched family, as written in the font ("Carlito")
    face: FaceInfo
    bold: bool  # requested style
    italic: bool
    synthetic_bold: bool  # requested but the family has no bold face
    synthetic_italic: bool
    substituted: bool  # not the requested family
    reason: str  # "exact" / "table" / "class" / "default" / "fallback" / "not installed"
    # Per-character fallback: the font the document requests for the characters' slot (font_fallback.slot_font,
    # or for East Asian characters font_fallback.cjk_pdf_name) written to the PDF instead of the face's own name;
    # "" when the run names none.
    pdf_name: str = ""

    def __deepcopy__(self, memo: dict) -> "FontChoice":
        return self

    @property
    def style(self) -> str:
        return ("B" if self.bold else "") + ("I" if self.italic else "")

    @property
    def fpdf_family(self) -> str:
        """fpdf2 family key: lower case, without the letters fpdf2 treats as styles."""
        # One fpdf2 font (= one PDF font resource) per (name written to the PDF, face used): the same installed
        # face can stand in for several requested fonts (Liberation Sans for Arial and for Helvetica), and each
        # must keep its own /BaseFont.
        name = self.family_name
        if _norm(self.pdf_family_name) != _norm(self.family_name):
            name = f"{self.pdf_family_name} via {self.family_name}"
        slug = "".join(ch if ch.isalnum() else "-" for ch in _norm(name))
        return "aw-" + slug.strip("-")

    @property
    def pdf_family_name(self) -> str:
        """The family name written to the PDF: always the name the document requests (see :meth:`base_font`) -
        the run's font, or for a per-character fallback face the run's font for the characters' slot
        (:attr:`pdf_name`); the face's own name only for a fallback face whose slot the run names no font for."""
        if self.pdf_name:
            return self.pdf_name
        if self.reason != "fallback" and self.requested_display:
            return self.requested_display
        return self.family_name

    @property
    def base_font(self) -> str:
        """PDF ``/BaseFont``: the family without spaces plus Word's style
        suffix (``Calibri,Bold``), as Word writes non-embedded TrueType fonts.

        The font is not embedded, so the viewer draws with its own copy of the named font, placing every glyph at
        our /Widths (PDF 32000-1 9.2.4: the Widths array governs glyph positioning). Therefore the document's
        REQUESTED font name is always written, also when another installed face was used for the layout here
        (e.g. Carlito for Calibri on a machine without Calibri): a reader that has Calibri sees Calibri, a reader
        without it gets its viewer's substitution - the layout (line breaks, positions) is ours either way. With a
        metric-compatible clone (METRIC_COMPATIBLE) even the spacing inside the line is exactly Calibri's.
        The same holds for per-character fallback faces (reason "fallback": characters the run's font does not
        have, e.g. Arabic in an Arial clone without Arabic, CJK in a Calibri run): the PDF names the run's font for
        the characters' slot (w:rFonts eastAsia / cs / ascii, :attr:`pdf_name`), and the fallback face found here
        only gives the widths. East Asian characters whose slot font cannot have them (Times New Roman) name a
        usual font of their collection instead (font_fallback.cjk_pdf_name): a viewer that finds the slot font would
        draw nothing. Only when the run names no font for that slot (or a symbol font) the face keeps its
        own name, so the viewer looks for a font that has those glyphs."""
        base = "".join(ch for ch in self.pdf_family_name if not ch.isspace()) or self.face.ps_name
        suffix = {"B": ",Bold", "I": ",Italic", "BI": ",BoldItalic"}.get(self.style, "")
        return base + suffix


def _pick_face(
    faces: list[FaceInfo], bold: bool, italic: bool, family: str = ""
) -> FaceInfo:
    target = WEIGHT_BOLD if bold else WEIGHT_REGULAR
    return min(
        faces,
        key=lambda f: (
            (f.italic != italic) * 4 + (f.styled_bold(bold) != bold) * 2,
            abs(f.nearest_weight(target) - target),
            bool(family and _norm(f.family) != family),
            f.path,
            f.index,
        ),
    )


def _choice(
    index: FontIndex, requested: str, family: str, faces: list[FaceInfo],
    bold: bool, italic: bool, reason: str, display: str = "",
) -> FontChoice:
    face = _pick_face(faces, bold, italic, family)
    # The family as the font names it (the alias that matched, original case).
    family_name = next(
        (n for n in (face.family, face.typo_family) if _norm(n) == family),
        face.typo_family,
    )
    return FontChoice(
        requested=requested,
        requested_display=display or requested,
        family_name=family_name,
        face=face,
        bold=bold,
        italic=italic,
        synthetic_bold=bold and not face.styled_bold(bold),
        synthetic_italic=italic and not face.italic,
        substituted=family != requested,
        reason=reason,
    )


def face_choice(
    face: FaceInfo, bold: bool, italic: bool, reason: str = "fallback", pdf_name: str = ""
) -> FontChoice:
    """A :class:`FontChoice` for a given face (per-character fallback): the
    face is used as it is, the requested style is synthesised if it lacks it;
    *pdf_name* is the font the PDF names instead of the face (see
    :attr:`FontChoice.pdf_name`)."""
    family_name = face.typo_family or face.family
    return FontChoice(
        requested=_norm(family_name),
        requested_display=family_name,
        family_name=family_name,
        face=face,
        bold=bold,
        italic=italic,
        synthetic_bold=bold and not face.styled_bold(bold),
        synthetic_italic=italic and not face.italic,
        substituted=False,
        reason=reason,
        pdf_name=" ".join((pdf_name or "").split()),
    )


def _select(
    index: FontIndex, name: str, bold: bool, italic: bool, display: str = ""
) -> Optional[FontChoice]:
    if not index or is_symbol_font(name):
        return None
    requested = name or "helvetica"  # runs without a font name: the writer's default
    display = display or "Helvetica"
    tried: set[str] = set()

    def attempt(family: str, reason: str) -> Optional[FontChoice]:
        if family in tried:
            return None
        tried.add(family)
        faces = index.family_faces(family)
        if not faces:
            return None
        return _choice(index, requested, _norm(family), faces, bold, italic, reason, display)

    found = attempt(requested, "exact")
    if found:
        return found
    for family in SUBSTITUTES.get(requested, ()):
        found = attempt(family, "table")
        if found:
            return found
    generic = generic_class_of_name(requested)
    for family in GENERIC_FAMILIES[generic]:
        found = attempt(family, "class")
        if found:
            return found
    for face in index.faces_of_class(generic):
        found = attempt(_norm(face.family), "class")
        if found:
            return found
    if generic != "sans":
        for family in GENERIC_FAMILIES["sans"]:
            found = attempt(family, "default")
            if found:
                return found
        for face in index.faces_of_class("sans"):
            found = attempt(_norm(face.family), "default")
            if found:
                return found
    return None


def select_font(name: str, bold: bool = False, italic: bool = False) -> Optional[FontChoice]:
    """Installed face for a run's font, or ``None`` (core PDF fonts)."""
    return font_index().select(name, bold, italic)


# ---------------------------------------------------------------------------
# Glyph metrics (loaded when a face is used)
# ---------------------------------------------------------------------------


class FaceMetrics:
    """Advance widths of a face, in 1/1000 em, by code point.

    *weight*: for a variable face, the 'wght' value it is measured at (``FaceInfo.instance_weight``):
    the advances of that instance - the default ones plus the HVAR deltas (or the gvar phantom points),
    fontTools ``getGlyphSet(location=...)`` - computed per character on first use (a CJK font has tens
    of thousands).  Without it (or at the default instance) the ``hmtx`` advances.
    """

    def __init__(self, face: FaceInfo, weight: Optional[int] = None) -> None:
        from fontTools.ttLib import TTCollection, TTFont

        self.face = face
        self.weight = weight  # the variable instance measured, None: the default instance
        self._instance: Optional[tuple[Any, dict[int, str]]] = None
        self._instance_widths: dict[int, int] = {}
        if face.path.lower().endswith((".ttc", ".otc")):
            font = TTCollection(face.path, lazy=True).fonts[face.index]
        else:
            font = TTFont(face.path, lazy=True)
        keep_open = False
        try:
            upm = face.units_per_em or 1000
            scale = 1000.0 / upm
            cmap = font.getBestCmap() or {}
            hmtx = font["hmtx"]
            order = font.getGlyphOrder()
            notdef = order[0] if order else ".notdef"
            try:
                self.missing_width = int(round(hmtx[notdef][0] * scale))
            except KeyError:
                self.missing_width = int(round(face.avg_width * scale)) or 500
            widths: dict[int, int] = {}
            for cp, gname in cmap.items():
                try:
                    widths[cp] = int(round(hmtx[gname][0] * scale))
                except KeyError:
                    continue
            self.widths = widths
            self.cap_height = face.cap_height
            self.x_height = face.x_height
            if not self.cap_height or not self.x_height:
                glyf = font["glyf"] if "glyf" in font else None
                for attr, ch in (("cap_height", "H"), ("x_height", "x")):
                    if getattr(self, attr) or glyf is None or ord(ch) not in cmap:
                        continue
                    try:
                        glyph = glyf[cmap[ord(ch)]]
                        setattr(self, attr, int(getattr(glyph, "yMax", 0) or 0))
                    except Exception:  # noqa: BLE001 - odd glyph data
                        pass
            if not self.cap_height:
                # Estimate when neither OS/2 nor an "H" glyph gives it.
                self.cap_height = int((face.ascent or upm * 0.8) * 0.85)
            if weight is not None and "fvar" in font:
                axis = next((a for a in font["fvar"].axes if a.axisTag == "wght"), None)
                if axis is not None and weight != axis.defaultValue:
                    self._instance = (font.getGlyphSet(location={"wght": weight}), dict(cmap))
                    keep_open = True  # glyphs are read on demand
        finally:
            if not keep_open:
                try:
                    font.close()
                except Exception:  # noqa: BLE001
                    pass
        self.scale = scale

    def __deepcopy__(self, memo: dict) -> "FaceMetrics":
        return self

    def has(self, cp: int) -> bool:
        return cp in self.widths

    def width(self, cp: int) -> Optional[int]:
        default = self.widths.get(cp)
        if default is None or self._instance is None:
            return default
        width = self._instance_widths.get(cp)
        if width is None:
            glyph_set, cmap = self._instance
            try:
                width = int(round(glyph_set[cmap[cp]].width * self.scale))
            except Exception:  # noqa: BLE001 - odd variation data: the default advance
                width = default
            self._instance_widths[cp] = width
        return width


_METRICS: dict[tuple[str, int, Optional[int]], FaceMetrics] = {}


def load_metrics(face: FaceInfo, weight: Optional[int] = None) -> FaceMetrics:
    key = (face.path, face.index, weight)
    m = _METRICS.get(key)
    if m is None:
        m = FaceMetrics(face, weight)
        _METRICS[key] = m
    return m

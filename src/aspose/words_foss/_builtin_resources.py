"""Built-in style resources of the port, parsed once at integration time and stored ready to load."""
from __future__ import annotations

import gc
import hashlib
import io
import os
import pickle
import re
import sys
import threading
import warnings
import zlib

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_builtin_resources")

STYLES = {
    "Aspose.Words.Resources.AllStyles2003.docx": "styles_AllStyles2003.pickle.z",
    "Aspose.Words.Resources.AllStyles2007.docx": "styles_AllStyles2007.pickle.z",
    "Aspose.Words.Resources.AllStyles2013.docx": "styles_AllStyles2013.pickle.z",
}
THEMES = {
    "Aspose.Words.Resources.AllStyles2007.docx": "theme_AllStyles2007.pickle.z",
}

# Code point ranges of the char classes the fast paths search, computed with the port's own tables.
CHAR_CLASSES = "char_classes.pickle.z"

DISABLED = False

_LOCK_TYPES = (type(threading.RLock()), type(threading.Lock()))


def load_styles(resource_name: str):
    """The stored result of ``StyleCollection.read_built_in_styles_resource(resource_name)``, or None."""
    return _load(STYLES.get(resource_name))


def load_theme(resource_name: str):
    """The stored result of ``Theme.read_built_in_theme(resource_name)``, or None."""
    return _load(THEMES.get(resource_name))


def char_classes() -> dict:
    """Inclusive code point ranges per class: bidi R/AL and L (BMP, the port's table), ComplexScriptRunUpdater's."""
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
    from aspose.foundation.bidi.unicodecharacterdataresolver import get_bidi_character_type
    from aspose.words_foss.model.validation.complexscriptrunupdater import ComplexScriptRunUpdater
    types = [get_bidi_character_type(chr(c)) for c in range(0x10000)]
    infos = ComplexScriptRunUpdater.get_override_locales() + ComplexScriptRunUpdater.get_override_emojes()
    return {
        "bidi_rtl": _ranges(c for c, t in enumerate(types) if t in (BidiCharacterType.R, BidiCharacterType.AL)),
        "bidi_ltr": _ranges(c for c, t in enumerate(types) if t == BidiCharacterType.L),
        "complex_script_override": [(i.from_char_code, i.to_char_code) for i in infos],
    }


def _ranges(codes) -> list:
    out: list = []
    for c in codes:
        if out and out[-1][1] == c - 1:
            out[-1] = (out[-1][0], c)
        else:
            out.append((c, c))
    return out


_SEARCH: dict = {}

# why: the port works on UTF-16 units; a surrogate or a char outside the BMP takes the port's path
not_bmp_search = re.compile("[\ud800-\udfff\U00010000-\U0010ffff]").search
surrogate_search = re.compile("[\ud800-\udfff]").search


def char_search(name: str):
    """``re.search`` of a char of class *name* (``char_classes``): stored ranges, else computed once."""
    search = _SEARCH.get(name)
    if search is None:
        classes = _load(CHAR_CLASSES) or char_classes()
        for key, ranges in classes.items():
            body = "".join(f"{re.escape(chr(a))}-{re.escape(chr(b))}" for a, b in ranges)
            _SEARCH[key] = re.compile(f"[{body}]").search if body else (lambda text: None)
        search = _SEARCH[name]
    return search


def _load(file_name):
    if DISABLED or file_name is None:
        return None
    path = os.path.join(DIR, file_name)
    try:
        with open(path, "rb") as f:
            data = f.read()
    except FileNotFoundError:
        return None
    # Nothing becomes garbage while loading, so the cyclic collector is paused.
    was_enabled = gc.isenabled()
    gc.disable()
    try:
        return pickle.loads(zlib.decompress(data))
    except Exception as e:  # noqa: BLE001
        warnings.warn(f"aspose.words_foss: stored built-in resource {file_name} not loaded ({type(e).__name__}: "
                      f"{e}); the resource is parsed instead", RuntimeWarning, stacklevel=3)
        return None
    finally:
        if was_enabled:
            gc.enable()


def _zip_stream(compressed: bytes, length: int, is_compressed: bool, position: int):
    """Recreates a ``ZipStream``."""
    from aspose.foundation.zip.zipstream import ZipStream
    from dotnet.encoding import MemoryStream
    stream = ZipStream(MemoryStream(list(compressed)), length, is_compressed)
    stream.seek(position, 0)
    return stream


def _new_instance(cls):
    return cls.__new__(cls)


def _set_state_rehashed(obj, state) -> None:
    """Restore a hash table of the port and re-file its entries if their hash codes are stale."""
    obj.__dict__.update(state)
    p = "_" + type(obj).__name__ + "__"
    buckets = state.get(p + "buckets")
    if not buckets:
        return
    codes, nexts, keys = state[p + "hash_codes"], state[p + "next_indexes"], state[p + "keys"]
    count = state[p + "count"]
    fresh = [obj.get_hash_code(keys[i]) if codes[i] >= 0 else codes[i] for i in range(count)]
    if fresh == codes[:count]:
        return
    codes[:count] = fresh
    size = len(buckets)
    buckets[:] = [-1] * size
    for i in range(count):
        if codes[i] >= 0:
            bucket = codes[i] % size
            nexts[i] = buckets[bucket]
            buckets[bucket] = i


class _Pickler(pickle.Pickler):
    def reducer_override(self, obj):
        d = getattr(obj, "__dict__", None)
        if d is not None and ("_" + type(obj).__name__ + "__hash_codes") in d:
            return (_new_instance, (type(obj),), dict(d), None, None, _set_state_rehashed)
        if isinstance(obj, _LOCK_TYPES):
            return (threading.RLock if isinstance(obj, _LOCK_TYPES[0]) else threading.Lock, ())
        from aspose.foundation.zip.zipstream import ZipStream
        if isinstance(obj, ZipStream):
            compressed = obj._ZipStream__compressed_stream
            return (_zip_stream, (bytes(compressed.to_array()), obj._ZipStream__length,
                                  obj._ZipStream__is_compressed, obj.tell()))
        return NotImplemented


def dumps(obj) -> bytes:
    buf = io.BytesIO()
    _Pickler(buf, protocol=4).dump(obj)
    return zlib.compress(buf.getvalue(), 9)


def build() -> dict[str, str]:
    """Parse every resource with the port's own code and store it."""
    global DISABLED
    from aspose.foundation import _fast_paths
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
    from aspose.words_foss.model.themes.theme import Theme
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 200000))
    os.makedirs(DIR, exist_ok=True)
    out = {}
    DISABLED = True
    # The stored objects must come from the port's own code: fast paths off.
    fast_paths = _fast_paths.set_enabled(False)
    try:
        jobs = [(f, lambda n=n: StyleCollection.read_built_in_styles_resource(n)) for n, f in STYLES.items()]
        jobs += [(f, lambda n=n: Theme.read_built_in_theme(n)) for n, f in THEMES.items()]
        jobs.append((CHAR_CLASSES, char_classes))
        for file_name, parse in jobs:
            data = dumps(parse())
            with open(os.path.join(DIR, file_name), "wb") as f:
                f.write(data)
            out[file_name] = hashlib.sha1(data).hexdigest()
    finally:
        DISABLED = False
        _fast_paths.set_enabled(fast_paths)
    return out

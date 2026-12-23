"""SortedList with the ordinal string comparers: binary search by C string compare for ASCII keys."""
from __future__ import annotations

from bisect import bisect_left
from weakref import WeakKeyDictionary

from dotnet.encoding._fast_switch import enabled

# list -> ((version, size), all keys ASCII); kept off the instance so its state stays the port's.
_ascii_state: WeakKeyDictionary = WeakKeyDictionary()

# comparer class -> True when it ignores case; bound on first use.
_kinds: dict | None = None


def _comparer_kinds() -> dict:
    global _kinds
    if _kinds is None:
        from aspose.foundation.base.stringordinalcomparer import StringOrdinalComparer
        from aspose.foundation.base.stringordinalignorecasecomparer import StringOrdinalIgnoreCaseComparer
        _kinds = {StringOrdinalComparer: False, StringOrdinalIgnoreCaseComparer: True}
    return _kinds


def _all_ascii(sorted_list, keys) -> bool:
    """Whether every key is an ASCII str, remembered per list until its version or size changes."""
    state = _ascii_state.get(sorted_list)
    version = (sorted_list._version, len(keys))
    if state is None or state[0] != version:
        try:
            flag = all(map(str.isascii, keys))
        except TypeError:
            flag = False
        state = _ascii_state[sorted_list] = (version, flag)
    return state[1]


def search(sorted_list, key):
    """The port's SortedList._search result, or None when it is not provably the same."""
    if type(key) is not str or not key.isascii() or not enabled():
        return None
    comparer = sorted_list._comparer
    fold = _comparer_kinds().get(type(comparer))
    if fold is None:
        return None
    keys = sorted_list._keys
    try:
        if not fold:
            # why: for an ASCII key Python's str order agrees in sign with ordinal UTF-16 compare against any str.
            i = bisect_left(keys, key)
            return i if i < len(keys) and keys[i] == key else ~i
        # why: on ASCII keys compare_ordinal_ignore_case folds only a-z, i.e. the ordinal order of str.upper.
        if not _all_ascii(sorted_list, keys):
            return None
        upper = key.upper()
        i = bisect_left(keys, upper, key=str.upper)
        return i if i < len(keys) and keys[i].upper() == upper else ~i
    except Exception:
        return None

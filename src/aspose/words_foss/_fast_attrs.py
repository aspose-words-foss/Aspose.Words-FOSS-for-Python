"""The attribute collections of the model as the fast paths change them."""
from __future__ import annotations

from bisect import bisect_left as _bisect_left

_CALLS: tuple = ()
_CAPACITY_PROPERTIES: dict = {}
_WordAttrCollection = None
_pr_types: dict = {}


def _class_attr(t: type, name: str):
    """*name* as class *t* defines or inherits it (the function or property object itself), or None."""
    for c in t.__mro__:
        if name in c.__dict__:
            return c.__dict__[name]
    return None


def _bind() -> None:
    """Take the port's classes and functions (first call)."""
    global _CALLS, _CAPACITY_PROPERTIES, _WordAttrCollection
    from aspose.foundation.collections.sortedshortlistintegerfallback import SortedShortListIntegerFallback as SL
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    _CALLS = tuple((n, _class_attr(c, n)) for c, n in (
        (WordAttrCollection, "set_attr"), (WordAttrCollection, "remove"), (AttrCollection, "before_change"),
        (AttrCollection, "index_of_key"), (SL, "init"), (SL, "set_short"), (SL, "insert_short"),
        (SL, "ensure_capacity_short"), (SL, "set_capacity_short")))
    _CAPACITY_PROPERTIES = {_class_attr(SL, "default_capacity"): 16, _class_attr(RunPr, "default_capacity"): 4,
                            _class_attr(ParaPr, "default_capacity"): 2}
    _WordAttrCollection = WordAttrCollection


def pr_ok(pr) -> bool:
    """Whether ``set_attr`` / ``remove`` may take the collection *pr*."""
    t = type(pr)
    cap = _pr_types.get(t)
    if cap is None:
        if _WordAttrCollection is None:
            _bind()
        cap = False
        if issubclass(t, _WordAttrCollection) and all(_class_attr(t, n) is f for n, f in _CALLS):
            cap = _CAPACITY_PROPERTIES.get(_class_attr(t, "default_capacity"), False)
        _pr_types[t] = cap
    return cap is not False


def set_attr(pr, key, value) -> None:
    """``pr.set_attr(key, value)`` done on the collection's fields."""
    if pr._AttrCollection__pool_item is None and -32768 <= key <= 32767:
        d = pr.__dict__
        values = d["_SortedShortListIntegerFallback__values"]
        if values is None:
            if d["_SortedShortListIntegerFallback__size"] == 0:
                cap = _pr_types[type(pr)]
                d["_SortedShortListIntegerFallback__short_keys"] = keys = [0] * cap
                d["_SortedShortListIntegerFallback__keys"] = None
                d["_SortedShortListIntegerFallback__values"] = values = [None] * cap
                size = 0
            else:
                keys = None
        elif d["_SortedShortListIntegerFallback__keys"] is None:
            keys = d["_SortedShortListIntegerFallback__short_keys"]
            size = d["_SortedShortListIntegerFallback__size"]
        else:
            keys = None
        if keys is not None:
            i = _bisect_left(keys, key, 0, size)
            if i < size and keys[i] == key:
                values[i] = value
                return
            n = len(keys)
            if size == n:
                n = 16 if n == 0 else n * 2
                if n < size + 1:
                    n = size + 1
                new_keys = [0] * n
                new_values = [None] * n
                if size > 0:
                    new_keys[:size] = keys[:size]
                    new_values[:size] = values[:size]
                d["_SortedShortListIntegerFallback__short_keys"] = keys = new_keys
                d["_SortedShortListIntegerFallback__values"] = values = new_values
            if i < size:
                keys[i + 1:size + 1] = keys[i:size]
                values[i + 1:size + 1] = values[i:size]
            keys[i] = key
            values[i] = value
            d["_SortedShortListIntegerFallback__size"] = size + 1
            return
    pr.set_attr(key, value)


def remove(pr, key) -> None:
    """``pr.remove(key)`` for a collection ``pr_ok`` accepted."""
    if pr._AttrCollection__pool_item is None:
        d = pr.__dict__
        if d["_SortedShortListIntegerFallback__values"] is None:
            return
        if d["_SortedShortListIntegerFallback__keys"] is None and -32768 <= key <= 32767:
            keys = d["_SortedShortListIntegerFallback__short_keys"]
            size = d["_SortedShortListIntegerFallback__size"]
            i = _bisect_left(keys, key, 0, size)
            if i >= size or keys[i] != key:
                return
    pr.remove(key)

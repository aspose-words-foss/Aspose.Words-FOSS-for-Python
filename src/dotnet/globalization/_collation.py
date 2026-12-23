from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import _collationdata
    from dotnet.globalization import _collationiter
else:
    _collationdata = _lazy_import(globals(), '_collationdata', 'dotnet.globalization', '_collationdata')
    _collationiter = _lazy_import(globals(), '_collationiter', 'dotnet.globalization', '_collationiter')

NO_CE = 0x101000100
NO_CE_PRIMARY = 1
NO_CE_WEIGHT16 = 0x0100
MERGE_SEPARATOR_PRIMARY = 0x02000000
PRIMARY = 0
SECONDARY = 1
TERTIARY = 2
CASE_AND_TERTIARY_MASK = 0xFF3F
ONLY_TERTIARY_MASK = 0x3F3F
CASE_MASK = 0xC000
QUATERNARY = 3
NULL_ORDER = 0xFFFFFFFF
PRIMARY_MASK = 0xFFFF0000
SECONDARY_MASK = 0x0000FF00
MASKS = {PRIMARY: 0xFFFF0000, SECONDARY: 0xFFFFFF00}
PROCESSED_NULL = -1
CONTINUATION_MARKER = 0xC0
CLUSTER_BREAKS = ("CR", "LF", "Control", "Extend", "ZWJ", "Regional_Indicator", "Prepend", "SpacingMark", "L", "V", "T",
                  "LV", "LVT")
HANGUL_JOINS = {"L": ("L", "V", "LV", "LVT"), "LV": ("V", "T"), "V": ("V", "T"), "LVT": ("T",), "T": ("T",)}
CONTROLS = ("CR", "LF", "Control")


def _shift(ces, variable_top):
    result = []
    found = False
    i = 0
    n = len(ces)
    while i < n:
        ce = ces[i]
        p = ce >> 32
        i += 1
        if p < variable_top and p > MERGE_SEPARATOR_PRIMARY:
            found = True
            result.append(ce & 0xFFFFFFFF00000000)
            while i < n:
                ce = ces[i]
                p = ce >> 32
                if p == 0:
                    result.append(0)
                    i += 1
                elif p < variable_top and p > MERGE_SEPARATOR_PRIMARY:
                    result.append(ce & 0xFFFFFFFF00000000)
                    i += 1
                else:
                    break
        else:
            result.append(ce)
    return result, found


def _variable(p, top):
    return p == 0 or MERGE_SEPARATOR_PRIMARY < p < top


def _primaries(table, left, right, top):
    i = j = 0
    while True:
        while _variable(left[i] >> 32, top):
            i += 1
        while _variable(right[j] >> 32, top):
            j += 1
        a = left[i] >> 32
        b = right[j] >> 32
        if a != b:
            a = table.reorder(a)
            b = table.reorder(b)
            return -1 if a < b else 1
        if a == NO_CE_PRIMARY:
            return 0
        i += 1
        j += 1


def _secondaries(left, right):
    i = j = 0
    while True:
        while True:
            a = (left[i] & 0xFFFFFFFF) >> 16
            i += 1
            if a:
                break
        while True:
            b = (right[j] & 0xFFFFFFFF) >> 16
            j += 1
            if b:
                break
        if a != b:
            return -1 if a < b else 1
        if a == NO_CE_WEIGHT16:
            return 0


def _backward_secondaries(left, right):
    left_start = right_start = 0
    while True:
        left_limit = left_start
        while True:
            p = left[left_limit] >> 32
            if p > MERGE_SEPARATOR_PRIMARY or p == 0:
                left_limit += 1
            else:
                break
        right_limit = right_start
        while True:
            p = right[right_limit] >> 32
            if p > MERGE_SEPARATOR_PRIMARY or p == 0:
                right_limit += 1
            else:
                break
        i = left_limit
        j = right_limit
        while True:
            a = 0
            while a == 0 and i > left_start:
                i -= 1
                a = (left[i] & 0xFFFFFFFF) >> 16
            b = 0
            while b == 0 and j > right_start:
                j -= 1
                b = (right[j] & 0xFFFFFFFF) >> 16
            if a != b:
                return -1 if a < b else 1
            if a == 0:
                break
        if p == NO_CE_PRIMARY:
            return 0
        left_start = left_limit + 1
        right_start = right_limit + 1


def _case_level(table, left, right):
    i = j = 0
    while True:
        if table.strength == PRIMARY:
            while True:
                ce = left[i]
                i += 1
                a = ce & 0xFFFFFFFF
                if ce >> 32 != 0 and a != 0:
                    break
            lower = a
            while True:
                ce = right[j]
                j += 1
                b = ce & 0xFFFFFFFF
                if ce >> 32 != 0 and b != 0:
                    break
        else:
            while True:
                a = left[i] & 0xFFFFFFFF
                i += 1
                if a > 0xFFFF:
                    break
            lower = a
            while True:
                b = right[j] & 0xFFFFFFFF
                j += 1
                if b > 0xFFFF:
                    break
        a &= CASE_MASK
        b &= CASE_MASK
        if a != b:
            if table.upper_first:
                return 1 if a < b else -1
            return -1 if a < b else 1
        if lower >> 16 == NO_CE_WEIGHT16:
            return 0


def _tertiaries(table, left, right):
    with_case = table.case_first and not table.case_level
    mask = CASE_AND_TERTIARY_MASK if with_case else ONLY_TERTIARY_MASK
    upper_first = table.upper_first and not table.case_level
    i = j = 0
    while True:
        while True:
            left_lower = left[i] & 0xFFFFFFFF
            i += 1
            a = left_lower & mask
            if a:
                break
        while True:
            right_lower = right[j] & 0xFFFFFFFF
            j += 1
            b = right_lower & mask
            if b:
                break
        if a != b:
            if upper_first:
                if a > NO_CE_WEIGHT16:
                    a = a ^ CASE_MASK if left_lower > 0xFFFF else a + 0x4000
                if b > NO_CE_WEIGHT16:
                    b = b ^ CASE_MASK if right_lower > 0xFFFF else b + 0x4000
            return -1 if a < b else 1
        if a == NO_CE_WEIGHT16:
            return 0


def _quaternaries(table, left, right):
    i = j = 0
    while True:
        while True:
            ce = left[i]
            i += 1
            a = ce & 0xFFFF
            a = ce >> 32 if a <= NO_CE_WEIGHT16 else a | 0xFFFFFF3F
            if a:
                break
        while True:
            ce = right[j]
            j += 1
            b = ce & 0xFFFF
            b = ce >> 32 if b <= NO_CE_WEIGHT16 else b | 0xFFFFFF3F
            if b:
                break
        if a != b:
            a = table.reorder(a)
            b = table.reorder(b)
            return -1 if a < b else 1
        if a == NO_CE_PRIMARY:
            return 0


def compare(table, string1, string2):
    if string1 == string2:
        return 0
    left = _collationiter.ces(table, string1)
    right = _collationiter.ces(table, string2)
    left.append(NO_CE)
    right.append(NO_CE)
    any_variable = False
    top = 0
    if table.shifted:
        top = table.variable_top + 1
        left, left_variable = _shift(left, top)
        right, right_variable = _shift(right, top)
        any_variable = left_variable or right_variable
    result = _primaries(table, left, right, top)
    if result:
        return result
    if table.strength >= SECONDARY:
        result = _backward_secondaries(left, right) if table.french else _secondaries(left, right)
        if result:
            return result
    if table.case_level:
        result = _case_level(table, left, right)
        if result:
            return result
    if table.strength <= SECONDARY:
        return 0
    result = _tertiaries(table, left, right)
    if result or table.strength <= TERTIARY:
        return result
    if not any_variable and not any(ce & 0xC0 for ce in left + right):
        return 0
    return _quaternaries(table, left, right)


def _mask(table):
    return MASKS.get(table.strength, 0xFFFFFFFF)


def _elements(table, s, backward=False):
    return [e for e, _, _ in _collationiter.elements(table, s, backward)]


def affix(table, pattern, source, forward):
    pattern_elements = _elements(table, pattern, not forward)
    source_elements = _elements(table, source, not forward)
    if not forward:
        pattern_elements.reverse()
        source_elements.reverse()
    mask = _mask(table)
    i = j = 0
    move_pattern = move_source = True
    p = s = 0
    while True:
        if move_pattern:
            p = pattern_elements[i] if i < len(pattern_elements) else NULL_ORDER
            i += 1
        if move_source:
            s = source_elements[j] if j < len(source_elements) else NULL_ORDER
            j += 1
        move_pattern = move_source = True
        if p == NULL_ORDER:
            if s == NULL_ORDER or s == 0:
                return True
            return not (forward and s & PRIMARY_MASK == 0 and s & SECONDARY_MASK != 0)
        if p == 0:
            move_source = False
        elif s == 0:
            move_pattern = False
        elif p & mask != s & mask:
            return False


class _Processor:

    def __init__(self, table):
        self.strength = table.strength
        self.shift = table.shifted
        self.top = table.variable_top
        self.shifted = False

    def process(self, e):
        strength = self.strength
        primary = e >> 16
        secondary = (e >> 8) & 0xFF if strength >= SECONDARY else 0
        tertiary = e & 0xFF if strength >= TERTIARY else 0
        if (self.shift and self.top > e and primary != 0) or (self.shifted and primary == 0):
            if primary == 0:
                return 0
            quaternary = primary if strength >= QUATERNARY else 0
            primary = secondary = tertiary = 0
            self.shifted = True
        else:
            quaternary = 0xFFFF if strength >= QUATERNARY else 0
            self.shifted = False
        return (primary << 48) | (secondary << 32) | (tertiary << 16) | quaternary


def _processed(table, s):
    processor = _Processor(table)
    result = []
    for e, low, high in _collationiter.elements(table, s):
        ce = processor.process(e)
        if ce:
            result.append((ce, low, high))
    return result


def _processed_backward(table, s):
    processor = _Processor(table)
    elements = _collationiter.elements(table, s, True)
    result = []
    i = len(elements)
    while i > 0:
        j = i
        while True:
            j -= 1
            e = elements[j][0]
            if e & PRIMARY_MASK and e & CONTINUATION_MARKER != CONTINUATION_MARKER or j == 0:
                break
        chunk = []
        for e, low, high in elements[j:i]:
            ce = processor.process(e)
            if ce:
                chunk.append((ce, low, high))
        result.extend(reversed(chunk))
        i = j
    return result


def _has_ces(table, pattern):
    mask = _mask(table)
    for e in _elements(table, pattern):
        e &= mask
        if table.shifted and table.variable_top > e:
            if table.strength >= QUATERNARY:
                e &= PRIMARY_MASK
            else:
                e = 0
        if e:
            return True
    return False


def _cluster_classes(text):
    sets = _collationdata.break_sets()
    classes = []
    for c in text:
        kind = None
        for name in CLUSTER_BREAKS:
            if _collationdata.in_ranges(sets[name], c):
                kind = name
                break
        classes.append(kind)
    return classes


def boundaries(text):
    sets = _collationdata.break_sets()
    n = len(text)
    kinds = _cluster_classes(text)
    linking = [_collationdata.in_ranges(sets["LinkingConsonant"], c) for c in text]
    virama = [_collationdata.in_ranges(sets["Virama"], c) for c in text]
    joiner = [_collationdata.in_ranges(sets["ExtCccZwj"], c) for c in text]
    pictographic = [_collationdata.in_ranges(sets["Extended_Pict"], c) for c in text]
    result = [True] * (n + 1)
    regional = 0
    for i in range(1, n):
        a = kinds[i - 1]
        b = kinds[i]
        regional = regional + 1 if a == "Regional_Indicator" else 0
        if a in CONTROLS or b in CONTROLS:
            continue
        if b in HANGUL_JOINS.get(a, ()):
            result[i] = False
        elif b in ("Extend", "ZWJ", "SpacingMark") or a == "Prepend":
            result[i] = False
        elif linking[i] and _conjunct(linking, virama, joiner, i):
            result[i] = False
        elif pictographic[i] and a == "ZWJ" and _emoji(kinds, pictographic, i - 1):
            result[i] = False
        elif a == "Regional_Indicator" and b == "Regional_Indicator" and regional % 2:
            result[i] = False
    return result


def _conjunct(linking, virama, joiner, i):
    j = i - 1
    seen = False
    while j >= 0 and joiner[j]:
        seen = seen or virama[j]
        j -= 1
    return seen and j >= 0 and linking[j]


def _emoji(kinds, pictographic, j):
    j -= 1
    while j >= 0 and kinds[j] == "Extend":
        j -= 1
    return j >= 0 and pictographic[j]


def _following(bounds, i):
    for j in range(i + 1, len(bounds)):
        if bounds[j]:
            return j
    return -1


def search(table, pattern, source, forward):
    if not _has_ces(table, pattern):
        return (0 if forward else len(source) - 1), 0
    pces = [ce for ce, _, _ in _processed(table, pattern)]
    bounds = boundaries([ord(c) for c in source])
    if forward:
        found = _forward(_processed(table, source), pces, len(source), bounds)
    else:
        found = _backward(_processed_backward(table, source), pces, len(source), bounds)
    if found is None:
        return -1, 0
    return found[0], found[1] - found[0]


def _forward(text, pattern, n, bounds):
    end = (PROCESSED_NULL, n, n)
    count = len(pattern)

    def get(i):
        return text[i] if i < len(text) else end

    target_ix = 0
    while True:
        found = True
        target = None
        for pat_ix in range(count):
            target = get(target_ix + pat_ix)
            if target[0] != pattern[pat_ix]:
                found = False
                break
        if not found:
            if target[0] != PROCESSED_NULL:
                target_ix += 1
                continue
            return None
        first = get(target_ix)
        last = get(target_ix + count - 1)
        start = first[1]
        min_limit = last[1]
        following = get(target_ix + count)
        max_limit = following[1]
        if following[1] == following[2] and following[0] != PROCESSED_NULL:
            found = False
        if not bounds[start]:
            found = False
        if start == first[2]:
            found = False
        limit = max_limit
        if min_limit < max_limit:
            if min_limit == last[2] and bounds[min_limit]:
                limit = min_limit
            else:
                after = _following(bounds, min_limit)
                if after >= last[2]:
                    limit = after
        if limit > max_limit or not bounds[limit]:
            found = False
        if found:
            return start, limit
        target_ix += 1


def _backward(text, pattern, n, bounds):
    end = (PROCESSED_NULL, -1, -1)
    count = len(pattern)

    def get(i):
        return text[i] if i < len(text) else end

    target_ix = 0
    while True:
        found = True
        last = get(target_ix)
        target = None
        for pat_ix in range(count - 1, -1, -1):
            target = get(target_ix + count - 1 - pat_ix)
            if target[0] != pattern[pat_ix]:
                found = False
                break
        if not found:
            if target[0] != PROCESSED_NULL:
                target_ix += 1
                continue
            return None
        first = get(target_ix + count - 1)
        start = first[1]
        if not bounds[start]:
            found = False
        if start == first[2]:
            found = False
        min_limit = last[1]
        if target_ix > 0:
            following = get(target_ix - 1)
            if following[1] == following[2] and following[0] != PROCESSED_NULL:
                found = False
            limit = max_limit = following[1]
            if min_limit < max_limit:
                after = _following(bounds, min_limit)
                if after >= last[2]:
                    limit = after
            if limit > max_limit or not bounds[limit]:
                found = False
        else:
            after = _following(bounds, min_limit)
            limit = after if 0 < after < n else n
        if found:
            return start, limit
        target_ix += 1

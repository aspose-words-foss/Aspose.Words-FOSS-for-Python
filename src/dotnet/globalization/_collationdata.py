import bisect
import json
import sys
import zlib
from array import array
from functools import cache

from dotnet.globalization._data import RESOURCES

NAME = "collation.bin"
ARRAYS = ("cePoints", "ceCounts", "ces", "contractionsLengths", "contractionsPoints", "contractionCounts", "contractionCes",
          "removedContractionsLengths", "removedContractionsPoints", "prefixesLengths", "prefixesPoints", "prefixCounts",
          "prefixCes", "removedPrefixesLengths", "removedPrefixesPoints", "ranges")
COMMON = 0x05000500
HANGUL_BASE = 0xAC00
HANGUL_LIMIT = 0xAC00 + 11172
JAMO_L = 0x1100
JAMO_V = 0x1161
JAMO_T = 0x11A7
JAMO_V_COUNT = 21
JAMO_T_COUNT = 28
OFF = 16
ON = 17
SHIFTED = 20
UPPER_FIRST = 25
RANGE_FIELDS = 5


@cache
def _file():
    data = (RESOURCES / NAME).read_bytes()
    size = int.from_bytes(data[:4], "little")
    return data, json.loads(zlib.decompress(data[4:4 + size])), 4 + size


def header():
    return _file()[1]


@cache
def fcd():
    values = header()["fcd"]
    return dict(zip(values[::2], values[1::2]))


@cache
def fcd_leads():
    return frozenset(0xD800 + ((c - 0x10000) >> 10) for c in fcd() if c > 0xFFFF)


@cache
def ordinal_upper():
    values = header()["ordinalUpper"]
    return dict(zip(values[::2], values[1::2]))


@cache
def break_sets():
    return {name: _ranges(values) for name, values in header()["break"].items()}


def _ranges(values):
    return values[::2], values[1::2]


def in_ranges(ranges, c):
    starts, ends = ranges
    i = bisect.bisect_right(starts, c) - 1
    return i >= 0 and c <= ends[i]


def _arrays(row):
    data, _, base = _file()
    start = base + row["offset"]
    raw = array("I", zlib.decompress(data[start:start + row["size"]]) if row["size"] else b"")
    if sys.byteorder != "little":
        raw.byteswap()
    result = {}
    i = 0
    lengths = row["lengths"]
    for name in ARRAYS:
        n = lengths.get(name, 0)
        result[name] = raw[i:i + n]
        i += n
    return result


def _ces(counts, values):
    result = []
    i = 0
    for n in counts:
        result.append(tuple((values[j] << 32) | values[j + 1] for j in range(i, i + 2 * n, 2)))
        i += 2 * n
    return result


def _strings(lengths, points):
    result = []
    i = 0
    for n in lengths:
        result.append(tuple(points[i:i + n]))
        i += n
    return result


def increment(base, compressible, offset):
    offset += ((base >> 8) & 0xFF) - 2
    primary = ((offset % 254) + 2) << 8
    offset //= 254
    if compressible:
        offset += ((base >> 16) & 0xFF) - 4
        primary |= ((offset % 251) + 4) << 16
        offset //= 251
    else:
        offset += ((base >> 16) & 0xFF) - 2
        primary |= ((offset % 254) + 2) << 16
        offset //= 254
    return primary | ((base & 0xFF000000) + (offset << 24))


def unassigned(c):
    c += 1
    p = 2 + (c % 18) * 14
    c //= 18
    p |= (2 + c % 254) << 8
    c //= 254
    p |= (4 + c % 251) << 16
    p |= 0xFE << 24
    return (p << 32) | COMMON


class Node:

    __slots__ = ("value", "children")

    def __init__(self):
        self.value = None
        self.children = {}


class Contraction:

    __slots__ = ("trie", "trailing_ccc")

    def __init__(self):
        self.trie = Node()
        self.trailing_ccc = False


class Prefix:

    __slots__ = ("trie",)

    def __init__(self):
        self.trie = Node()


class Table:

    def __init__(self, index):
        rows = header()["variants"]
        row = rows[index]
        parent = table(row["parent"]) if row["parent"] >= 0 else None
        arrays = _arrays(row)
        if parent is None:
            ranges = arrays["ranges"]
            self.range_starts = list(ranges[0::RANGE_FIELDS])
            self.ranges = [tuple(ranges[i:i + RANGE_FIELDS]) for i in range(0, len(ranges), RANGE_FIELDS)]
            self.explicit = {}
            self.contraction_strings = {}
            self.prefix_strings = {}
        else:
            self.range_starts = parent.range_starts
            self.ranges = parent.ranges
            self.explicit = dict(parent.explicit)
            self.contraction_strings = dict(parent.contraction_strings)
            self.prefix_strings = dict(parent.prefix_strings)
        self.explicit.update(zip(arrays["cePoints"], _ces(arrays["ceCounts"], arrays["ces"])))
        for s in _strings(arrays["removedContractionsLengths"], arrays["removedContractionsPoints"]):
            del self.contraction_strings[s]
        self.contraction_strings.update(zip(_strings(arrays["contractionsLengths"], arrays["contractionsPoints"]),
                                            _ces(arrays["contractionCounts"], arrays["contractionCes"])))
        for s in _strings(arrays["removedPrefixesLengths"], arrays["removedPrefixesPoints"]):
            del self.prefix_strings[s]
        self.prefix_strings.update(zip(_strings(arrays["prefixesLengths"], arrays["prefixesPoints"]),
                                       _ces(arrays["prefixCounts"], arrays["prefixCes"])))
        self.contractions = {}
        fcds = fcd()
        for s, ces in self.contraction_strings.items():
            entry = self.contractions.get(s[0])
            if entry is None:
                entry = self.contractions[s[0]] = Contraction()
            node = entry.trie
            for c in s[1:]:
                node = node.children.setdefault(c, Node())
            node.value = ces
            if fcds.get(s[-1], 0) > 0xFF:
                entry.trailing_ccc = True
        self.prefixes = {}
        for s, ces in self.prefix_strings.items():
            entry = self.prefixes.get(s[-1])
            if entry is None:
                entry = self.prefixes[s[-1]] = Prefix()
            node = entry.trie
            for c in reversed(s[:-1]):
                node = node.children.setdefault(c, Node())
            node.value = ces
        self.strength = row["strength"]
        self.french = row["french"] == ON
        self.shifted = row["alternate"] == SHIFTED
        self.case_first = row["caseFirst"] != OFF
        self.upper_first = row["caseFirst"] == UPPER_FIRST
        self.case_level = row["caseLevel"] == ON
        self.normalization = row["normalization"] == ON
        self.numeric = row["numeric"] == ON
        self.variable_top = row["variableTop"]
        reorder = row["reorder"]
        self.reorder_starts = reorder[0::2]
        self.reorder_deltas = reorder[1::2]
        self.defaults = {}

    def default(self, c):
        ces = self.explicit.get(c)
        if ces is not None:
            return ces
        ces = self.defaults.get(c)
        if ces is not None:
            return ces
        if HANGUL_BASE <= c < HANGUL_LIMIT:
            s = c - HANGUL_BASE
            ces = self.default(JAMO_L + s // (JAMO_V_COUNT * JAMO_T_COUNT)) + \
                self.default(JAMO_V + s % (JAMO_V_COUNT * JAMO_T_COUNT) // JAMO_T_COUNT)
            if s % JAMO_T_COUNT:
                ces += self.default(JAMO_T + s % JAMO_T_COUNT)
        else:
            i = bisect.bisect_right(self.range_starts, c) - 1
            if i >= 0 and c <= self.ranges[i][1]:
                start, _, base, step, compressible = self.ranges[i]
                ces = ((increment(base, compressible, (c - start) * step) << 32) | COMMON,)
            else:
                ces = (unassigned(c),)
        self.defaults[c] = ces
        return ces

    def reorder(self, p):
        if not self.reorder_starts or p <= 1:
            return p
        i = bisect.bisect_right(self.reorder_starts, p >> 16) - 1
        return p + (self.reorder_deltas[i] << 24) if i >= 0 else p


@cache
def table(index):
    return Table(index)


def variants(name):
    names = header()["names"]
    while True:
        found = names.get(name)
        if found is not None:
            return found
        cut = max(name.rfind("-"), name.rfind("_"))
        if cut < 0:
            return names[""]
        name = name[:cut]

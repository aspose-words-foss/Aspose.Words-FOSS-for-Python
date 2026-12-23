from __future__ import annotations
import unicodedata

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import _collationdata
else:
    _collationdata = _lazy_import(globals(), '_collationdata', 'dotnet.globalization', '_collationdata')

TIBETAN_FCD = (0x8182, 0x8184)
TIBETAN_VOWELS = (0x0F73, 0x0F75, 0x0F81)
CONTINUATION = 0xC0


class Skipped:

    __slots__ = ("old", "new", "pos", "at_match", "state")

    def __init__(self):
        self.old = []
        self.new = []
        self.pos = 0
        self.at_match = 0
        self.state = None

    def clear(self):
        self.old = []
        self.pos = 0

    def is_empty(self):
        return not self.old

    def has_next(self):
        return self.pos < len(self.old)

    def next(self):
        c = self.old[self.pos]
        self.pos += 1
        return c

    def inc_beyond(self):
        self.pos += 1

    def backward(self, n):
        length = len(self.old)
        beyond = self.pos - length
        if beyond > 0:
            if beyond >= n:
                self.pos -= n
                return n
            self.pos = length + beyond - n
            return beyond
        self.pos -= n
        return 0

    def set_first(self, c):
        self.at_match = 0
        self.new = [c]

    def skip(self, c):
        self.new.append(c)

    def record_match(self):
        self.at_match = len(self.new)

    def replace_match(self):
        self.old = self.new[:self.at_match] + self.old[min(self.pos, len(self.old)):]
        self.pos = 0


class Iterator:

    def __init__(self, table, text):
        self.table = table
        self.text = text
        self.pos = 0
        self.skipped = None
        self.out = None
        self.fcd = _collationdata.fcd()

    def next_code_point(self):
        if self.pos < len(self.text):
            self.pos += 1
            return self.text[self.pos - 1]
        return -1

    def previous_code_point(self):
        if self.pos > 0:
            self.pos -= 1
            return self.text[self.pos]
        return -1

    def forward(self, n):
        self.pos = min(self.pos + n, len(self.text))

    def backward(self, n):
        self.pos = max(self.pos - n, 0)

    def next_skipped(self):
        skipped = self.skipped
        if skipped is not None and skipped.has_next():
            return skipped.next()
        c = self.next_code_point()
        if skipped is not None and not skipped.is_empty() and c >= 0:
            skipped.inc_beyond()
        return c

    def backward_skipped(self, n):
        skipped = self.skipped
        if skipped is not None and not skipped.is_empty():
            n = skipped.backward(n)
        self.backward(n)

    def append(self, c):
        table = self.table
        prefix = table.prefixes.get(c)
        if prefix is not None:
            value = self.from_prefix(prefix)
            if value is not None:
                self.out.extend(value)
                return
        contraction = table.contractions.get(c)
        if contraction is not None:
            default = table.default(c)
            c = self.next_skipped()
            value = default if c < 0 else self.from_contraction(contraction, default, c)
            if value is not None:
                self.out.extend(value)
            return
        self.out.extend(table.default(c))

    def from_prefix(self, prefix):
        self.backward(1)
        value = None
        behind = 0
        node = prefix.trie
        while True:
            c = self.previous_code_point()
            if c < 0:
                break
            behind += 1
            node = node.children.get(c)
            if node is None:
                break
            if node.value is not None:
                value = node.value
            if not node.children:
                break
        self.forward(behind + 1)
        return value

    def from_contraction(self, contraction, ces, c):
        look_ahead = 1
        since_match = 1
        skipped = self.skipped
        if skipped is not None and not skipped.is_empty():
            skipped.state = contraction.trie
        node = contraction.trie.children.get(c)
        while True:
            if node is not None and node.value is not None:
                ces = node.value
                if not node.children:
                    return ces
                c = self.next_skipped()
                if c < 0:
                    return ces
                skipped = self.skipped
                if skipped is not None and not skipped.is_empty():
                    skipped.state = node
                since_match = 1
            else:
                following = -1 if node is None else self.next_skipped()
                if following < 0:
                    if contraction.trailing_ccc:
                        if since_match > 1:
                            self.backward_skipped(since_match)
                            c = self.next_skipped()
                            look_ahead -= since_match - 1
                            since_match = 1
                        if self.fcd.get(c, 0) > 0xFF:
                            return self.from_discontiguous(contraction, ces, look_ahead, c)
                    break
                c = following
                since_match += 1
            look_ahead += 1
            node = node.children.get(c)
        self.backward_skipped(since_match)
        return ces

    def from_discontiguous(self, contraction, ces, look_ahead, c):
        fcd = self.fcd
        f = fcd.get(c, 0)
        following = self.next_skipped()
        if following < 0:
            self.backward_skipped(1)
            return ces
        look_ahead += 1
        prev_cc = f & 0xFF
        f = fcd.get(following, 0)
        if f <= 0xFF:
            self.backward_skipped(2)
            return ces
        skipped = self.skipped
        if skipped is None or skipped.is_empty():
            if skipped is None:
                skipped = self.skipped = Skipped()
            state = contraction.trie
            if look_ahead > 2:
                self.backward(look_ahead)
                state = state.children.get(self.next_code_point())
                for _ in range(3, look_ahead):
                    state = state.children.get(self.next_code_point())
                self.forward(2)
            skipped.state = state
        else:
            state = skipped.state
        skipped.set_first(c)
        since_match = 2
        c = following
        while True:
            node = state.children.get(c) if prev_cc < (f >> 8) else None
            if node is not None and node.value is not None:
                ces = node.value
                since_match = 0
                skipped.record_match()
                if not node.children:
                    break
                skipped.state = state = node
            else:
                skipped.skip(c)
                state = skipped.state
                prev_cc = f & 0xFF
            c = self.next_skipped()
            if c < 0:
                break
            since_match += 1
            f = fcd.get(c, 0)
            if f <= 0xFF:
                break
        self.backward_skipped(since_match)
        top = skipped.is_empty()
        skipped.replace_match()
        if top and not skipped.is_empty():
            self.out.extend(ces)
            while skipped.has_next():
                self.append(skipped.next())
            skipped.clear()
            return None
        return ces


def _forward_segment(fcd, text, i):
    n = len(text)
    p = i
    prev_cc = 0
    while True:
        q = p
        f = fcd.get(text[p], 0)
        p += 1
        lead = f >> 8
        if lead == 0 and q != i:
            return q, False
        if lead != 0 and (prev_cc > lead or f in TIBETAN_FCD):
            while True:
                q = p
                if p == n or fcd.get(text[p], 0) <= 0xFF:
                    break
                p += 1
            return q, True
        prev_cc = f & 0xFF
        if p == n or prev_cc == 0:
            return p, False


def _backward_segment(fcd, text, end):
    p = end
    next_cc = 0
    while True:
        q = p
        p -= 1
        f = fcd.get(text[p], 0)
        trail = f & 0xFF
        if trail == 0 and q != end:
            return q, False
        if trail and (next_cc and trail > next_cc or f in TIBETAN_FCD):
            while True:
                q = p
                if f > 0xFF and p != 0:
                    p -= 1
                    f = fcd.get(text[p], 0)
                    if f != 0:
                        continue
                break
            return q, True
        next_cc = f >> 8
        if p == 0 or next_cc == 0:
            return p, False


def _forward_check(fcd, text, i):
    c = text[i]
    if not fcd.get(c, 0) & 0xFF:
        return False
    return c in TIBETAN_VOWELS or i + 1 < len(text) and fcd.get(text[i + 1], 0) > 0xFF


def _has_tccc(fcd, c):
    if c > 0xFFFF or 0xDC00 <= c <= 0xDFFF:
        return False
    if 0xD800 <= c <= 0xDBFF:
        return c in _collationdata.fcd_leads()
    return fcd.get(c, 0) & 0xFF != 0


def _backward_check(fcd, text, k):
    c = text[k]
    if c > 0xFFFF:
        return 0xD800 + ((c - 0x10000) >> 10) in _collationdata.fcd_leads()
    if fcd.get(c, 0) <= 0xFF:
        return False
    return c & 0x1FFF01 == 0xF01 or k > 0 and _has_tccc(fcd, text[k - 1])


def _decomposed(s, start, end):
    decomposed = [ord(ch) for ch in unicodedata.normalize("NFD", s[start:end])]
    return decomposed, [start] + [end] * (len(decomposed) - 1)


def _prepare(table, s, backward):
    text = [ord(ch) for ch in s]
    if not table.normalization:
        return text, None
    fcd = _collationdata.fcd()
    n = len(text)
    pieces = []
    if backward:
        i = n
        while i > 0:
            if not _backward_check(fcd, text, i - 1):
                pieces.append(([text[i - 1]], [i - 1]))
                i -= 1
                continue
            start, normalize = _backward_segment(fcd, text, i)
            pieces.append(_decomposed(s, start, i) if normalize else (text[start:i], list(range(start, i))))
            i = start
        pieces.reverse()
    else:
        i = 0
        while i < n:
            if not _forward_check(fcd, text, i):
                pieces.append(([text[i]], [i]))
                i += 1
                continue
            end, normalize = _forward_segment(fcd, text, i)
            pieces.append(_decomposed(s, i, end) if normalize else (text[i:end], list(range(i, end))))
            i = end
    out = []
    offsets = []
    for points, places in pieces:
        out.extend(points)
        offsets.extend(places)
    offsets.append(n)
    return out, offsets


def batches(table, s, backward=False):
    text, offsets = _prepare(table, s, backward)
    it = Iterator(table, text)
    result = []
    while True:
        start = it.pos
        c = it.next_code_point()
        if c < 0:
            break
        it.out = []
        it.append(c)
        if offsets is None:
            result.append((start, it.pos, it.out))
        else:
            result.append((offsets[start], offsets[it.pos], it.out))
    return result


def ces(table, s):
    result = []
    for _, _, batch in batches(table, s):
        result.extend(batch)
    return result


def halves(ce):
    p = ce >> 32
    lower = ce & 0xFFFFFFFF
    first = (p & 0xFFFF0000) | ((lower >> 16) & 0xFF00) | ((lower >> 8) & 0xFF)
    second = ((p & 0xFFFF) << 16) | ((lower >> 8) & 0xFF00) | (lower & 0x3F)
    return first, (second | CONTINUATION if second else 0)


def elements(table, s, backward=False):
    result = []
    for start, end, batch in batches(table, s, backward):
        low = start
        for ce in batch:
            first, second = halves(ce)
            result.append((first, low, end))
            low = end
            if second:
                result.append((second, end, end))
    return result

"""
Bookmark tables (SttbfBkmk, PlcfBkf, PlcfBkl) parser for DOC files.

MS-DOC: bookmark ``i`` is named by entry ``i`` of SttbfBkmk, starts at
CP ``i`` of PlcfBkf and ends at the PlcfBkl CP indexed by
``FBKF[i].ibkl``.  These are the "normal" bookmarks only (the ones a DOCX
carries as ``w:bookmarkStart`` / ``w:bookmarkEnd``); annotation and factoid
bookmarks live in other tables.
"""

import struct
from bisect import bisect_left, bisect_right
from typing import Iterable, NamedTuple

from aspose.words_foss import light_document_model as ldm

# MS-DOC STTB: a leading fExtend of 0xFFFF marks an extended STTB whose
# strings are UTF-16 with a 16-bit length (else 8-bit length, ANSI chars).
_STTB_EXTENDED = 0xFFFF
# MS-DOC PLCF / FBKF: each CP is 4 bytes; an FBKF is ibkl + bkc, 2 bytes each.
_CP_SIZE = 4
_FBKF_SIZE = 4


class BookmarkRange(NamedTuple):
    name: str
    cp_start: int
    cp_end: int


def parse_sttb(data: bytes) -> list[str]:
    """Strings of an MS-DOC STTB; the per-entry extra data is skipped."""
    if len(data) < 4:
        return []
    extended = struct.unpack_from("<H", data, 0)[0] == _STTB_EXTENDED
    pos = 2 if extended else 0
    c_data, cb_extra = struct.unpack_from("<HH", data, pos)
    pos += 4
    strings: list[str] = []
    for _ in range(c_data):
        if extended:
            if pos + 2 > len(data):
                break
            n = struct.unpack_from("<H", data, pos)[0]
            pos += 2
            strings.append(data[pos : pos + 2 * n].decode("utf-16-le", errors="replace"))
            pos += 2 * n
        else:
            if pos + 1 > len(data):
                break
            n = data[pos]
            pos += 1
            strings.append(data[pos : pos + n].decode("cp1252", errors="replace"))
            pos += n
        pos += cb_extra
    return strings


def _plcf_cps(data: bytes, count: int) -> list[int]:
    return [struct.unpack_from("<I", data, i * _CP_SIZE)[0] for i in range(count)]


def parse_bookmarks(
    table: bytes,
    fc_sttb: int,
    lcb_sttb: int,
    fc_bkf: int,
    lcb_bkf: int,
    fc_bkl: int,
    lcb_bkl: int,
) -> list[BookmarkRange]:
    """Return the document's bookmarks as (name, start CP, end CP)."""
    if not (lcb_sttb and lcb_bkf and lcb_bkl):
        return []
    names = parse_sttb(table[fc_sttb : fc_sttb + lcb_sttb])

    # PlcfBkf: n+1 CPs followed by n FBKF.
    bkf = table[fc_bkf : fc_bkf + lcb_bkf]
    n = (len(bkf) - _CP_SIZE) // (_CP_SIZE + _FBKF_SIZE)
    starts = _plcf_cps(bkf, n)
    ibkls = [
        struct.unpack_from("<H", bkf, (n + 1) * _CP_SIZE + i * _FBKF_SIZE)[0]
        for i in range(n)
    ]

    # PlcfBkl: CPs only (n+1, the last one is the end-of-text sentinel).
    bkl = table[fc_bkl : fc_bkl + lcb_bkl]
    ends = _plcf_cps(bkl, max(len(bkl) // _CP_SIZE - 1, 0))

    result: list[BookmarkRange] = []
    for i in range(min(n, len(names))):
        if not names[i] or ibkls[i] >= len(ends):
            continue
        result.append(BookmarkRange(names[i], starts[i], ends[ibkls[i]]))
    return result


class BookmarkMarks:
    """``BookmarkStart`` / ``BookmarkEnd`` LDM markers of one story, queued by CP.

    The body builder takes the markers of each paragraph as it builds it, so
    every marker is placed exactly once and in document order.  A marker at
    CP ``c`` stands before the character at ``c``.
    """

    def __init__(self, bookmarks: Iterable[BookmarkRange] = (), cp_start: int = 0, cp_end: int = 0) -> None:
        marks: list[tuple[int, int, object]] = []
        for bm in bookmarks:
            # A bookmark belongs to the story its start is in.  ``_GoBack`` is
            # skipped like the DOCX reader does (Word's hidden "last edit" mark).
            if not cp_start <= bm.cp_start < cp_end or bm.name.startswith("_GoBack"):
                continue
            end = max(bm.cp_end, bm.cp_start)
            # At one CP: ends of other bookmarks first, then starts, then the
            # end of an empty bookmark (which must follow its own start).
            marks.append((bm.cp_start, 1, ldm.FossBookmarkStart(name=bm.name)))
            marks.append((end, 2 if end == bm.cp_start else 0, ldm.FossBookmarkEnd(name=bm.name)))
        marks.sort(key=lambda m: (m[0], m[1]))
        self._cps = [m[0] for m in marks]
        self._nodes = [m[2] for m in marks]
        self._taken = [False] * len(marks)
        self._swept = 0  # every marker before this index is taken

    def take(self, lo: int, hi: int) -> list[tuple[int, object]]:
        """Remove and return the untaken markers with ``lo <= CP < hi`` as (CP, node)."""
        out: list[tuple[int, object]] = []
        i = bisect_left(self._cps, lo)
        while i < len(self._cps) and self._cps[i] < hi:
            if not self._taken[i]:
                self._taken[i] = True
                out.append((self._cps[i], self._nodes[i]))
            i += 1
        return out

    def take_before(self, hi: int) -> list:
        """Remove and return every untaken marker with CP < ``hi`` (nodes only)."""
        out = []
        i = self._swept
        while i < len(self._cps) and self._cps[i] < hi:
            if not self._taken[i]:
                self._taken[i] = True
                out.append(self._nodes[i])
            i += 1
        self._swept = i
        return out

    def cuts(self, lo: int, hi: int) -> list[int]:
        """CPs strictly inside ``(lo, hi)`` where an untaken marker stands."""
        i = bisect_right(self._cps, lo)
        out: list[int] = []
        while i < len(self._cps) and self._cps[i] < hi:
            if not self._taken[i] and (not out or out[-1] != self._cps[i]):
                out.append(self._cps[i])
            i += 1
        return out

"""XmlTextReader: skipping whitespace between tags; parsed tag shapes per reader."""
from __future__ import annotations

import weakref

from dotnet.encoding._fast_switch import enabled
from dotnet.xml._scanner import Scanner
from dotnet.xml.nametable import NameTable

SKIP = "_fast_skip_whitespace"
_WS = " \t\r\n"

# ids of readers with line breaks inside the root (pretty-printed parts); only for them consumers set SKIP.
GAPPY: set = set()
_GAPPY_LIMIT = 4096


def skip_whitespace_run(reader, token: str) -> bool:
    """Consume a whitespace run that ends at a tag without returning it as a node."""
    if token.strip(_WS):
        return False
    if not reader.__dict__.get(SKIP):
        if reader._level > 0 and ("\n" in token or "\r" in token):
            if len(GAPPY) >= _GAPPY_LIMIT:
                GAPPY.clear()
            GAPPY.add(id(reader))
        return False
    if reader._normalization:
        return False
    frames = reader._frames
    if len(frames) != 1:
        return False
    scanner = frames[0].scanner
    if type(scanner) is not Scanner:
        return False
    count = 0
    for queued_token in scanner._tokens:
        if queued_token[:1] == "<":
            if queued_token[1:2] in ("!", "?"):
                return False
            break
        if queued_token.strip(_WS):
            return False
        count += 1
    else:
        return False
    node_type = reader._whitespace_type()
    if node_type is None:
        return False
    line = scanner.start_line
    col = scanner.start_col
    reader._held_frame = 1
    reader._held_offset = scanner._offset - len(token)
    reader._held_line = line
    reader._held_col = col
    if count:
        parts = [token]
        for _ in range(count):
            parts.append(scanner.next())
        token = "".join(parts)
    reader._clear(node_type, line, col)
    reader._value = token
    return True


# id(reader) -> [reader ref, name table, namespaces, {(name, attribute names): shape}]
_SHAPES: dict = {}
_SHAPES_LIMIT = 4096
_x = None


def _bind() -> None:
    global _x
    from dotnet.xml import xmltextreader
    _x = xmltextreader


def _forget(key: int, ref) -> None:
    entry = _SHAPES.get(key)
    if entry is not None and entry[0] is ref:
        del _SHAPES[key]


def _shapes(reader) -> dict:
    key = id(reader)
    entry = _SHAPES.get(key)
    if entry is None or entry[0]() is not reader or entry[1] is not reader._nt or entry[2] != reader._namespaces:
        if len(_SHAPES) >= _SHAPES_LIMIT:
            _SHAPES.clear()
        entry = [weakref.ref(reader, lambda ref, key=key: _forget(key, ref)), reader._nt, reader._namespaces, {}]
        _SHAPES[key] = entry
    return entry[3]


def _predefined_refs_only(token: str) -> bool:
    predefined = _x._PREDEFINED
    return token.count("&") == sum(1 for m in _x._REF.finditer(token) if m.group(1) in predefined)


def parse_tag(reader, token: str, line: int, col: int) -> tuple:
    """``XmlTextReader._parse_tag``: names of a tag already parsed by this reader in the same shape are reused."""
    if _x is None:
        _bind()
    x = _x
    if type(reader._nt) is not NameTable or ("&" in token and not _predefined_refs_only(token)):
        return reader._parse_tag_port(token, line, col)
    found = x._NAME_END.search(token, 1)
    if found is None:
        return reader._parse_tag_port(token, line, col)
    end = found.start()
    items = x._ATTR.findall(token, end) if "=" in token else []
    key = (token[1:end], *[item[0] for item in items])
    shapes = _shapes(reader)
    shape = shapes.get(key)
    if shape is None:
        tag = reader._parse_tag_port(token, line, col)
        qname, prefix, local, _, specs, special, dups = tag
        ns = reader._namespaces
        atoms = tuple([(None if ns and ":" in s[0] else s[0], s[1], s[2]) for s in specs])
        if len(shapes) >= x._TAG_CACHE_SIZE:
            shapes.clear()
        shapes[key] = (qname, prefix, local, atoms, special, dups)
        return tag
    qname, prefix, local, atoms, special, dups = shape
    specs = tuple([(name if atom is None else atom, aprefix, alocal, raw, quote, "&" in raw)
                   for (atom, aprefix, alocal), (name, quote, raw) in zip(atoms, items)])
    tag = (qname, prefix, local, token.endswith("/>"), specs, special, dups)
    if len(token) <= x._TAG_CACHE_TOKEN:
        tags = reader._tags
        if len(tags) >= x._TAG_CACHE_SIZE:
            tags.clear()
        tags[token] = tag
    return tag

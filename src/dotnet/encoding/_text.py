import re

WIDE = re.compile("[\U00010000-\U0010ffff]")
SURROGATE = re.compile("[\ud800-\udfff]")
PAIR = re.compile("[\ud800-\udbff][\udc00-\udfff]")


def units_of(text):
    if isinstance(text, str):
        if WIDE.search(text) is None:
            return [ord(c) for c in text]
        out = []
        for c in text:
            o = ord(c)
            if o > 0xFFFF:
                o -= 0x10000
                out.append(0xD800 | (o >> 10))
                out.append(0xDC00 | (o & 0x3FF))
            else:
                out.append(o)
        return out
    out = []
    for c in text:
        out.extend(units_of(c))
    return out


def _joined(match):
    high, low = match.group()
    return chr(0x10000 + ((ord(high) - 0xD800) << 10) + ord(low) - 0xDC00)


def text_of(text):
    return PAIR.sub(_joined, text) if SURROGATE.search(text) else text


def text_of_units(units):
    return text_of("".join(map(chr, units)))


def _split(match):
    o = ord(match.group()) - 0x10000
    return chr(0xD800 | (o >> 10)) + chr(0xDC00 | (o & 0x3FF))


def unit_text(text):
    return WIDE.sub(_split, text) if WIDE.search(text) else text


def chars_of(text):
    if WIDE.search(text) is None:
        return list(text)
    return [chr(u) for u in units_of(text)]


def unit_count(text):
    return len(text) + len(WIDE.findall(text))


def byte_view(data):
    if isinstance(data, (bytes, bytearray)):
        return data
    return bytes(data)

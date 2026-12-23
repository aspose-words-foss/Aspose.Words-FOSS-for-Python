from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtochardictionary import StringToCharDictionary
    from aspose.foundation.common import formatterpal
    from dotnet.encoding import StringBuilder
else:
    StringToCharDictionary = _lazy_import(globals(), 'StringToCharDictionary', 'aspose.foundation.collections.auto.stringtochardictionary', 'StringToCharDictionary')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')

__named_entities: StringToCharDictionary = None


def _static_init() -> None:
    global __named_entities
    __named_entities = StringToCharDictionary()
    __named_entities.add("quot", '\u0022')
    __named_entities.add("amp", '\u0026')
    __named_entities.add("apos", '\u0027')
    __named_entities.add("lt", '\u003C')
    __named_entities.add("gt", '\u003E')


def expand(s: str) -> str:
    if s is None:
        return None

    if len(s) == 0:
        return s

    # C# Length and indexes count UTF-16 code units
    units = []
    for ch in s:
        code_point = ord(ch)
        if code_point > 0xFFFF:
            code_point -= 0x10000
            units.append(chr(0xD800 + (code_point >> 10)))
            units.append(chr(0xDC00 + (code_point & 0x3FF)))
        else:
            units.append(ch)

    sb = StringBuilder(len(units))
    in_entity = False
    entity = StringBuilder(10)
    max_entity_size = 8 + 1  # we add the # char

    for unit in units:
        if not in_entity:
            if unit == '&':
                in_entity = True
            else:
                sb.append(unit)
        else:
            if unit == ';':
                if entity.length == 0:
                    sb.append("&;")
                else:
                    if entity[0] == '#':
                        # It must be a numeric character reference.
                        try:
                            if entity[1] == 'x' or entity[1] == 'X':
                                # It must be a hex number.
                                hex_digits = entity.to_string(2, entity.length - 2)
                                code = formatterpal.parse_hex(hex_digits)
                                sb.append(chr(code & 0xFFFF))
                            else:
                                # It must be a decimal number.
                                dec_digits = entity.to_string(1, entity.length - 1)
                                code = formatterpal.parse_int(dec_digits)
                                sb.append(chr(code & 0xFFFF))
                        except Exception:
                            # Number cannot be parsed, just leave as is.
                            sb.append('&').append(entity).append(';')
                    else:
                        # named entity?
                        entity_char = __named_entities[entity.to_string()]
                        if StringToCharDictionary.is_null_substitute(entity_char):
                            # nope
                            sb.append('&').append(entity).append(';')
                        else:
                            # we found one
                            sb.append(entity_char)
                    entity.remove(0, entity.length)
                in_entity = False
            elif unit == '&':
                # new entity start without end, it was not an entity...
                sb.append('&').append(entity)
                entity.length = 0
            else:
                entity.append(unit)
                if entity.length > max_entity_size:
                    # unknown stuff, just don't touch it
                    in_entity = False
                    sb.append('&').append(entity)
                    entity.length = 0

    # finish the work
    if in_entity:
        sb.append('&').append(entity)

    return sb.to_string()


_static_init()
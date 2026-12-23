from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.charcase import CharCase
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
    from aspose.words_foss.model.fields.fieldcode.strings.richstringbehaviour import RichStringBehaviour
    from aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder import RichStringBuilder
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CharCase = _lazy_import(globals(), 'CharCase', 'aspose.foundation.base.charcase', 'CharCase')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    RichString = _lazy_import(globals(), 'RichString', 'aspose.words_foss.model.fields.fieldcode.strings.richstring', 'RichString')
    RichStringBehaviour = _lazy_import(globals(), 'RichStringBehaviour', 'aspose.words_foss.model.fields.fieldcode.strings.richstringbehaviour', 'RichStringBehaviour')
    RichStringBuilder = _lazy_import(globals(), 'RichStringBuilder', 'aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder', 'RichStringBuilder')


def capitalize_string(s: RichString) -> RichString:
    if s is None:
        raise ArgumentNullException("s")

    builder = RichStringBuilder(s)
    for i in range(builder.length):
        c = builder.get_internal(i)
        if not stringutil.is_word_break_char(c.to_system_char()):
            builder.set_internal(i, c.to_upper_internal())
            break

    return builder.to_rich_string()


def capitalize_words(s: RichString) -> RichString:
    if s is None:
        raise ArgumentNullException("s")

    is_inside_word = False
    # Use of StringBuilder seems to be simpler here. We can't use string.Split and string.Join
    # because different types and amount of whitespace is possible between words.
    builder = RichStringBuilder(s)

    for i in range(builder.length):
        c = builder.get_internal(i)
        if stringutil.is_word_break_char(c.to_system_char()):
            is_inside_word = False
        elif not is_inside_word:
            builder.set_internal(i, c.to_upper_internal())
            is_inside_word = True
        else:
            builder.set_internal(i, c.to_lower_internal())

    return builder.to_rich_string()


def format_char_case(s: RichString, charCase: CharCase) -> RichString:
    if charCase == CharCase.Upper:
        return s.to_upper_internal()
    if charCase == CharCase.Lower:
        return s.to_lower_internal()
    if charCase == CharCase.Caps:
        return capitalize_words(s)
    if charCase == CharCase.FirstCap:
        return capitalize_string(s)
    if charCase == CharCase.DbChar:
        return to_full_width(s)
    if charCase == CharCase.Default:
        return s
    raise InvalidOperationException("Unknown char case specified.")


def to_full_width(value: RichString) -> RichString:
    if RichStringBehaviour.is_null_or_empty_internal(value):
        return RichString.Empty

    converted = RichStringBuilder()
    for c in value:
        system_char = c.to_system_char()
        code = ord(system_char)

        if 0x20 < code < 0x7F:
            converted.append_internal(chr(0xFF00 | (code - 0x20)), c)
        elif code == 0x20:
            converted.append_internal(chr(0x3000), c)
        else:
            converted.append_internal(c)

    return converted.to_rich_string()
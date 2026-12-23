from dotnet.exceptions import IndexOutOfRangeException
from aspose.foundation.fonts.ps.pscmapentry import PsCMapEntry
from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric

__iso_latin_1_encoding: list[str] = [
    '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef',
    '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef',
    '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef',
    '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', 'space',
    'exclam', 'quotedbl', 'numbersign', 'dollar', 'percent', 'ampersand', 'quoteright', 'parenleft',
    'parenright', 'asterisk', 'plus', 'comma', 'minus', 'period', 'slash', 'zero', 'one', 'two',
    'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'colon', 'semicolon', 'less', 'equal',
    'greater', 'question', 'at', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'bracketleft', 'backslash',
    'bracketright', 'asciicircum', 'underscore', 'quoteleft', 'a', 'b', 'c', 'd', 'e', 'f', 'g',
    'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'braceleft', 'bar', 'braceright', 'asciitilde', '.notdef', '.notdef', '.notdef', '.notdef',
    '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', '.notdef',
    '.notdef', '.notdef', '.notdef', '.notdef', '.notdef', 'dotlessi', 'grave', 'acute',
    'circumflex', 'tilde', 'macron', 'breve', 'dotaccent', 'dieresis', '.notdef', 'ring', 'cedilla',
    '.notdef', 'hungarumlaut', 'ogonek', 'caron', 'space', 'exclamdown', 'cent', 'sterling',
    'currency', 'yen', 'brokenbar', 'section', 'dieresis', 'copyright', 'ordfeminine',
    'guillemotleft', 'logicalnot', 'hyphen', 'registered', 'macron', 'degree', 'plusminus',
    'twosuperior', 'threesuperior', 'acute', 'mu', 'paragraph', 'periodcentered', 'cedilla',
    'onesuperior', 'ordmasculine', 'guillemotright', 'onequarter', 'onehalf', 'threequarters',
    'questiondown', 'Agrave', 'Aacute', 'Acircumflex', 'Atilde', 'Adieresis', 'Aring', 'AE',
    'Ccedilla', 'Egrave', 'Eacute', 'Ecircumflex', 'Edieresis', 'Igrave', 'Iacute', 'Icircumflex',
    'Idieresis', 'Eth', 'Ntilde', 'Ograve', 'Oacute', 'Ocircumflex', 'Otilde', 'Odieresis',
    'multiply', 'Oslash', 'Ugrave', 'Uacute', 'Ucircumflex', 'Udieresis', 'Yacute', 'Thorn',
    'germandbls', 'agrave', 'aacute', 'acircumflex', 'atilde', 'adieresis', 'aring', 'ae',
    'ccedilla', 'egrave', 'eacute', 'ecircumflex', 'edieresis', 'igrave', 'iacute', 'icircumflex',
    'idieresis', 'eth', 'ntilde', 'ograve', 'oacute', 'ocircumflex', 'otilde', 'odieresis',
    'divide', 'oslash', 'ugrave', 'uacute', 'ucircumflex', 'udieresis', 'yacute', 'thorn',
    'ydieresis',
]


def get_glyph_name(glyphCode: int) -> str:
    # Generate glyph names.
    if glyphCode == 0 or glyphCode == 0xffff:
        return ".notdef"

    if is_iso_latin_glyph(glyphCode):
        # C# raises on a negative array index as well
        if not 0 <= glyphCode < len(__iso_latin_1_encoding):
            raise IndexOutOfRangeException()
        return __iso_latin_1_encoding[glyphCode]
    return "uni" + format(glyphCode & 0xFFFFFFFF, "04X")


def get_used_indices(usedChars: SortedIntegerListGeneric[int]) -> list[PsCMapEntry]:
    indices = [None] * usedChars.count

    for i in range(usedChars.count):
        entry = PsCMapEntry(usedChars.get_key(i), usedChars.get_by_index(i))
        indices[i] = entry

    indices.sort()
    return indices


def is_iso_latin_glyph(glyphCode: int) -> bool:
    return glyphCode < len(__iso_latin_1_encoding)
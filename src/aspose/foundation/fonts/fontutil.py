import threading

from aspose.foundation.base import arrayutil
from aspose.foundation.io import streamutil
from aspose.foundation.base import stringutil
from aspose.foundation.common import systempal
from dotnet.encoding import Encoding, StringBuilder
from dotnet.exceptions import ArgumentException
from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
from aspose.foundation.fonts.ifontprovider import IFontProvider
from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
from aspose.foundation.fonts.memoryfontdata import MemoryFontData
from aspose.foundation.fonts.physicalfontdata import PhysicalFontData
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
from aspose.foundation.collections.auto.stringtostringdictionary import StringToStringDictionary
from aspose.foundation.fonts.truetype.ttfont import TTFont

RtfDefaultFontSize: int = 24
DefaultCharset: int = 1
AnsiCharset: int = 0
UndefinedCharset: int = -1
__min_allowed_font_size: int = 2
__common_system_fonts: list[str] = ["Arial", "Times New Roman", "Courier New", "Symbol", "Wingdings"]
__monospaced_fonts: list[str] = ["Consolas", "Courier New", "Lucida Console", "DotumChe"]
__fonts_allowing_kerning_to_disable_hanging_punctuation: list[str] = [
    "Times New Roman", "Verdana", "Calibri", "Calibri Light", "Arial", "Arabic Typesetting", "Cambria",
]
__font_subscript_offset_factors: dict[str, float] = None
__default_font_subscript_offset_factor: float = 0.15
__default_font_superscript_offset_factor: float = -0.303
__lock_subscript_factor: threading.RLock = threading.RLock()
__charset_from_code_page: IntToIntDictionary = IntToIntDictionary()
__charset_iana_name_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__suffix_charset_map: StringToIntDictionary = StringToIntDictionary()
__font_substitutes_cache: StringToStringDictionary = None
MtxEncodeSizeLimit: int = 4 * (1024 * 1024)  # 4 Mb.
FullEmbedSizeLimit: int = 4 * (1024 * 1024)  # 4 Mb.
__east_asian_fonts: list[str] = ["ＭＳ ゴシック", "맑은 고딕", "宋体", "新細明體", "ＭＳ 明朝", "SimSun"]


def _static_init() -> None:
    fill_charset_from_code_page_map()
    fill_charset_iana_name_map()
    fill_suffix_charset_map()
    fill_font_substitutes_cache()


def charset_by_iana_name(ianaName: str) -> int:
    if stringutil.has_chars(ianaName):
        charset = __charset_iana_name_map.try_get_value(ianaName)
        if not StringToIntBidirectionalMap.is_null_substitute(charset):
            return charset

        # Leave this just in case. MS Word can read both ks_c-5601-1987 and ks_c_5601-1987.
        encoding = try_get_encoding(ianaName)
        if encoding is not None:
            return charset_from_code_page(encoding.windows_code_page)

    return UndefinedCharset


def charset_from_code_page(codePage: int) -> int:
    val = __charset_from_code_page[codePage]
    if not IntToIntDictionary.is_null_substitute(val):
        return val

    # Zero it is ANSI charset. MS Word 2013 writes it by default upon writing strict OOXML.
    return 0


def charset_from_font_name(fontName: str) -> int:
    # Charset suffixes comparison is case sensitive.
    suffix = fontName[fontName.rfind(" ") + 1:]

    if __suffix_charset_map.contains_key(suffix):
        return __suffix_charset_map[suffix]

    upper = suffix.upper()
    if upper == "BATANG":
        return 129
    if upper == "明朝":
        return 128
    return UndefinedCharset


def fill_charset_from_code_page_map() -> None:
    # ANSI charset.
    __charset_from_code_page.add(1252, 0)
    # SHIFTJIS charset.
    __charset_from_code_page.add(932, 128)
    # HANGUL charset.
    __charset_from_code_page.add(949, 129)
    # GB2312 charset.
    __charset_from_code_page.add(936, 134)
    # CHINESEBIG5 charset.
    __charset_from_code_page.add(950, 136)
    # GREEK charset.
    __charset_from_code_page.add(1253, 161)
    # TURKISH charset.
    __charset_from_code_page.add(1254, 162)
    # Vietnamese charset.
    __charset_from_code_page.add(1258, 163)
    # HEBREW charset.
    __charset_from_code_page.add(1255, 177)
    # ARABIC charset.
    __charset_from_code_page.add(1256, 178)
    # BALTIC charset.
    __charset_from_code_page.add(1257, 186)
    # RUSSIAN charset.
    __charset_from_code_page.add(1251, 204)
    # THAI charset.
    __charset_from_code_page.add(874, 222)
    # EE charset.
    __charset_from_code_page.add(1250, 238)


def fill_charset_iana_name_map() -> None:
    # ANSI charset.
    __charset_iana_name_map.add_entry(0, "iso-8859-1")
    # Default charset (1) is skipped now. MS Word converts it to system default charset.
    # Symbol charset (2) is skipped. MS Word does not write charset for such font.
    # Macintosh (Standard Roman) charset.
    __charset_iana_name_map.add_entry(0x4D, "macintosh")
    # SHIFTJIS charset.
    __charset_iana_name_map.add_entry(0x80, "shift_jis")
    # HANGUL charset.
    __charset_iana_name_map.add_entry(0x81, "ks_c-5601-1987")
    # Johab charset. IANA name is taken from section 21.1.2.3.1 of ISO/IEC 29500:1.
    __charset_iana_name_map.add_entry(0x82, "KS C-5601-1992")
    # GB2312 charset.
    __charset_iana_name_map.add_entry(0x86, "GBK")
    # CHINESEBIG5 charset.
    __charset_iana_name_map.add_entry(0x88, "Big5")
    # GREEK charset.
    __charset_iana_name_map.add_entry(0xA1, "windows-1253")
    # TURKISH charset.
    __charset_iana_name_map.add_entry(0xA2, "iso-8859-9")
    # Vietnamese charset.
    __charset_iana_name_map.add_entry(0xA3, "windows-1258")
    # HEBREW charset.
    __charset_iana_name_map.add_entry(0xB1, "windows-1255")
    # ARABIC charset.
    __charset_iana_name_map.add_entry(0xB2, "windows-1256")
    # BALTIC charset.
    __charset_iana_name_map.add_entry(0xBA, "windows-1257")
    # RUSSIAN charset.
    __charset_iana_name_map.add_entry(0xCC, "windows-1251")
    # THAI charset.
    __charset_iana_name_map.add_entry(0xDE, "windows-874")
    # EE charset.
    __charset_iana_name_map.add_entry(0xEE, "windows-1250")
    # OEM charset (0xFF) is skipped.


def fill_font_substitutes_cache() -> None:
    global __font_substitutes_cache
    __font_substitutes_cache = StringToStringDictionary(False)

    # Well known font substitutes, checked before the embedded font and AltName.
    __font_substitutes_cache.add("Courier", "Courier New")
    __font_substitutes_cache.add("David Transparent", "David")
    __font_substitutes_cache.add("Fixed Miriam Transparent", "Miriam Fixed")
    __font_substitutes_cache.add("Miriam Transparent", "Miriam")
    __font_substitutes_cache.add("Rod Transparent", "Rod")
    __font_substitutes_cache.add("Times", "Times New Roman")


def fill_suffix_charset_map() -> None:
    __suffix_charset_map.add("(Arabic)", 178)
    __suffix_charset_map.add("CE", 238)
    __suffix_charset_map.add("Cyr", 204)
    __suffix_charset_map.add("(Vietnamese)", 163)
    __suffix_charset_map.add("Western", 0)
    __suffix_charset_map.add("(Hebrew)", 177)
    __suffix_charset_map.add("Tur", 162)
    __suffix_charset_map.add("Greek", 161)
    __suffix_charset_map.add("Baltic", 186)
    __suffix_charset_map.add("(Thai)", 222)
    # WORDSNET-28233 Added suffix for Japanese fonts.
    __suffix_charset_map.add("JP", 128)


def font_substitutes_cache() -> StringToStringDictionary:
    return __font_substitutes_cache


def iana_name_by_charset(charset: int) -> str:
    return __charset_iana_name_map.get_value(charset, "")


def initialize_subscript_factors() -> None:
    global __font_subscript_offset_factors
    if __font_subscript_offset_factors is None:
        with __lock_subscript_factor:
            if __font_subscript_offset_factors is None:
                __font_subscript_offset_factors = {}
                __font_subscript_offset_factors["Arial"] = 0.07
                __font_subscript_offset_factors["Courier New"] = 0.105
                __font_subscript_offset_factors["SimSun"] = 0.065
                __font_subscript_offset_factors["Calibri"] = 0.1


def is_asian_font(fontProvider: IFontProvider, fontName: str) -> bool:
    # WORDSNET-26956 First check if this is well-known EastAsian font.
    if arrayutil.contains(__east_asian_fonts, fontName):
        return True

    font = fontProvider.fetch_tt_font(fontName, FontStyle.Regular)
    return font.is_cjk_metrics


def is_common_system_font(fontName: str) -> bool:
    return fontName in __common_system_fonts


def is_monospaced_font(fontName: str) -> bool:
    return fontName in __monospaced_fonts


def is_postscript_char_allowed(c: str) -> bool:
    return (33 <= ord(c) <= 126
            and c not in ("[", "]", "(", ")", "{", "}", "<", ">", "/", "%"))


def is_private_unicode(c: str) -> bool:
    return 0xF020 <= ord(c) <= 0xF0FF


def is_symbol(c: str) -> bool:
    return 0x0020 <= ord(c) <= 0x00FF


def is_symbolic(fontName: str) -> bool:
    # WORDSNET-20983 Segoe UI Symbol and WORDSNET-26687 Noto Sans Symbols are not symbolic.
    if fontName.upper() == "SEGOE UI SYMBOL":
        return False
    if fontName.upper() == "NOTO SANS SYMBOLS":
        return False

    return ("Symbol" in fontName or "Webdings" in fontName
            or "Wingdings" in fontName or "Dingbats" in fontName)


def load_last_resort_font_from_resources() -> TTFont:
    from aspose.foundation.fonts.truetype.ttfontbuilder import TTFontBuilder

    with systempal.fetch_resource_stream("Aspose.Resources.Fanwood.ttf") as stream:
        data = streamutil.copy_stream_to_byte_array(stream)
        return TTFontBuilder.read(PhysicalFontData(MemoryFontData(data)))


def resolve_charset(ianaName: str, fontName: str) -> int:
    # Try to resolve by IANA.
    charset = charset_by_iana_name(ianaName)
    if charset != UndefinedCharset:
        return charset

    # Try to resolve by font name.
    return charset_from_font_name(fontName)


def symbol_to_unicode(c: str) -> str:
    return chr(ord(c) + 0xF000) if is_symbol(c) else c


def trim_family_name_for_gdi(familyName: str) -> str:
    max_gdi_family_name_length = 31
    # Length and Substring count UTF-16 code units; a non-BMP character is two of them.
    if sum(2 if ord(ch) > 0xFFFF else 1 for ch in familyName) <= max_gdi_family_name_length:
        return familyName
    kept: list[str] = []
    units = 0
    for ch in familyName:
        if units == max_gdi_family_name_length:
            break
        code = ord(ch)
        if code <= 0xFFFF:
            kept.append(ch)
            units += 1
        elif units + 2 > max_gdi_family_name_length:
            # The cut falls inside the pair: only its high surrogate is kept.
            kept.append(chr(0xD800 + ((code - 0x10000) >> 10)))
            break
        else:
            kept.append(ch)
            units += 2
    return "".join(kept)


def try_get_encoding(ianaName: str) -> Encoding:
    try:
        return Encoding.get_encoding(ianaName)
    except ArgumentException:
        return None


def unicode_to_symbol(c: str) -> str:
    return chr(ord(c) - 0xF000) if is_private_unicode(c) else c


def validate_postscript_name(postscriptName: str) -> str:
    builder = StringBuilder()
    for c in postscriptName:
        if is_postscript_char_allowed(c):
            builder.append(c)
    return builder.to_string()


def wingding_to_unicode(c: str) -> str:
    # The C# case label is the private-use character U+F0FC (Wingdings check mark).
    if c == "\uf0fc":
        return "\u2713"
    return c


_static_init()
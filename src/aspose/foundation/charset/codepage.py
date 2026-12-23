from aspose.foundation.base import arrayutil
from aspose.foundation.base import language
from dotnet.encoding import Encoding
from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric

SymbolCharSet: int = 2
HebrewCharSet: int = 177
ArabicCharSet: int = 178
DosLatinUSCodePage: int = 437
DosLatin1CodePage: int = 850
CodePageUtf16: int = 1200
CodePageUtf16BE: int = 1201
WindowsLatin1CodePage: int = 1252
HebrewCodePage: int = 1255
ArabicCodePage: int = 1256
MacintoshRomanCodePage: int = 10000
CodePageUtf32: int = 12000
CodePageUtf32BE: int = 12001
CodePageUtf7: int = 65000
CodePageUtf8: int = 65001
WindowsJapaneseShiftJis: int = 932
OfficialChineseGb18030: int = 54936
WindowsChineseGb2312: int = 936
WindowsKoreanKs_c_5601_1987: int = 949
WindowsCyrillic1251: int = 1251
OldCyrillicKOI8R: int = 20866
Unknown: int = -2147483648

Utf7Bom: list[int] = [0x2B, 0x2F, 0x76, 0x38, 0x2D]
Utf8Bom: list[int] = [0xEF, 0xBB, 0xBF]
Utf16LeBom: list[int] = [0xFF, 0xFE]
Utf16BeBom: list[int] = [0xFE, 0xFF]
Utf32LeBom: list[int] = [0xFF, 0xFE, 0x00, 0x00]
Utf32BeBom: list[int] = [0x00, 0x00, 0xFE, 0xFF]

__char_set_map: SortedIntegerListGeneric[int] = SortedIntegerListGeneric()
__single_byte_encodings: HashSetGeneric[int] = HashSetGeneric()
# C# keys this dictionary by the byte[] object itself; a Python list cannot be
# a dict key, so each BOM is keyed by its bytes.
__bom_to_code_page: dict[bytes, int] = {}


def char_set_to_code_page(charSet: int, defaultCodePage: int) -> int:
    if __char_set_map.contains_key(charSet):
        return __char_set_map[charSet]
    return defaultCodePage


def get_bom(buffer: list[int]) -> list[int]:
    for known_bom in __bom_to_code_page:
        known = list(known_bom)
        if arrayutil.compare_bytes(known, buffer, len(known)):
            return known
    return arrayutil.EmptyByteArray


def get_by_bom(bom: list[int]) -> int:
    if arrayutil.has_data(bom):
        for known_bom, code_page in __bom_to_code_page.items():
            known = list(known_bom)
            if arrayutil.compare_bytes(bom, known, len(known)):
                return code_page
    return Unknown


def is_known_single_byte_encoding(encoding: Encoding) -> bool:
    return __single_byte_encodings.contains(encoding.code_page)


def is_right_to_left(codePage: int) -> bool:
    return codePage == HebrewCodePage or codePage == ArabicCodePage


def is_right_to_left_charset(charset: int) -> bool:
    return charset == HebrewCharSet or charset == ArabicCharSet


def lid_to_code_page(lid: int) -> int:
    if lid in (language.Language.Hebrew, language.Language.HebrewIsrael):
        return 1255
    if lid == language.Language.RussianRussia:
        return WindowsCyrillic1251
    if lid == language.Language.GreekGreece:
        return 1253
    # Default code page we used to read non Unicode text.
    return 1252


def _static_init() -> None:
    # Source: Word2007RTFSpec1.9.1.docx
    __char_set_map.add(0, WindowsLatin1CodePage)  # ANSI
    # There is no such code page in .NET. Use UnicodeToSymbol and SymbolToUnicode instead.
    # __char_set_map.add(SymbolCharSet, 42)  # Symbol
    __char_set_map.add(77, MacintoshRomanCodePage)  # Mac Roman
    __char_set_map.add(78, 10001)  # Mac Shift Jis
    __char_set_map.add(79, 10003)  # Mac Hangul
    __char_set_map.add(80, 10008)  # Mac GB2312
    __char_set_map.add(81, 10002)  # Mac Big5
    __char_set_map.add(83, 10005)  # Mac Hebrew
    __char_set_map.add(84, 10004)  # Mac Arabic
    __char_set_map.add(85, 10006)  # Mac Greek
    __char_set_map.add(86, 10081)  # Mac Turkish
    __char_set_map.add(87, 10021)  # Mac Thai
    __char_set_map.add(88, 10029)  # Mac East Europe
    __char_set_map.add(89, 10007)  # Mac Russian
    __char_set_map.add(128, WindowsJapaneseShiftJis)  # Shift JIS
    __char_set_map.add(129, 949)  # Hangul
    __char_set_map.add(130, 1361)  # Johab
    __char_set_map.add(134, 936)  # GB2312
    __char_set_map.add(136, 950)  # Big5
    __char_set_map.add(161, 1253)  # Greek
    __char_set_map.add(162, 1254)  # Turkish
    __char_set_map.add(163, 1258)  # Vietnamese
    __char_set_map.add(177, HebrewCodePage)  # Hebrew
    __char_set_map.add(178, ArabicCodePage)  # Arabic
    __char_set_map.add(186, 1257)  # Baltic
    __char_set_map.add(204, 1251)  # Russian
    __char_set_map.add(222, 874)  # Thai
    __char_set_map.add(238, 1250)  # Eastern European
    __char_set_map.add(254, DosLatinUSCodePage)  # PC 437
    __char_set_map.add(255, DosLatin1CodePage)  # OEM
    __char_set_map.add(65535, CodePageUtf16)

    # The following list is obtained using Encoding.GetEncodings() method.
    # Also the list of encodings with IsSinleByte flag available on MSDN
    # http://msdn.microsoft.com/en-us/library/system.text.encoding.issinglebyte.aspx
    __single_byte_encodings.add(37)
    __single_byte_encodings.add(437)
    __single_byte_encodings.add(500)
    __single_byte_encodings.add(708)
    __single_byte_encodings.add(720)
    __single_byte_encodings.add(737)
    __single_byte_encodings.add(775)
    __single_byte_encodings.add(850)
    __single_byte_encodings.add(852)
    __single_byte_encodings.add(855)
    __single_byte_encodings.add(857)
    __single_byte_encodings.add(858)
    __single_byte_encodings.add(860)
    __single_byte_encodings.add(861)
    __single_byte_encodings.add(862)
    __single_byte_encodings.add(863)
    __single_byte_encodings.add(864)
    __single_byte_encodings.add(865)
    __single_byte_encodings.add(866)
    __single_byte_encodings.add(869)
    __single_byte_encodings.add(870)
    __single_byte_encodings.add(874)
    __single_byte_encodings.add(875)
    __single_byte_encodings.add(1026)
    __single_byte_encodings.add(1047)
    __single_byte_encodings.add(1140)
    __single_byte_encodings.add(1141)
    __single_byte_encodings.add(1142)
    __single_byte_encodings.add(1143)
    __single_byte_encodings.add(1144)
    __single_byte_encodings.add(1145)
    __single_byte_encodings.add(1146)
    __single_byte_encodings.add(1147)
    __single_byte_encodings.add(1148)
    __single_byte_encodings.add(1149)
    __single_byte_encodings.add(1250)
    __single_byte_encodings.add(1251)
    __single_byte_encodings.add(1252)
    __single_byte_encodings.add(1253)
    __single_byte_encodings.add(1254)
    __single_byte_encodings.add(1255)
    __single_byte_encodings.add(1256)
    __single_byte_encodings.add(1257)
    __single_byte_encodings.add(1258)
    __single_byte_encodings.add(10000)
    __single_byte_encodings.add(10004)
    __single_byte_encodings.add(10005)
    __single_byte_encodings.add(10006)
    __single_byte_encodings.add(10007)
    __single_byte_encodings.add(10010)
    __single_byte_encodings.add(10017)
    __single_byte_encodings.add(10021)
    __single_byte_encodings.add(10029)
    __single_byte_encodings.add(10079)
    __single_byte_encodings.add(10081)
    __single_byte_encodings.add(10082)
    __single_byte_encodings.add(20105)
    __single_byte_encodings.add(20106)
    __single_byte_encodings.add(20107)
    __single_byte_encodings.add(20108)
    __single_byte_encodings.add(20127)
    __single_byte_encodings.add(20269)
    __single_byte_encodings.add(20273)
    __single_byte_encodings.add(20277)
    __single_byte_encodings.add(20278)
    __single_byte_encodings.add(20280)
    __single_byte_encodings.add(20284)
    __single_byte_encodings.add(20285)
    __single_byte_encodings.add(20290)
    __single_byte_encodings.add(20297)
    __single_byte_encodings.add(20420)
    __single_byte_encodings.add(20423)
    __single_byte_encodings.add(20424)
    __single_byte_encodings.add(20833)
    __single_byte_encodings.add(20838)
    __single_byte_encodings.add(20866)
    __single_byte_encodings.add(20871)
    __single_byte_encodings.add(20880)
    __single_byte_encodings.add(20905)
    __single_byte_encodings.add(20924)
    __single_byte_encodings.add(21025)
    __single_byte_encodings.add(21866)
    __single_byte_encodings.add(28591)
    __single_byte_encodings.add(28592)
    __single_byte_encodings.add(28593)
    __single_byte_encodings.add(28594)
    __single_byte_encodings.add(28595)
    __single_byte_encodings.add(28596)
    __single_byte_encodings.add(28597)
    __single_byte_encodings.add(28598)
    __single_byte_encodings.add(28599)
    __single_byte_encodings.add(28603)
    __single_byte_encodings.add(28605)
    __single_byte_encodings.add(29001)
    __single_byte_encodings.add(38598)

    # The order is important for correct BOM detection.
    __bom_to_code_page[bytes(Utf8Bom)] = CodePageUtf8
    __bom_to_code_page[bytes(Utf7Bom)] = CodePageUtf7
    __bom_to_code_page[bytes(Utf32LeBom)] = CodePageUtf32
    __bom_to_code_page[bytes(Utf32BeBom)] = CodePageUtf32BE
    __bom_to_code_page[bytes(Utf16LeBom)] = CodePageUtf16
    __bom_to_code_page[bytes(Utf16BeBom)] = CodePageUtf16BE


_static_init()
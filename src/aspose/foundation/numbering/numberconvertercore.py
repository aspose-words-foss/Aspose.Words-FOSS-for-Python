from aspose.foundation.numbering.numberconvertercore_partial_part_1 import number_to_localized_string, number_to_string, to_uppercase_letter
from aspose.foundation.common import formatterpal
from aspose.foundation.numbering import greeknumber
from aspose.foundation.numbering import groupsplitter
from aspose.foundation.base import language as language_mod
from aspose.foundation.numbering import numberstylecore
from aspose.foundation.base import stringutil
from dotnet.encoding import StringBuilder
from dotnet.globalization import CultureInfo, NumberFormatting
from aspose.foundation.base.language import Language
from aspose.foundation.numbering.numberstylecore import NumberStyleCore

__roman_digits: list[list[str]] = [
    ['', 'i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix'],
    ['', 'x', 'xx', 'xxx', 'xl', 'l', 'lx', 'lxx', 'lxxx', 'xc'],
    ['', 'c', 'cc', 'ccc', 'cd', 'd', 'dc', 'dcc', 'dccc', 'cm'],
]
__roman_thousand: str = 'm'
__arabic_alpha: str = "أبتثجحخدذرزسشصضطظعغفقكلمنهوي"
__arabic_abjad: str = "أبجدهوزحطيكلمنسعفصقرشتثخذضغظ"
__alphabet_length: int = 26
__max_excel_column_name_length: int = 7
__invalid_column_index: int = -1


def get_alphabet_letters(language: Language) -> str:
    if language == language_mod.Language.RussianRussia:
        return "абвгдежзиклмнопрстуфхцчшщыэюя"
    if language == language_mod.Language.TurkishTurkey:
        return "abcçdefgğhıijklmnoöprsştuüvyz"
    if language == language_mod.Language.Thai:
        # Thai letters, which used in the Word lists.
        return "กขคงจฉชซฌญฎฏฐฑฒณดตถทธนบปผฝพฟภมยรลวศษสหฬอฮ"
    if language == language_mod.Language.SwedishSweden:
        return "abcdefghijklmnopqrstuvwxyzåäö"
    # Return English by default.
    return "abcdefghijklmnopqrstuvwxyz"


def get_cycled_value(value: int) -> int:
    # C# % takes the sign of the dividend, so a value below 1 gives a negative rest.
    rest = abs(value - 1) % 392
    if value - 1 < 0:
        rest = -rest
    return rest + 1


def parse_excel_column_name(text: str) -> int:
    # WORDSNET-6456 Instead of throwing exception we return a negative value as error indication.
    # This is needed to mimic Word's behavior.
    if not stringutil.has_chars(text):
        return __invalid_column_index
    # C# counts and indexes UTF-16 code units, so the text is taken as those.
    data = text.encode("utf-16-le", "surrogatepass")
    units = [chr(data[k] | (data[k + 1] << 8)) for k in range(0, len(data), 2)]
    if len(units) > __max_excel_column_name_length:
        return __invalid_column_index
    result = 0
    for i in range(len(units) - 1):
        result += stringutil.letter_to_int(units[i]) + 1
        result *= __alphabet_length
    result += stringutil.letter_to_int(units[len(units) - 1])
    if result > 2147483647:
        return __invalid_column_index
    return ((result + 2147483648) & 0xFFFFFFFF) - 2147483648


def to_alphabet_core(value: int, alphabet: str) -> str:
    # WORDSNET-5451 Do not throw here but simply return an empty string.
    if value < 1:
        return ""
    if value > 2147483647:
        return ""
    int_value = value - 1
    # int_value is not negative here, so floor division and truncation agree.
    repeat = int_value // len(alphabet)
    pos_in_alphabet = int_value - repeat * len(alphabet)
    return alphabet[pos_in_alphabet] * (repeat + 1)


def to_arabic(value: int) -> str:
    return NumberFormatting.int64(value)


def to_arabic_alpha_or_abjad(value: int, style: NumberStyleCore) -> str:
    if value <= 0:
        return ""
    digits = __arabic_alpha if style == numberstylecore.NumberStyleCore.Arabic1 else __arabic_abjad
    cycled_value = get_cycled_value(value) - 1
    return digits[cycled_value % len(digits)] * (cycled_value // len(digits) + 1)


def to_arabic_full_width(value: int) -> str:
    digits = groupsplitter.split_to_groups(value, 1)
    string_builder = StringBuilder()
    # The 'Fullwidth Digit Zero' char has Unicode code 0xFF10.
    for i in range(len(digits) - 1, -1, -1):
        string_builder.append(chr((0xFF10 + digits[i]) & 0xFFFF))
    return string_builder.to_string()


def to_chicago_manual_of_style(value: int) -> str:
    return to_alphabet_core(value, "*†‡§")


def to_decimal_enclosed_circle_chinese(value: int) -> str:
    # Identical to decimalEnclosedCircle.
    return to_number_in_circle(value)


def to_decimal_enclosed_fullstop(value: int) -> str:
    # The numbers 1-20 are represented with Unicode characters U+2488 to U+249B respectively.
    return to_unicode_character(value, 0x2488, 0x249B)


def to_decimal_enclosed_paren(value: int) -> str:
    # The numbers 1-20 are represented with Unicode characters U+2474 to U+2487 respectively.
    return to_unicode_character(value, 0x2474, 0x2487)


def to_excel_column_name(value: int) -> str:
    # WORDSNET-6456 Instead of throwing an exception, we return a null, and process it in the appropriate places.
    # This is needed to mimic Word's behavior.
    if value < 0:
        return None
    pos = __max_excel_column_name_length
    string_builder = StringBuilder("FXSHRXX")
    while value >= 0:
        pos -= 1
        string_builder[pos] = chr((value % __alphabet_length + ord('A')) & 0xFFFF)
        value = value // __alphabet_length - 1
    return string_builder.to_string(pos, __max_excel_column_name_length - pos)


def to_hex(value: int) -> str:
    if -2147483648 <= value <= 2147483647:
        return formatterpal.int_to_str_x(value)
    return formatterpal.int_64_to_str_x(value)


def to_ideograph_enclosed_circle(value: int) -> str:
    # The numbers 1-10 are represented with Unicode characters U+3220 to U+3229 respectively.
    return to_unicode_character(value, 0x3220, 0x3229)


def to_lowercase_letter(value: int, language: Language) -> str:
    if language == language_mod.Language.GreekGreece:
        return greeknumber.to_greek(value)
    # By default return repeated letters of a specified language.
    alphabet = get_alphabet_letters(language)
    return to_alphabet_core(value, alphabet)


def to_lowercase_roman(value: int) -> str:
    thousands = groupsplitter.split_to_groups(value, 3)
    string_builder = StringBuilder()
    if len(thousands) > 1:
        for _ in range(thousands[1]):
            string_builder.append(__roman_thousand)
    digits = groupsplitter.split_to_groups(thousands[0], 1)
    for i in range(len(digits) - 1, -1, -1):
        string_builder.append(__roman_digits[i][digits[i]])
    return string_builder.to_string()


def to_number_in_circle(value: int) -> str:
    return to_unicode_character(value, 0x2460, 0x2473)


def to_number_in_dash(value: int) -> str:
    return "- " + NumberFormatting.int64(value) + " -"


def to_unicode_character(value: int, minCharCode: int, maxCharCode: int) -> str:
    value_char_code = value - 1 + minCharCode
    if value_char_code >= minCharCode and value_char_code <= maxCharCode:
        return chr(value_char_code & 0xFFFF)
    return to_arabic(value)


def to_uppercase_roman(value: int) -> str:
    # We use the invariant version of ToUpper here, because this method must be locale-insensitive.
    return CultureInfo.invariant_culture.text_info.to_upper(to_lowercase_roman(value))
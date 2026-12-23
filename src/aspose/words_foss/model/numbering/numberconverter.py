from __future__ import annotations

from typing import overload

from aspose.foundation.base.language import Language
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.numbering import numberconvertercore
    from aspose.foundation.numbering.numberstylecore import NumberStyleCore
    from dotnet.exceptions import ArgumentException
    from dotnet.globalization import CharUnicodeInfo
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import UnicodeCategory
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    numberconvertercore = _lazy_import(globals(), 'numberconvertercore', 'aspose.foundation.numbering', 'numberconvertercore')
    NumberStyleCore = _lazy_import(globals(), 'NumberStyleCore', 'aspose.foundation.numbering.numberstylecore', 'NumberStyleCore')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    CharUnicodeInfo = _lazy_import(globals(), 'CharUnicodeInfo', 'dotnet.globalization', 'CharUnicodeInfo')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    UnicodeCategory = _lazy_import(globals(), 'UnicodeCategory', 'dotnet.globalization', 'UnicodeCategory')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')


def get_language(customNumberStyle: str) -> Language:
    if customNumberStyle in ("A, Ç, Ĝ, ...", "a, ç, ĝ, ..."):
        return Language.TurkishTurkey
    if customNumberStyle in ("Α, Β, Γ, ...", "α, β, γ, ..."):
        return Language.GreekGreece
    return Language.EnglishUS


@overload
def number_to_localized_string(value: int, numberStyle: NumberStyle, customNumberStyle: str, isFirstLetterUppercase: bool, localeId: int, /) -> str: ...
@overload
def number_to_localized_string(value: int, numberStyle: NumberStyle, isFirstLetterUppercase: bool, /) -> str: ...
@overload
def number_to_localized_string(value: int, numberStyle: NumberStyle, isFirstLetterUppercase: bool, localeId: int, /) -> str: ...
def number_to_localized_string(value: int, numberStyle: NumberStyle, customNumberStyle: str | bool, isFirstLetterUppercase: bool | int = ..., localeId: int = ..., /) -> str:
    # The string form takes all five arguments. The other two forms start at
    # customNumberStyle, which is then the bool; their custom style is "".
    if isinstance(customNumberStyle, str):
        custom = customNumberStyle
        first = isFirstLetterUppercase
        locale_id = localeId
    else:
        custom = ""
        first = customNumberStyle
        if isFirstLetterUppercase is ...:
            locale_id = CultureInfo.current_culture.LCID
        else:
            locale_id = isFirstLetterUppercase

    number_style_core = to_number_style_core(numberStyle, custom)

    # For a moment language is used for all 'letter' number styles.
    if number_style_core == NumberStyleCore.LowercaseLetter or number_style_core == NumberStyleCore.UppercaseLetter:
        if stringutil.has_chars(custom):
            locale_id = int(get_language(custom))
        elif locale_id != Language.SwedishSweden:
            locale_id = int(Language.EnglishUS)

    return numberconvertercore.number_to_localized_string(value, number_style_core, first, locale_id)


@overload
def number_to_string(value: int, numberStyle: NumberStyle, isFirstLetterUppercase: bool, /) -> str: ...
@overload
def number_to_string(value: int, numberStyle: NumberStyle, customNumberStyle: str, isFirstLetterUppercase: bool, /) -> str: ...
def number_to_string(value: int, numberStyle: NumberStyle, isFirstLetterUppercase: bool | str, isFirstLetterUppercase_4: bool = ..., /) -> str:
    if isFirstLetterUppercase_4 is ...:
        custom = ""
        first = isFirstLetterUppercase
    else:
        custom = isFirstLetterUppercase
        first = isFirstLetterUppercase_4

    number_style_core = to_number_style_core(numberStyle, custom)
    # By default, language will be English.
    language = get_language(custom)

    return numberconvertercore.number_to_string(value, number_style_core, first, language)


def parse_excel_column_name(text: str) -> int:
    return numberconvertercore.parse_excel_column_name(text)


def to_excel_column_name(value: int) -> str:
    return numberconvertercore.to_excel_column_name(value)


@overload
def to_number_style_core(numberStyle: NumberStyle, customNumberStyle: str, /) -> NumberStyleCore: ...
@overload
def to_number_style_core(customNumberStyle: str, /) -> NumberStyleCore: ...
def to_number_style_core(numberStyle: NumberStyle | str, customNumberStyle: str = ..., /) -> NumberStyleCore:
    if customNumberStyle is ...:
        # The one-argument form: ToNumberStyleCore(string customNumberStyle).
        custom = numberStyle
        if not stringutil.has_chars(custom):
            return NumberStyleCore.None_
        first_letter = custom[0]
        if CharUnicodeInfo.get_unicode_category(first_letter) == UnicodeCategory.LowercaseLetter:
            return NumberStyleCore.LowercaseLetter
        if CharUnicodeInfo.get_unicode_category(first_letter) == UnicodeCategory.UppercaseLetter:
            return NumberStyleCore.UppercaseLetter
        if custom == "001, 002, 003, ...":
            return NumberStyleCore.LeadingZero2
        if custom == "0001, 0002, 0003, ...":
            return NumberStyleCore.LeadingZero3
        if custom == "00001, 00002, 00003, ...":
            return NumberStyleCore.LeadingZero4
        raise ArgumentException(f"Unexpected custom number format style: '{custom}'")

    # The two-argument form: ToNumberStyleCore(NumberStyle numberStyle, string customNumberStyle).
    if numberStyle == NumberStyle.None_:
        return NumberStyleCore.None_
    if numberStyle == NumberStyle.Arabic:
        return NumberStyleCore.Arabic
    if numberStyle == NumberStyle.UppercaseRoman:
        return NumberStyleCore.UppercaseRoman
    if numberStyle == NumberStyle.LowercaseRoman:
        return NumberStyleCore.LowercaseRoman
    if numberStyle == NumberStyle.UppercaseLetter:
        return NumberStyleCore.UppercaseLetter
    if numberStyle == NumberStyle.LowercaseLetter:
        return NumberStyleCore.LowercaseLetter
    if numberStyle == NumberStyle.Ordinal:
        return NumberStyleCore.Ordinal
    if numberStyle == NumberStyle.Number:
        return NumberStyleCore.Number
    if numberStyle == NumberStyle.OrdinalText:
        return NumberStyleCore.OrdinalText
    if numberStyle == NumberStyle.Hex:
        return NumberStyleCore.Hex
    if numberStyle == NumberStyle.ChicagoManual:
        return NumberStyleCore.ChicagoManual
    if numberStyle == NumberStyle.Kanji:
        return NumberStyleCore.Kanji
    if numberStyle == NumberStyle.KanjiDigit:
        return NumberStyleCore.KanjiDigit
    if numberStyle == NumberStyle.AiueoHalfWidth:
        return NumberStyleCore.AiueoHalfWidth
    if numberStyle == NumberStyle.IrohaHalfWidth:
        return NumberStyleCore.IrohaHalfWidth
    if numberStyle == NumberStyle.ArabicFullWidth:
        return NumberStyleCore.ArabicFullWidth
    if numberStyle == NumberStyle.ArabicHalfWidth:
        return NumberStyleCore.ArabicHalfWidth
    if numberStyle == NumberStyle.KanjiTraditional:
        return NumberStyleCore.KanjiTraditional
    if numberStyle == NumberStyle.KanjiTraditional2:
        return NumberStyleCore.KanjiTraditional2
    if numberStyle == NumberStyle.NumberInCircle:
        return NumberStyleCore.NumberInCircle
    if numberStyle == NumberStyle.DecimalFullWidth:
        return NumberStyleCore.DecimalFullWidth
    if numberStyle == NumberStyle.Aiueo:
        return NumberStyleCore.Aiueo
    if numberStyle == NumberStyle.Iroha:
        return NumberStyleCore.Iroha
    if numberStyle == NumberStyle.LeadingZero:
        return NumberStyleCore.LeadingZero
    if numberStyle == NumberStyle.Bullet:
        return NumberStyleCore.Bullet
    if numberStyle == NumberStyle.Ganada:
        return NumberStyleCore.Ganada
    if numberStyle == NumberStyle.Chosung:
        return NumberStyleCore.Chosung
    if numberStyle == NumberStyle.GB1:
        return NumberStyleCore.GB1
    if numberStyle == NumberStyle.GB2:
        return NumberStyleCore.GB2
    if numberStyle == NumberStyle.GB3:
        return NumberStyleCore.GB3
    if numberStyle == NumberStyle.GB4:
        return NumberStyleCore.GB4
    if numberStyle == NumberStyle.Zodiac1:
        return NumberStyleCore.Zodiac1
    if numberStyle == NumberStyle.Zodiac2:
        return NumberStyleCore.Zodiac2
    if numberStyle == NumberStyle.Zodiac3:
        return NumberStyleCore.Zodiac3
    if numberStyle == NumberStyle.TradChinNum1:
        return NumberStyleCore.TradChinNum1
    if numberStyle == NumberStyle.TradChinNum2:
        return NumberStyleCore.TradChinNum2
    if numberStyle == NumberStyle.TradChinNum3:
        return NumberStyleCore.TradChinNum3
    if numberStyle == NumberStyle.TradChinNum4:
        return NumberStyleCore.TradChinNum4
    if numberStyle == NumberStyle.SimpChinNum1:
        return NumberStyleCore.SimpChinNum1
    if numberStyle == NumberStyle.SimpChinNum2:
        return NumberStyleCore.SimpChinNum2
    if numberStyle == NumberStyle.SimpChinNum3:
        return NumberStyleCore.SimpChinNum3
    if numberStyle == NumberStyle.SimpChinNum4:
        return NumberStyleCore.SimpChinNum4
    if numberStyle == NumberStyle.HanjaRead:
        return NumberStyleCore.HanjaRead
    if numberStyle == NumberStyle.HanjaReadDigit:
        return NumberStyleCore.HanjaReadDigit
    if numberStyle == NumberStyle.Hangul:
        return NumberStyleCore.Hangul
    if numberStyle == NumberStyle.Hanja:
        return NumberStyleCore.Hanja
    if numberStyle == NumberStyle.Hebrew1:
        return NumberStyleCore.Hebrew1
    if numberStyle == NumberStyle.Arabic1:
        return NumberStyleCore.Arabic1
    if numberStyle == NumberStyle.Hebrew2:
        return NumberStyleCore.Hebrew2
    if numberStyle == NumberStyle.Arabic2:
        return NumberStyleCore.Arabic2
    if numberStyle == NumberStyle.HindiLetter1:
        return NumberStyleCore.HindiLetter1
    if numberStyle == NumberStyle.HindiLetter2:
        return NumberStyleCore.HindiLetter2
    if numberStyle == NumberStyle.HindiArabic:
        return NumberStyleCore.HindiArabic
    if numberStyle == NumberStyle.HindiCardinalText:
        return NumberStyleCore.HindiCardinalText
    if numberStyle == NumberStyle.ThaiLetter:
        return NumberStyleCore.ThaiLetter
    if numberStyle == NumberStyle.ThaiArabic:
        return NumberStyleCore.ThaiArabic
    if numberStyle == NumberStyle.ThaiCardinalText:
        return NumberStyleCore.ThaiCardinalText
    if numberStyle == NumberStyle.VietCardinalText:
        return NumberStyleCore.VietCardinalText
    if numberStyle == NumberStyle.NumberInDash:
        return NumberStyleCore.NumberInDash
    if numberStyle == NumberStyle.LowercaseRussian:
        return NumberStyleCore.LowercaseRussian
    if numberStyle == NumberStyle.UppercaseRussian:
        return NumberStyleCore.UppercaseRussian
    if numberStyle == NumberStyle.Custom:
        return to_number_style_core(customNumberStyle)
    raise ArgumentException(f"Unexpected number style: '{NumberStyle(numberStyle).name}'")
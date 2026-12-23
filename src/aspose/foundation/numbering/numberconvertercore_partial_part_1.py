from __future__ import annotations
from aspose.foundation.base.language import Language
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import CultureInfo
    from aspose.foundation.numbering.numberstylecore import NumberStyleCore
    from aspose.foundation.numbering.ordinalnumber import OrdinalNumber
    from aspose.foundation.numbering.textual.textualnumber import TextualNumber
    from aspose.foundation.numbering import chinesenumber
    from aspose.foundation.common import formatterpal
    from aspose.foundation.numbering import hebrewnumber
    from aspose.foundation.numbering import japanesenumber
    from aspose.foundation.numbering import koreannumber
    from aspose.foundation.numbering import thaiarabicnumber
    from aspose.foundation.numbering import vietnamesenumber
    from aspose.foundation.numbering import zodiacnumber
else:
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    NumberStyleCore = _lazy_import(globals(), 'NumberStyleCore', 'aspose.foundation.numbering.numberstylecore', 'NumberStyleCore')
    OrdinalNumber = _lazy_import(globals(), 'OrdinalNumber', 'aspose.foundation.numbering.ordinalnumber', 'OrdinalNumber')
    TextualNumber = _lazy_import(globals(), 'TextualNumber', 'aspose.foundation.numbering.textual.textualnumber', 'TextualNumber')
    chinesenumber = _lazy_import(globals(), 'chinesenumber', 'aspose.foundation.numbering', 'chinesenumber')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    hebrewnumber = _lazy_import(globals(), 'hebrewnumber', 'aspose.foundation.numbering', 'hebrewnumber')
    japanesenumber = _lazy_import(globals(), 'japanesenumber', 'aspose.foundation.numbering', 'japanesenumber')
    koreannumber = _lazy_import(globals(), 'koreannumber', 'aspose.foundation.numbering', 'koreannumber')
    thaiarabicnumber = _lazy_import(globals(), 'thaiarabicnumber', 'aspose.foundation.numbering', 'thaiarabicnumber')
    vietnamesenumber = _lazy_import(globals(), 'vietnamesenumber', 'aspose.foundation.numbering', 'vietnamesenumber')
    zodiacnumber = _lazy_import(globals(), 'zodiacnumber', 'aspose.foundation.numbering', 'zodiacnumber')


def number_to_localized_string(value: int, numberStyle: NumberStyleCore, isFirstLetterUppercase: bool, localeId: int) -> str:
    if numberStyle == NumberStyleCore.Ordinal:
        return OrdinalNumber.to_localized_ordinal_number(value, localeId)
    return number_to_string(value, numberStyle, isFirstLetterUppercase, Language(localeId))


def number_to_string(value: int, numberStyle: NumberStyleCore, isFirstLetterUppercase: bool, language: Language) -> str:
    from aspose.foundation.numbering import numberconvertercore

    if numberStyle == NumberStyleCore.Aiueo:
        return japanesenumber.to_aiueo(value, False)
    if numberStyle == NumberStyleCore.AiueoHalfWidth:
        return japanesenumber.to_aiueo(value, True)
    if numberStyle == NumberStyleCore.Arabic:
        return numberconvertercore.to_arabic(value)
    if numberStyle == NumberStyleCore.ArabicFullWidth:
        return numberconvertercore.to_arabic_full_width(value)
    if numberStyle == NumberStyleCore.Bullet:
        return ""
    if numberStyle == NumberStyleCore.Hebrew1:
        return hebrewnumber.to_hebrew_1(value)
    if numberStyle == NumberStyleCore.Hebrew2:
        return hebrewnumber.to_hebrew_2(value)
    if numberStyle == NumberStyleCore.Hex:
        return numberconvertercore.to_hex(value)
    if numberStyle == NumberStyleCore.Iroha:
        return japanesenumber.to_iroha(value)
    if numberStyle == NumberStyleCore.Kanji:
        # Yes. ToJapaneseDigital corresponds to NumberStyle.Kanji, not NumberStyle.KanjiDigit.
        return japanesenumber.to_japanese_digital(value, 0)
    if numberStyle == NumberStyleCore.KanjiDigit:
        return japanesenumber.to_japanese_counting(value)
    if numberStyle == NumberStyleCore.LeadingZero:
        return formatterpal.int_to_str_d_2(value)
    if numberStyle == NumberStyleCore.LeadingZero2:
        return formatterpal.int_to_str_d_3(value)
    if numberStyle == NumberStyleCore.LeadingZero3:
        return formatterpal.int_to_str_d_4(value)
    if numberStyle == NumberStyleCore.LeadingZero4:
        return formatterpal.int_to_str_d_5(value)
    if numberStyle == NumberStyleCore.LowercaseLetter:
        return numberconvertercore.to_lowercase_letter(value, language)
    if numberStyle == NumberStyleCore.LowercaseRoman:
        return numberconvertercore.to_lowercase_roman(value)
    if numberStyle == NumberStyleCore.LowercaseRussian:
        return numberconvertercore.to_lowercase_letter(value, Language.RussianRussia)
    if numberStyle == NumberStyleCore.Number:
        return TextualNumber.to_full_string(value, True, isFirstLetterUppercase, language)
    if numberStyle == NumberStyleCore.NumberInCircle:
        return numberconvertercore.to_number_in_circle(value)
    if numberStyle == NumberStyleCore.NumberInDash:
        return numberconvertercore.to_number_in_dash(value)
    if numberStyle == NumberStyleCore.Ordinal:
        return OrdinalNumber.to_ordinal_number(value)
    if numberStyle == NumberStyleCore.OrdinalText:
        return TextualNumber.to_full_string(value, False, isFirstLetterUppercase, language)
    if numberStyle == NumberStyleCore.UppercaseLetter:
        return to_uppercase_letter(value, language)
    if numberStyle == NumberStyleCore.UppercaseRoman:
        return numberconvertercore.to_uppercase_roman(value)
    if numberStyle == NumberStyleCore.ChicagoManual:
        return numberconvertercore.to_chicago_manual_of_style(value)
    # WORDSNET-28954 Implemented taiwaneseCounting numbering.
    if numberStyle in (
        NumberStyleCore.TradChinNum2,
        NumberStyleCore.TradChinNum3,
        NumberStyleCore.SimpChinNum3,
        NumberStyleCore.SimpChinNum2,
        NumberStyleCore.SimpChinNum1,
        NumberStyleCore.TradChinNum1,
    ):
        return chinesenumber.to_chinese_counting_system(value, numberStyle)
    if numberStyle in (NumberStyleCore.Arabic1, NumberStyleCore.Arabic2):
        return numberconvertercore.to_arabic_alpha_or_abjad(value, numberStyle)
    if numberStyle == NumberStyleCore.Zodiac1:
        return zodiacnumber.to_zodiac_1(value)
    if numberStyle == NumberStyleCore.Zodiac2:
        return zodiacnumber.to_zodiac_2(value)
    if numberStyle == NumberStyleCore.Zodiac3:
        return zodiacnumber.to_zodiac_3(value)
    if numberStyle == NumberStyleCore.GB1:
        return numberconvertercore.to_decimal_enclosed_fullstop(value)
    if numberStyle == NumberStyleCore.GB2:
        return numberconvertercore.to_decimal_enclosed_paren(value)
    if numberStyle == NumberStyleCore.GB3:
        return numberconvertercore.to_decimal_enclosed_circle_chinese(value)
    if numberStyle == NumberStyleCore.GB4:
        return numberconvertercore.to_ideograph_enclosed_circle(value)
    if numberStyle == NumberStyleCore.None_:
        return ""
    # WORDSNET-16501 Process "ThaiLetter" number style.
    if numberStyle == NumberStyleCore.ThaiLetter:
        return numberconvertercore.to_lowercase_letter(value, Language.Thai)
    if numberStyle == NumberStyleCore.VietCardinalText:
        return vietnamesenumber.to_vietnamese_cardinal(value)
    if numberStyle == NumberStyleCore.ThaiArabic:
        return thaiarabicnumber.to_thai_arabic(value)
    # WORDSNET-26909 Implemented Korean Ganada format.
    if numberStyle == NumberStyleCore.Ganada:
        return koreannumber.to_ganada(value)
    # WORDSNET-27187 Implemented KoreanDigital2 format.
    if numberStyle == NumberStyleCore.Hanja:
        return koreannumber.to_korean_digital_2(value)
    # WORDSNET-27573 Implemented Chosung format.
    if numberStyle == NumberStyleCore.Chosung:
        return koreannumber.to_chosung(value)
    # WORDSNET-27573 Implemented Korean Legal format.
    if numberStyle == NumberStyleCore.Hangul:
        return koreannumber.to_hangul(value)
    return numberconvertercore.to_arabic(value)


def to_uppercase_letter(value: int, language: Language) -> str:
    from aspose.foundation.numbering import numberconvertercore

    text = numberconvertercore.to_lowercase_letter(value, language)
    return CultureInfo(int(language)).text_info.to_upper(text)
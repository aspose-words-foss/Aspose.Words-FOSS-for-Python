from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.format.generalformat import GeneralFormat
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.foundation.base.charcase import CharCase
    from aspose.foundation.collections import dictionaryextension
else:
    GeneralFormat = _lazy_import(globals(), 'GeneralFormat', 'aspose.words_foss.model.fields.format.generalformat', 'GeneralFormat')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    CharCase = _lazy_import(globals(), 'CharCase', 'aspose.foundation.base.charcase', 'CharCase')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')

__general_format_to_string_map: dict[GeneralFormat, str] = {}
__string_to_general_format_map: dict[str, GeneralFormat] = {}


def add_map_entry(format: GeneralFormat, formatString: str) -> None:
    __general_format_to_string_map[format] = formatString
    if formatString.upper() not in __string_to_general_format_map:
        __string_to_general_format_map[formatString.upper()] = format


def general_format_to_char_case(format: GeneralFormat) -> CharCase:
    match format:
        case GeneralFormat.Caps:
            return CharCase.Caps
        case GeneralFormat.FirstCap:
            return CharCase.FirstCap
        case GeneralFormat.Lower:
            return CharCase.Lower
        case GeneralFormat.Upper:
            return CharCase.Upper
        case GeneralFormat.DBChar:
            return CharCase.DbChar
        case _:
            return CharCase.Default


def general_format_to_number_style(format: GeneralFormat) -> NumberStyle:
    # ECMA $17.16.4.3.1 matches several number formats to multiple number styles. AW uses the first one in such cases.
    match format:
        case GeneralFormat.Aiueo:
            return NumberStyle.Aiueo
        case GeneralFormat.UppercaseAlphabetic:
            return NumberStyle.UppercaseLetter
        case GeneralFormat.LowercaseAlphabetic:
            return NumberStyle.LowercaseLetter
        case GeneralFormat.Arabic:
            return NumberStyle.Arabic
        case GeneralFormat.ArabicAbjad:
            return NumberStyle.Arabic2
        case GeneralFormat.ArabicAlpha:
            return NumberStyle.Arabic1
        case GeneralFormat.ArabicDash:
            return NumberStyle.NumberInDash
        case GeneralFormat.BahtText:
            # NOTE: the NumberStyle enum misses 'bahtText' value.
            return NumberStyle.Arabic
        case GeneralFormat.CardText:
            return NumberStyle.Number
        case GeneralFormat.ChineseNum1:
            # ECMA $17.16.4.3.1: chineseCounting(zh-CN) or taiwaneseCounting (zn-TW)
            return NumberStyle.SimpChinNum1
        case GeneralFormat.ChineseNum2:
            # ECMA $17.16.4.3.1: chineseLegalSimplified (zh-CN) or ideographLegalTraditional (zh-TW)
            return NumberStyle.SimpChinNum2
        case GeneralFormat.ChineseNum3:
            # ECMA $17.16.4.3.1: chineseCountingThousand (zh-CN) or taiwaneseCountingThousand (zh-TW)
            return NumberStyle.SimpChinNum3
        case GeneralFormat.Chosung:
            return NumberStyle.Chosung
        case GeneralFormat.CircleNum:
            return NumberStyle.NumberInCircle
        case GeneralFormat.DBChar:
            return NumberStyle.ArabicFullWidth
        case GeneralFormat.DBNum1:
            # ECMA $17.16.4.3.1: ideographDigital (ja-JP) or koreanDigital (ko-KR)
            return NumberStyle.Kanji
        case GeneralFormat.DBNum2:
            # ECMA $17.16.4.3.1: japaneseCounting (ja-JP) or koreanCounting (ko-KR)
            return NumberStyle.KanjiDigit
        case GeneralFormat.DBNum3:
            # ECMA $17.16.4.3.1: japaneseLegal(ja-JP) or koreanLegal (ko-KR)
            return NumberStyle.KanjiTraditional
        case GeneralFormat.DBNum4:
            # ECMA $17.16.4.3.1: japaneseDigitalTenThousand (ja-JP) or koreanDigital2 (ko-KR) or taiwaneseDigital (zh-TW)
            return NumberStyle.KanjiTraditional2
        case GeneralFormat.DollarText:
            # NOTE: the NumberStyle enum misses 'dollarText' value.
            return NumberStyle.Arabic
        case GeneralFormat.Ganada:
            return NumberStyle.Ganada
        case GeneralFormat.GB1:
            return NumberStyle.GB1
        case GeneralFormat.GB2:
            return NumberStyle.GB2
        case GeneralFormat.GB3:
            return NumberStyle.GB3
        case GeneralFormat.GB4:
            return NumberStyle.GB4
        case GeneralFormat.Hebrew1:
            return NumberStyle.Hebrew1
        case GeneralFormat.Hebrew2:
            return NumberStyle.Hebrew2
        case GeneralFormat.Hex:
            return NumberStyle.Hex
        case GeneralFormat.HindiArabic:
            return NumberStyle.HindiArabic
        case GeneralFormat.HindiCardText:
            return NumberStyle.HindiCardinalText
        case GeneralFormat.HindiLetter1:
            # NOTE: the NumberStyle enum misses 'hindiVowels' value.
            return NumberStyle.Arabic
        case GeneralFormat.HindiLetter2:
            return NumberStyle.HindiLetter2
        case GeneralFormat.Iroha:
            return NumberStyle.Iroha
        case GeneralFormat.KanjiNum1:
            # ECMA $17.16.4.3.1: koreanDigital(ko-KR), ideographDigital (ja-JP), chineseCounting (zh-CN), or taiwaneseCounting (zh-TW)
            return NumberStyle.HanjaRead
        case GeneralFormat.KanjiNum2:
            # ECMA $17.16.4.3.1: koreanCounting(ko-KR), chineseCountingThousand (ja-JP), chineseLegalSimplified (zh-CN), or ideographLegalTraditional (zh-TW)
            return NumberStyle.HanjaReadDigit
        case GeneralFormat.KanjiNum3:
            # ECMA $17.16.4.3.1: koreanLegal (koKR) or japaneseLegal (ja-JP) or chineseCountingThousand (zh-CN) or taiwaneseCountingThousand (zh-TW)
            return NumberStyle.Hangul
        case GeneralFormat.Ordinal:
            return NumberStyle.Ordinal
        case GeneralFormat.OrdText:
            return NumberStyle.OrdinalText
        case GeneralFormat.UppercaseRoman:
            return NumberStyle.UppercaseRoman
        case GeneralFormat.LowercaseRoman:
            return NumberStyle.LowercaseRoman
        case GeneralFormat.SBChar:
            return NumberStyle.ArabicHalfWidth
        case GeneralFormat.ThaiArabic:
            return NumberStyle.ThaiArabic
        case GeneralFormat.ThaiCardText:
            return NumberStyle.ThaiCardinalText
        case GeneralFormat.ThaiLetter:
            return NumberStyle.ThaiLetter
        case GeneralFormat.VietCardText:
            return NumberStyle.VietCardinalText
        case GeneralFormat.Zodiac1:
            return NumberStyle.Zodiac1
        case GeneralFormat.Zodiac2:
            return NumberStyle.Zodiac2
        case GeneralFormat.Zodiac3:
            return NumberStyle.Zodiac3
        case _:
            return NumberStyle.None_


def general_format_to_string(format: GeneralFormat) -> str:
    return dictionaryextension.get_value_or_null(__general_format_to_string_map, format)


def is_numeric_format(format: GeneralFormat) -> bool:
    return general_format_to_number_style(format) != NumberStyle.None_


def string_to_general_format(formatString: str) -> GeneralFormat:
    # Special case for the alphabetic and Roman formats.
    lowered = formatString.lower()
    if lowered == "alphabetic":
        return (GeneralFormat.LowercaseAlphabetic
                if formatString[0].islower()
                else GeneralFormat.UppercaseAlphabetic)
    if lowered == "roman":
        return (GeneralFormat.LowercaseRoman
                if formatString[0].islower()
                else GeneralFormat.UppercaseRoman)
    return dictionaryextension.get_value_or_default(
        __string_to_general_format_map, formatString.upper(), GeneralFormat.None_)


def _static_init() -> None:
    add_map_entry(GeneralFormat.Aiueo, "AIUEO")
    add_map_entry(GeneralFormat.UppercaseAlphabetic, "ALPHABETIC")
    add_map_entry(GeneralFormat.LowercaseAlphabetic, "alphabetic")
    add_map_entry(GeneralFormat.Arabic, "Arabic")
    add_map_entry(GeneralFormat.ArabicAbjad, "ARABICABJAD")
    add_map_entry(GeneralFormat.ArabicAlpha, "ARABICALPHA")
    add_map_entry(GeneralFormat.ArabicDash, "ArabicDash")
    add_map_entry(GeneralFormat.BahtText, "BAHTTEXT")
    add_map_entry(GeneralFormat.CardText, "CardText")
    add_map_entry(GeneralFormat.ChineseNum1, "CHINESENUM1")
    add_map_entry(GeneralFormat.ChineseNum2, "CHINESENUM2")
    add_map_entry(GeneralFormat.ChineseNum3, "CHINESENUM3")
    add_map_entry(GeneralFormat.Chosung, "CHOSUNG")
    add_map_entry(GeneralFormat.CircleNum, "CIRCLENUM")
    add_map_entry(GeneralFormat.DBChar, "DBCHAR")
    add_map_entry(GeneralFormat.DBNum1, "DBNUM1")
    add_map_entry(GeneralFormat.DBNum2, "DBNUM2")
    add_map_entry(GeneralFormat.DBNum3, "DBNUM3")
    add_map_entry(GeneralFormat.DBNum4, "DBNUM4")
    add_map_entry(GeneralFormat.DollarText, "DollarText")
    add_map_entry(GeneralFormat.Ganada, "GANADA")
    add_map_entry(GeneralFormat.GB1, "GB1")
    add_map_entry(GeneralFormat.GB2, "GB2")
    add_map_entry(GeneralFormat.GB3, "GB3")
    add_map_entry(GeneralFormat.GB4, "GB4")
    add_map_entry(GeneralFormat.Hebrew1, "HEBREW1")
    add_map_entry(GeneralFormat.Hebrew2, "HEBREW2")
    add_map_entry(GeneralFormat.Hex, "Hex")
    add_map_entry(GeneralFormat.HindiArabic, "HINDIARABIC")
    add_map_entry(GeneralFormat.HindiCardText, "HINDICARDTEXT")
    add_map_entry(GeneralFormat.HindiLetter1, "HINDILETTER1")
    add_map_entry(GeneralFormat.HindiLetter2, "HINDILETTER2")
    add_map_entry(GeneralFormat.Iroha, "IROHA")
    add_map_entry(GeneralFormat.KanjiNum1, "KANJINUM1")
    add_map_entry(GeneralFormat.KanjiNum2, "KANJINUM2")
    add_map_entry(GeneralFormat.KanjiNum3, "KANJINUM3")
    add_map_entry(GeneralFormat.Ordinal, "Ordinal")
    add_map_entry(GeneralFormat.OrdText, "OrdText")
    add_map_entry(GeneralFormat.UppercaseRoman, "Roman")
    add_map_entry(GeneralFormat.LowercaseRoman, "roman")
    add_map_entry(GeneralFormat.SBChar, "SBCHAR")
    add_map_entry(GeneralFormat.ThaiArabic, "THAIARABIC")
    add_map_entry(GeneralFormat.ThaiCardText, "THAICARDTEXT")
    add_map_entry(GeneralFormat.ThaiLetter, "THAILETTER")
    add_map_entry(GeneralFormat.VietCardText, "VIETCARDTEXT")
    add_map_entry(GeneralFormat.Zodiac1, "ZODIAC1")
    add_map_entry(GeneralFormat.Zodiac2, "ZODIAC2")
    add_map_entry(GeneralFormat.Zodiac3, "ZODIAC3")

    add_map_entry(GeneralFormat.Caps, "Caps")
    add_map_entry(GeneralFormat.FirstCap, "FirstCap")
    add_map_entry(GeneralFormat.Lower, "Lower")
    add_map_entry(GeneralFormat.Upper, "Upper")

    add_map_entry(GeneralFormat.CharFormat, "CHARFORMAT")
    add_map_entry(GeneralFormat.MergeFormat, "MERGEFORMAT")
    add_map_entry(GeneralFormat.MergeFormatInet, "MERGEFORMATINET")


_static_init()
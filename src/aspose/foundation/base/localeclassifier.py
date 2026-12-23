from aspose.foundation.base.localeclassifier_partial_part_1 import is_defined
from aspose.foundation.base import language
from aspose.foundation.base import languageonly
from aspose.foundation.common import systempal

__arabic_culture_two_letter_name: str = "ar"


def is_arabic(localeId: int) -> bool:
    return (languageonly.compare(localeId, languageonly.Arabic)
            or languageonly.compare(localeId, languageonly.Persian)
            or languageonly.compare(localeId, languageonly.Urdu))


def is_arabic_current_culture() -> bool:
    return systempal.get_current_culture_two_letter_name() == __arabic_culture_two_letter_name


def is_chinese_or_japanese(localeId: int) -> bool:
    return localeId in (
        language.Language.ChineseChina,
        language.Language.ChineseHongKong,
        language.Language.ChineseMacao,
        language.Language.ChineseSingapore,
        language.Language.ChineseTaiwan,
        language.Language.Japanese,
        language.Language.JapaneseJapan,
    )


def is_chinese_simplified(localeId: int) -> bool:
    return (localeId == language.Language.ChineseChina
            or localeId == language.Language.ChineseSingapore)


def is_chinese_traditional(localeId: int) -> bool:
    return (localeId == language.Language.ChineseTaiwan
            or localeId == language.Language.ChineseHongKong
            or localeId == language.Language.ChineseMacao)


def is_cjk(locale: int) -> bool:
    return is_chinese_or_japanese(locale) or is_korean(locale)


def is_cyrillic(localeId: int) -> bool:
    return localeId in (
        language.Language.Belarusian,
        language.Language.BelarusianBelarus,
        language.Language.Bulgarian,
        language.Language.BulgarianBulgaria,
        language.Language.BosnianCyrillic,
        language.Language.Croatian,
        language.Language.CroatianBozniaAndHerzegovina,
        language.Language.CroatianCroatia,
        language.Language.Kazakh,
        language.Language.KazakhKazakhstan,
        language.Language.Kyrgyz,
        language.Language.KyrgyzKyrgyzstan,
        language.Language.Macedonian,
        language.Language.MacedonianFYROM,
        language.Language.Russian,
        language.Language.RussianMoldova,
        language.Language.RussianRussia,
        language.Language.Serbian,
        language.Language.SerbianCyrillicBosniaAndHerzegovina,
        language.Language.SerbianCyrillicSerbiaAndMontenegro,
        language.Language.Ukrainian,
        language.Language.UkrainianUkraine,
    )


def is_hebrew(localeId: int) -> bool:
    return (localeId == language.Language.Hebrew
            or localeId == language.Language.HebrewIsrael)


def is_japanese(localeId: int) -> bool:
    return localeId in (
        language.Language.Japanese,
        language.Language.JapaneseJapan,
    )


def is_korean(locale: int) -> bool:
    return (locale == language.Language.Korean
            or locale == language.Language.KoreanKorea)


def is_latin(localeId: int) -> bool:
    return localeId in (
        language.Language.Afrikaans,
        language.Language.AfrikaansSouthAfrica,
        language.Language.Albanian,
        language.Language.AlbanianAlbania,
        language.Language.Alsatian,
        language.Language.Catalan,
        language.Language.CatalanCatalan,
        language.Language.BosnianLatin,
        language.Language.Breton,
        language.Language.Czech,
        language.Language.CzechCzechRepublic,
        language.Language.Danish,
        language.Language.DanishDenmark,
        language.Language.English,
        language.Language.EnglishAustralia,
        language.Language.EnglishBelize,
        language.Language.EnglishCanada,
        language.Language.EnglishCaribbean,
        language.Language.EnglishHongKong,
        language.Language.EnglishIndia,
        language.Language.EnglishIndonesia,
        language.Language.EnglishIreland,
        language.Language.EnglishJamaica,
        language.Language.EnglishMalaysia,
        language.Language.EnglishNewZealand,
        language.Language.EnglishPhilippines,
        language.Language.EnglishSingapore,
        language.Language.EnglishSouthAfrica,
        language.Language.EnglishTrinidadAndTobago,
        language.Language.EnglishUK,
        language.Language.EnglishUS,
        language.Language.EnglishZimbabwe,
        language.Language.Finnish,
        language.Language.FinnishFinland,
        language.Language.French,
        language.Language.FrenchBelgium,
        language.Language.FrenchCameroon,
        language.Language.FrenchCanada,
        language.Language.FrenchCongo,
        language.Language.FrenchCoteDIvoire,
        language.Language.FrenchFrance,
        language.Language.FrenchHaiti,
        language.Language.FrenchLuxembourg,
        language.Language.FrenchMali,
        language.Language.FrenchMonaco,
        language.Language.FrenchMorocco,
        language.Language.FrenchReunion,
        language.Language.FrenchSenegal,
        language.Language.FrenchSwitzerland,
        language.Language.FrenchWestIndies,
        language.Language.German,
        language.Language.GermanAustria,
        language.Language.GermanGermany,
        language.Language.GermanLiechtenstein,
        language.Language.GermanLuxembourg,
        language.Language.GermanSwitzerland,
        language.Language.Igbo,
        language.Language.Latin,
        language.Language.Latvian,
        language.Language.LatvianLatvia,
        language.Language.Lithuanian,
        language.Language.LithuanianLithuania,
        language.Language.LuxembougishLuxemburg,
        language.Language.Polish,
        language.Language.PolishPoland,
        language.Language.Portuguese,
        language.Language.PortugueseBrazil,
        language.Language.PortuguesePortugal,
        language.Language.Spanish,
        language.Language.SpanishArgentina,
        language.Language.SpanishBolivia,
        language.Language.SpanishChile,
        language.Language.SpanishColombia,
        language.Language.SpanishCostaRica,
        language.Language.SpanishDominicanRepublic,
        language.Language.SpanishEcuador,
        language.Language.SpanishElSalvador,
        language.Language.SpanishGuatemala,
        language.Language.SpanishHonduras,
        language.Language.SpanishMexico,
        language.Language.SpanishNicaragua,
        language.Language.SpanishPanama,
        language.Language.SpanishParaguay,
        language.Language.SpanishPeru,
        language.Language.SpanishPuertoRico,
        language.Language.SpanishSpainModernSort,
        language.Language.SpanishSpainTraditionalSort,
        language.Language.SpanishUruguay,
        language.Language.SpanishVenezuela,
        language.Language.Swedish,
        language.Language.SwedishFinland,
        language.Language.SwedishSweden,
        language.Language.Xhosa,
        language.Language.Zulu,
    )
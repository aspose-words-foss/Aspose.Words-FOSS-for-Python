from __future__ import annotations

from enum import IntEnum

from aspose.foundation.base.language import Language
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import languageonly
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    languageonly = _lazy_import(globals(), 'languageonly', 'aspose.foundation.base', 'languageonly')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


def _int32(value: int) -> int:
    return ((value + 2**31) & 0xFFFFFFFF) - 2**31


def _c_rem(a: int, b: int) -> int:
    r = abs(a) % abs(b)
    return -r if a < 0 else r


class OrdinalNumber:
    class OrdinalGroup(IntEnum):
        English = 0
        EastEurope = 1
        WestEurope = 2
        CenterEurope = 3
        Russian = 4
        Italian = 5
        Greek = 6
        Danish = 7
        Swedish = 8
        Catalan = 9

        @classmethod
        def _missing_(cls, value):
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    @staticmethod
    def catalan_ordinal_suffix(value: int) -> str:
        n = _int32(abs(value))
        if n in (1, 3):
            return "r"
        if n == 2:
            return "n"
        if n == 4:
            return "t"
        if n == 14:
            return "èh"
        return "è"

    @staticmethod
    def center_europe_ordinal_suffix(value: int, language: Language) -> str:
        if languageonly.compare(languageonly.Dutch, int(language)):
            return "e"
        n = _int32(value)
        if n in (-1, 1):
            return "er"
        if n == 0:
            return ""
        return "e"

    @staticmethod
    def danish_ordinal_suffix(value: int) -> str:
        if value == 0:
            return "te"
        n = _c_rem(_int32(abs(value)), 100)
        if n == 0:
            return "ende"
        if n == 1:
            return "ste"
        if n == 2:
            return "nden"
        if n == 3:
            return "dje"
        if n == 4:
            return "rde"
        if n in (5, 6, 11, 12, 30):
            return "te"
        return "nde"

    @staticmethod
    def english_ordinal_suffix(value: int) -> str:
        two_digits = abs(value) % 100
        if two_digits < 4 or two_digits > 20:
            last = two_digits % 10
            if last == 1:
                return "st"
            if last == 2:
                return "nd"
            if last == 3:
                return "rd"
        return "th"

    @staticmethod
    def get_ordinal_group(language: Language) -> OrdinalNumber.OrdinalGroup:
        group = OrdinalNumber.OrdinalGroup
        if language in (
            Language.Czech, Language.German, Language.Finnish, Language.Hungarian,
            Language.Norwegian, Language.Polish, Language.Croatian, Language.Turkish,
            Language.Slovenian, Language.Estonian, Language.Basque,
            Language.CzechCzechRepublic, Language.GermanGermany, Language.FinnishFinland,
            Language.HungarianHungary, Language.NorwegianBokmal, Language.PolishPoland,
            Language.CroatianCroatia, Language.TurkishTurkey, Language.SlovenianSlovenia,
            Language.EstonianEstonia, Language.BasqueBasque, Language.GermanSwitzerland,
            Language.NorwegianNynorsk, Language.SerbianLatinSerbiaAndMontenegro,
            Language.GermanAustria, Language.SerbianCyrillicSerbiaAndMontenegro,
            Language.GermanLuxembourg, Language.CroatianBozniaAndHerzegovina,
            Language.GermanLiechtenstein, Language.BosnianLatin,
            Language.SerbianLatinBosniaAndHerzegovina,
            Language.SerbianCyrillicBosniaAndHerzegovina, Language.BosnianCyrillic,
            Language.Serbian,
        ):
            return group.EastEurope
        if language in (
            Language.Spanish, Language.Portuguese, Language.SpanishSpainTraditionalSort,
            Language.PortugueseBrazil, Language.SpanishMexico, Language.PortuguesePortugal,
            Language.SpanishSpainModernSort, Language.SpanishGuatemala,
            Language.SpanishCostaRica, Language.SpanishPanama,
            Language.SpanishDominicanRepublic, Language.SpanishVenezuela,
            Language.SpanishColombia, Language.SpanishPeru, Language.SpanishArgentina,
            Language.SpanishEcuador, Language.SpanishChile, Language.SpanishUruguay,
            Language.SpanishParaguay, Language.SpanishBolivia, Language.SpanishElSalvador,
            Language.SpanishHonduras, Language.SpanishNicaragua, Language.SpanishPuertoRico,
        ):
            return group.WestEurope
        if language in (
            Language.French, Language.Dutch, Language.FrenchFrance,
            Language.DutchNetherlands, Language.FrenchBelgium, Language.DutchBelgium,
            Language.FrenchCanada, Language.FrenchSwitzerland, Language.FrenchLuxembourg,
            Language.FrenchMonaco, Language.FrenchWestIndies, Language.FrenchReunion,
            Language.FrenchCongo, Language.FrenchSenegal, Language.FrenchCameroon,
            Language.FrenchCoteDIvoire, Language.FrenchMali, Language.FrenchMorocco,
            Language.FrenchHaiti,
        ):
            return group.CenterEurope
        if language in (Language.Catalan, Language.CatalanCatalan):
            return group.Catalan
        if language in (Language.Danish, Language.DanishDenmark):
            return group.Danish
        if language in (Language.Greek, Language.GreekGreece):
            return group.Greek
        if language in (Language.Italian, Language.ItalianItaly, Language.ItalianSwitzerland):
            return group.Italian
        if language in (Language.Russian, Language.RussianRussia, Language.RussianMoldova):
            return group.Russian
        if language in (Language.Swedish, Language.SwedishSweden, Language.SwedishFinland):
            return group.Swedish
        return group.English

    @staticmethod
    def swedish_ordinal_suffix(value: int) -> str:
        two_digit = abs(value) % 100
        if two_digit < 10 or two_digit > 20:
            if two_digit % 10 in (1, 2):
                return ":a"
        return ":e"

    @staticmethod
    def localized_ordinal_suffix(value: int, localeId: int) -> str:
        language = Language(localeId)
        ordinal_group = OrdinalNumber.get_ordinal_group(language)
        group = OrdinalNumber.OrdinalGroup
        if ordinal_group == group.English:
            return OrdinalNumber.english_ordinal_suffix(value)
        if ordinal_group == group.EastEurope:
            return "."
        if ordinal_group == group.WestEurope:
            return "º"
        if ordinal_group == group.CenterEurope:
            return OrdinalNumber.center_europe_ordinal_suffix(value, language)
        if ordinal_group == group.Russian:
            return "-й"
        if ordinal_group == group.Italian:
            return "°"
        if ordinal_group == group.Greek:
            return "ο"
        if ordinal_group == group.Danish:
            return OrdinalNumber.danish_ordinal_suffix(value)
        if ordinal_group == group.Swedish:
            return OrdinalNumber.swedish_ordinal_suffix(value)
        if ordinal_group == group.Catalan:
            return OrdinalNumber.catalan_ordinal_suffix(value)
        raise ArgumentOutOfRangeException()

    @staticmethod
    def to_localized_ordinal_number(value: int, localeId: int) -> str:
        return f"{value}{OrdinalNumber.localized_ordinal_suffix(value, localeId)}"

    @staticmethod
    def to_ordinal_number(value: int) -> str:
        return f"{value}{OrdinalNumber.english_ordinal_suffix(value)}"
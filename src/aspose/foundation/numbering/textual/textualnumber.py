from __future__ import annotations

from typing import overload

from aspose.foundation.base.language import Language
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.foundation.numbering import groupsplitter
    from aspose.foundation.base import mathutil
    from aspose.foundation.common import systempal
    from aspose.foundation.numbering.textual.basquetextualnumber import BasqueTextualNumber
    from aspose.foundation.numbering.textual.catalantextualnumber import CatalanTextualNumber
    from aspose.foundation.numbering.textual.croatiantextualnumber import CroatianTextualNumber
    from aspose.foundation.numbering.textual.czechtextualnumber import CzechTextualNumber
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CultureInfo
    from aspose.foundation.numbering.textual.dutchtextualnumber import DutchTextualNumber
    from aspose.foundation.numbering.textual.englishtextualnumber import EnglishTextualNumber
    from aspose.foundation.numbering.textual.europeantextualnumberprovider import EuropeanTextualNumberProvider
    from aspose.foundation.numbering.textual.frenchtextualnumber import FrenchTextualNumber
    from aspose.foundation.numbering.textual.germantextualnumber import GermanTextualNumber
    from aspose.foundation.numbering.textual.italiantextualnumber import ItalianTextualNumber
    from aspose.foundation.numbering.textual.polishtextualnumber import PolishTextualNumber
    from aspose.foundation.numbering.textual.portuguesetextualnumber import PortugueseTextualNumber
    from aspose.foundation.numbering.textual.romaniantextualnumber import RomanianTextualNumber
    from aspose.foundation.numbering.textual.spanishtextualnumber import SpanishTextualNumber
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    groupsplitter = _lazy_import(globals(), 'groupsplitter', 'aspose.foundation.numbering', 'groupsplitter')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    BasqueTextualNumber = _lazy_import(globals(), 'BasqueTextualNumber', 'aspose.foundation.numbering.textual.basquetextualnumber', 'BasqueTextualNumber')
    CatalanTextualNumber = _lazy_import(globals(), 'CatalanTextualNumber', 'aspose.foundation.numbering.textual.catalantextualnumber', 'CatalanTextualNumber')
    CroatianTextualNumber = _lazy_import(globals(), 'CroatianTextualNumber', 'aspose.foundation.numbering.textual.croatiantextualnumber', 'CroatianTextualNumber')
    CzechTextualNumber = _lazy_import(globals(), 'CzechTextualNumber', 'aspose.foundation.numbering.textual.czechtextualnumber', 'CzechTextualNumber')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    DutchTextualNumber = _lazy_import(globals(), 'DutchTextualNumber', 'aspose.foundation.numbering.textual.dutchtextualnumber', 'DutchTextualNumber')
    EnglishTextualNumber = _lazy_import(globals(), 'EnglishTextualNumber', 'aspose.foundation.numbering.textual.englishtextualnumber', 'EnglishTextualNumber')
    FrenchTextualNumber = _lazy_import(globals(), 'FrenchTextualNumber', 'aspose.foundation.numbering.textual.frenchtextualnumber', 'FrenchTextualNumber')
    GermanTextualNumber = _lazy_import(globals(), 'GermanTextualNumber', 'aspose.foundation.numbering.textual.germantextualnumber', 'GermanTextualNumber')
    ItalianTextualNumber = _lazy_import(globals(), 'ItalianTextualNumber', 'aspose.foundation.numbering.textual.italiantextualnumber', 'ItalianTextualNumber')
    PolishTextualNumber = _lazy_import(globals(), 'PolishTextualNumber', 'aspose.foundation.numbering.textual.polishtextualnumber', 'PolishTextualNumber')
    PortugueseTextualNumber = _lazy_import(globals(), 'PortugueseTextualNumber', 'aspose.foundation.numbering.textual.portuguesetextualnumber', 'PortugueseTextualNumber')
    RomanianTextualNumber = _lazy_import(globals(), 'RomanianTextualNumber', 'aspose.foundation.numbering.textual.romaniantextualnumber', 'RomanianTextualNumber')
    SpanishTextualNumber = _lazy_import(globals(), 'SpanishTextualNumber', 'aspose.foundation.numbering.textual.spanishtextualnumber', 'SpanishTextualNumber')


class TextualNumber:
    def __init__(self, numberProvider: EuropeanTextualNumberProvider) -> None:
        self.__number_provider: EuropeanTextualNumberProvider = numberProvider

    def append_thousand(self, builder: StringBuilder, value: int, isCardinal: bool, hasHigherDigits: bool, hasLowerDigits: bool, isCardinalOriginal: bool, thousands: list[int], thousandIndex: int) -> None:

        hundreds = abs(value) // 100
        if value < 0:
            hundreds = -hundreds
        value -= 100 * hundreds
        if hundreds != 0:
            self.__number_provider.append_hundreds(builder, hundreds, isCardinal, value != 0, hasHigherDigits, hasLowerDigits, isCardinalOriginal, thousands, thousandIndex)

        self.__number_provider.append_hundred(builder, value, hundreds, isCardinal, (hundreds != 0) or hasHigherDigits, hasLowerDigits, isCardinalOriginal, thousands, thousandIndex)

    @overload
    @staticmethod
    def get_full_string_builder(value: int, isCardinal: bool, isFirstLetterUppercase: bool, language: Language, /) -> StringBuilder: ...
    @overload
    @staticmethod
    def get_full_string_builder(value: int, isCardinal: bool, isFirstLetterUppercase: bool, textualNumber: TextualNumber, /) -> StringBuilder: ...
    @staticmethod
    def get_full_string_builder(value: int, isCardinal: bool, isFirstLetterUppercase: bool, language: Language | TextualNumber, /) -> StringBuilder:
        if not isinstance(language, TextualNumber):
            textual_number = TextualNumber(TextualNumber.get_textual_number_provider(language))
            return TextualNumber.get_full_string_builder(value, isCardinal, isFirstLetterUppercase, textual_number)

        textual_number = language
        provider = textual_number.__number_provider

        if value == 0:
            builder = StringBuilder(provider.zero(isCardinal))
        else:
            builder = textual_number.to_full_string_core(value, isCardinal)

        builder.insert(0, provider.get_number_prefix(value, isCardinal))
        builder.append(provider.get_number_suffix(value, isCardinal))

        if builder.length > 0 and (provider.is_first_letter_always_uppercase or isFirstLetterUppercase):
            upper = builder[0].upper()
            if len(upper) == 1:
                builder[0] = upper

        return builder

    @overload
    @staticmethod
    def get_textual_number_provider(language: Language, /) -> EuropeanTextualNumberProvider: ...
    @overload
    @staticmethod
    def get_textual_number_provider(cultureName: str, /) -> EuropeanTextualNumberProvider: ...
    @staticmethod
    def get_textual_number_provider(language: Language | str, /) -> EuropeanTextualNumberProvider:
        if isinstance(language, str):
            culture_name = language
        else:
            try:
                culture_info = CultureInfo.get_culture_info(int(language))
            except Exception:
                # Use current culture if locale Id has some illegal value.
                culture_info = systempal.get_current_culture()
            culture_name = culture_info.name

        name = culture_name
        if name in ("fr", "fr-BE", "fr-CA", "fr-FR", "fr-LU", "fr-MC", "fr-CH", "fy-NL"):
            return FrenchTextualNumber()
        if name in ("de", "de-AT", "de-DE", "de-LI", "de-LU", "de-CH"):
            return GermanTextualNumber()
        if name in ("pt", "pt-BR", "pt-PT"):
            return PortugueseTextualNumber()
        if name in (
            "es", "es-AR", "es-BO", "es-CL", "es-CO", "es-CR", "es-DO", "es-EC",
            "es-SV", "es-GT", "es-HN", "es-MX", "es-NI", "es-PA", "es-PY", "es-PE",
            "es-PR", "es-ES", "es-ES_tradnl", "es-US", "es-UY", "es-VE",
        ):
            return SpanishTextualNumber()
        if name in ("ca", "ca-ES"):
            return CatalanTextualNumber()
        if name in ("nl", "nl-NL", "nl-BE"):
            return DutchTextualNumber()
        if name == "cs-CZ":
            return CzechTextualNumber()
        if name == "hr-HR":
            return CroatianTextualNumber()
        if name == "pl-PL":
            return PolishTextualNumber()
        if name == "ro-RO":
            return RomanianTextualNumber()
        if name == "eu-ES":
            return BasqueTextualNumber()
        if name == "it-IT":
            return ItalianTextualNumber()
        # default is English
        return EnglishTextualNumber()

    @overload
    @staticmethod
    def to_dollar_text(value: float, /) -> str: ...
    @overload
    @staticmethod
    def to_dollar_text(value: float, language: Language, /) -> str: ...
    @staticmethod
    def to_dollar_text(value: float, language: Language = ..., /) -> str:
        if language is ...:
            language = Language.LanguageNotSet

        # C# (long) cast: truncates toward zero and saturates; NaN gives 0.
        if value != value:
            dollars = 0
        elif value in (float("inf"), float("-inf")):
            dollars = (2**63 - 1) if value > 0 else -(2**63)
        else:
            dollars = max(-(2**63), min(2**63 - 1, int(value)))

        builder = TextualNumber.get_full_string_builder(dollars, True, False, language)

        builder.append(' ')
        builder.append(TextualNumber.get_textual_number_provider(language).and_)
        builder.append(' ')

        cents = mathutil.double_to_int((value - dollars) * 100)
        builder.append(formatterpal.int_to_str_d_2(cents))
        builder.append("/100")

        return builder.to_string()

    @staticmethod
    def to_full_string(value: int, isCardinal: bool, isFirstLetterUppercase: bool, language: Language) -> str:

        builder = TextualNumber.get_full_string_builder(value, isCardinal, isFirstLetterUppercase, language)

        return builder.to_string()

    def to_full_string_core(self, value: int, isCardinal: bool) -> StringBuilder:

        builder = StringBuilder()

        thousands = groupsplitter.split_to_groups(value, 3)

        for i in range(len(thousands) - 1, 0, -1):
            thousand = thousands[i]

            if thousand == 0:
                continue

            if (thousand != 1) or self.__number_provider.include_one_in_big_numbers:
                if self.__number_provider.include_thousands_word(value):
                    has_higher_digit = i < len(thousands) - 1
                    self.append_thousand(builder, thousand, True, has_higher_digit, True, isCardinal, thousands, i)

            self.__number_provider.append_word(
                builder,
                self.__number_provider.get_big_numeral(i, isCardinal, thousand, thousands),
                self.__number_provider.use_thousand_separator(isCardinal, thousand, thousands, i),
            )

        if thousands[0] == 0:
            if not isCardinal:
                self.__number_provider.append_thousands_ordinal_suffix(builder)
        else:
            self.append_thousand(builder, thousands[0], isCardinal, len(thousands) > 1, False, isCardinal, thousands, 0)

        return builder
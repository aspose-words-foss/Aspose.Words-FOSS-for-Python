from __future__ import annotations

import math

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.counternamevaluepair import CounterNameValuePair
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscountermodification import CssCounterModification
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounterincrement import CssCounterIncrement
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounterreset import CssCounterReset
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounters import CssCounters
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
    from aspose.words_foss.rw.html.css.rules.values.cssnumbervalue import CssNumberValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from dotnet.encoding import StringBuilder
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CounterNameValuePair = _lazy_import(globals(), 'CounterNameValuePair', 'aspose.words_foss.rw.html.css.documentstyleresolver.counter.counternamevaluepair', 'CounterNameValuePair')
    CssCounterIncrement = _lazy_import(globals(), 'CssCounterIncrement', 'aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounterincrement', 'CssCounterIncrement')
    CssCounterReset = _lazy_import(globals(), 'CssCounterReset', 'aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounterreset', 'CssCounterReset')
    CssIdentifierValue = _lazy_import(globals(), 'CssIdentifierValue', 'aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue', 'CssIdentifierValue')
    CssNumberValue = _lazy_import(globals(), 'CssNumberValue', 'aspose.words_foss.rw.html.css.rules.values.cssnumbervalue', 'CssNumberValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssCounterModifications:
    Empty: CssCounterModifications

    def __init__(self) -> None:
        self.__modifications: list[CssCounterModification] = []

    def add(self, modification: CssCounterModification) -> None:

        self.__modifications.append(modification)

    def add_increment_modifications(self, modifications: list[CounterNameValuePair]) -> None:
        for counter_and_value in modifications:
            self.add(CssCounterIncrement(counter_and_value.counter_name, counter_and_value.value))

    def add_reset_modifications(self, modifications: list[CounterNameValuePair]) -> None:
        for counter_and_value in modifications:
            self.add(CssCounterReset(counter_and_value.counter_name, counter_and_value.value))

    def apply_to(self, counters: CssCounters) -> None:
        for modification in self.__modifications:
            modification.apply_to(counters)

    @staticmethod
    def parse(declarations: CssDeclarationCollection) -> CssCounterModifications:
        result = CssCounterModifications.Empty

        # Counters are always reset first and then incremented, no matter what is the order in which 'counter-reset'
        # and 'counter-increment' declarations come.

        counter_reset = declarations["counter-reset"]
        if counter_reset is not None:
            modifications = CssCounterModifications.parse_property_value(counter_reset.value, 0)
            if (result is CssCounterModifications.Empty) and (len(modifications) > 0):
                result = CssCounterModifications()
            result.add_reset_modifications(modifications)

        counter_increment = declarations["counter-increment"]
        if counter_increment is not None:
            modifications = CssCounterModifications.parse_property_value(counter_increment.value, 1)
            if (result is CssCounterModifications.Empty) and (len(modifications) > 0):
                result = CssCounterModifications()
            result.add_increment_modifications(modifications)

        return result

    @staticmethod
    def parse_counter_name(value: CssValue) -> str:
        counter_name = value if isinstance(value, CssIdentifierValue) else None
        # According to the CSS specification, keywords 'none', 'initial', and 'inherit' must not be used as counter names.
        if ((counter_name is not None)
                and (not counter_name.equals(CssValue.none()))
                and (not counter_name.equals(CssValue.inherit()))
                and (not counter_name.equals(CssValue.initial()))):
            return counter_name.value
        return None

    @staticmethod
    def parse_property_value(propertyValue: CssPropertyValue, defaultValue: int) -> list[CounterNameValuePair]:
        result: list[CounterNameValuePair] = []

        last_name_without_value: str | None = None
        for i in range(propertyValue.count):
            value = propertyValue[i]
            counter_name = CssCounterModifications.parse_counter_name(value)
            if counter_name is not None:
                if last_name_without_value is not None:
                    result.append(CounterNameValuePair(last_name_without_value, defaultValue))
                last_name_without_value = counter_name
            else:
                if last_name_without_value is None:
                    # Error. Expected an identifier but found something else.
                    result.clear()
                    return result

                increment = value if isinstance(value, CssNumberValue) else None
                if increment is not None:
                    double_value = increment.double_value
                    integer_part = float(math.trunc(double_value)) if math.isfinite(double_value) else double_value
                    has_no_fractional_part = mathutil.are_equal(integer_part, double_value)
                    if has_no_fractional_part:
                        # Constrain the counter value to a signed 32-bit integer.
                        if integer_part > 2147483647:
                            constrained_value = 2147483647
                        elif integer_part < -2147483648:
                            constrained_value = -2147483648
                        else:
                            constrained_value = mathutil.truncate(integer_part)

                        result.append(CounterNameValuePair(last_name_without_value, constrained_value))
                        last_name_without_value = None
                    else:
                        # Error. The specified number value is not an integer.
                        result.clear()
                        return result
                else:
                    # Error. Expected a number but found something else.
                    result.clear()
                    return result
        if last_name_without_value is not None:
            result.append(CounterNameValuePair(last_name_without_value, defaultValue))

        return result

    def to_string(self) -> str:
        if len(self.__modifications) == 0:
            return "<empty>"

        if len(self.__modifications) == 1:
            return str(self.__modifications[0])

        result = StringBuilder()
        result.append(self.__modifications[0])
        for i in range(1, len(self.__modifications)):
            result.append("; ")
            result.append(self.__modifications[i])
        return result.to_string()

    def __str__(self) -> str:
        return self.to_string()

    @classmethod
    def _static_init(cls) -> None:
        cls.Empty = CssCounterModifications()


CssCounterModifications._static_init()
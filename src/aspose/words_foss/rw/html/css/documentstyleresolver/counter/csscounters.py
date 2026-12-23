from __future__ import annotations
from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounter import CssCounter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssCounters:
    def __init__(self) -> None:
        self.__counters: StringToObjDictionary[CssCounter] = StringToObjDictionary[CssCounter]()
        self.__nesting_level: int = 0

    def decrease_nesting(self) -> None:
        for counter in self.__counters.values:
            counter.decrease_nesting()
        self.__nesting_level -= 1

    def get_all_values(self, counterName: str) -> list[int]:
        counter = self.get_counter(counterName)
        return counter.get_all_values()

    def get_counter(self, counterName: str) -> CssCounter:
        result = self.__counters[counterName]
        if result is None:
            result = CssCounter(self.__nesting_level)
            self.__counters.add(counterName, result)
        return result

    def get_value(self, counterName: str) -> int:
        counter = self.get_counter(counterName)
        return counter.get_value()

    def increase_nesting(self) -> None:
        self.__nesting_level += 1
        for counter in self.__counters.values:
            counter.increase_nesting()

    def increment(self, counterName: str, incrementValue: int) -> None:
        # According to the CSS specification, 'none', 'initial, and 'inherit' must not be used as counter names
        # in the 'counter-increment' property.

        counter = self.get_counter(counterName)
        counter.increment(incrementValue)

    def reset(self, counterName: str, initialValue: int) -> None:
        # According to the CSS specification, 'none', 'initial, and 'inherit' must not be used as counter names
        # in the 'counter-reset' property.

        counter = self.get_counter(counterName)
        counter.reset(initialValue)

    def to_string(self) -> str:
        if self.__counters.count == 0:
            return "<empty>"

        result = StringBuilder()
        enumerator = self.__counters.get_enumerator()
        while enumerator.move_next():
            if result.length > 0:
                result.append("; ")

            name = enumerator.current_key
            counter = enumerator.current_value
            result.append_format("<{0}>: {1}", name, counter)
        return result.to_string()

    def __str__(self) -> str:
        return self.to_string()
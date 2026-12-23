from __future__ import annotations
from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscountermodification import CssCounterModification
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounters import CssCounters


class CssCounterIncrement(CssCounterModification):
    def __init__(self, counterName: str, incrementValue: int) -> None:
        super().__init__()

        self.__counter_name: str = counterName
        self.__increment_value: int = incrementValue

    def apply_to(self, counters: CssCounters) -> None:
        counters.increment(self.__counter_name, self.__increment_value)

    def to_string(self) -> str:
        if self.__increment_value == 1:
            return f"inc <{self.__counter_name}>"
        return f"inc <{self.__counter_name}> by {self.__increment_value}"

    def __str__(self) -> str:
        return self.to_string()
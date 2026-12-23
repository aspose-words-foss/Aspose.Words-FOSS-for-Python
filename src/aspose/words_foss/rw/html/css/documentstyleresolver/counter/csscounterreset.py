from __future__ import annotations
from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscountermodification import CssCounterModification
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounters import CssCounters


class CssCounterReset(CssCounterModification):
    def __init__(self, counterName: str, initialValue: int) -> None:
        super().__init__()
        self.__counter_name: str = counterName
        self.__initial_value: int = initialValue

    def apply_to(self, counters: CssCounters) -> None:
        counters.reset(self.__counter_name, self.__initial_value)

    def to_string(self) -> str:
        if self.__initial_value == 0:
            return f"reset <{self.__counter_name}>"
        return f"reset <{self.__counter_name}> to {self.__initial_value}"

    def __str__(self) -> str:
        return self.to_string()
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounters import CssCounters


class CssCounterModification:
    def apply_to(self, counters: CssCounters) -> None:
        raise NotImplementedError
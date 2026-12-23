from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue


class ICssValueFilter(ABC):
    @abstractmethod
    def accepts(self, value: "CssValue", isInQuirksMode: bool) -> bool:
        raise NotImplementedError
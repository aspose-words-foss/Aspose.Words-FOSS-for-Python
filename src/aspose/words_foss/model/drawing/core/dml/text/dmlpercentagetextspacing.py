import copy
from typing import overload

from aspose.words_foss.model.drawing.core.dml.text.dmltextspacing import DmlTextSpacing


class DmlPercentageTextSpacing(DmlTextSpacing):

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, value: float, /) -> None: ...
    def __init__(self, value: float = ..., /) -> None:
        if value is ...:
            value = 1.0  # Default is 100% spacing
        self.__value: float = value

    def clone(self) -> DmlTextSpacing:
        return copy.copy(self)

    @property
    def value(self) -> float:
        return self.__value
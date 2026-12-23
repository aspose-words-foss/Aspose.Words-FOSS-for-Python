from __future__ import annotations
import copy
from typing import overload

from aspose.words_foss.model.drawing.core.dml.text.dmltextspacing import DmlTextSpacing
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.common.dmltextpoints import DmlTextPoints
else:
    DmlTextPoints = _lazy_import(globals(), 'DmlTextPoints', 'aspose.words_foss.model.drawing.core.dml.common.dmltextpoints', 'DmlTextPoints')


class DmlPointsTextSpacing(DmlTextSpacing):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, value: DmlTextPoints, /) -> None: ...
    def __init__(self, value: DmlTextPoints = ..., /) -> None:
        super().__init__()
        if value is ...:
            value = DmlTextPoints()
        self.__value: DmlTextPoints = value

    def clone(self) -> DmlTextSpacing:
        lhs = copy.copy(self)
        if self.__value is not None:
            lhs.__value = self.__value.clone()
        return lhs

    @property
    def value(self) -> DmlTextPoints:
        return self.__value
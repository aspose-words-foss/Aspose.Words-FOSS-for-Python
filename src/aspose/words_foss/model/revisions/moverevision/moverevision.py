from __future__ import annotations

import copy
import datetime
from typing import overload

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.revisions.revisionbase import RevisionBase
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.moverevisiontype import MoveRevisionType


class MoveRevision(RevisionBase, IComplexAttr):
    @overload
    def __init__(self, type: MoveRevisionType, /) -> None: ...

    @overload
    def __init__(self, type: MoveRevisionType, author: str, dateTime: datetime.datetime, /) -> None: ...

    def __init__(self, type: MoveRevisionType, author: str = ..., dateTime: datetime.datetime = ..., /) -> None:
        if author is ...:
            author = ""
        if dateTime is ...:
            dateTime = datetime.datetime.min
        RevisionBase.__init__(self, author, dateTime)
        self.__type = type

    def clone(self) -> MoveRevision:
        return copy.copy(self)

    def deep_clone_complex_attr(self) -> IComplexAttr:
        return self.clone()

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    @property
    def type_(self) -> MoveRevisionType:
        return self.__type
from __future__ import annotations
import copy
import datetime

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.revisions.revisionbase import RevisionBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from dotnet.exceptions import ArgumentNullException
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')


class FormatRevision(RevisionBase, IComplexAttr):
    def __init__(self, revPr: "WordAttrCollection", author: str, dateTime: datetime.datetime) -> None:
        super().__init__(author, dateTime)
        if revPr is None:
            raise ArgumentNullException("revPr")
        if author is None:
            raise ArgumentNullException("author")
        self.__rev_pr = revPr

    def deep_clone_complex_attr(self) -> IComplexAttr:
        lhs = copy.copy(self)
        lhs.__rev_pr = attrcollectionextension.clone(self.__rev_pr)
        return lhs

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    @property
    def rev_pr(self) -> "WordAttrCollection":
        return self.__rev_pr

    @rev_pr.setter
    def rev_pr(self, value: "WordAttrCollection") -> None:
        self.__rev_pr = value
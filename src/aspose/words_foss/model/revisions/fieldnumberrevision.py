import copy
import datetime

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.revisions.revisionbase import RevisionBase


class FieldNumberRevision(RevisionBase, IComplexAttr):
    def __init__(self, author: str, dateTime: datetime.datetime, original: str) -> None:
        super().__init__(author, dateTime)
        self.__original = original

    def deep_clone_complex_attr(self) -> IComplexAttr:
        return copy.copy(self)

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    @property
    def original(self) -> str:
        return self.__original
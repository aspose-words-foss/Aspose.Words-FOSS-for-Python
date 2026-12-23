from __future__ import annotations

from abc import abstractmethod

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr


class IExpandableAttr(IComplexAttr):
    @abstractmethod
    def collapse(self, parentAttr: IExpandableAttr) -> None:
        raise NotImplementedError

    @abstractmethod
    def expand(self, parentAttr: IExpandableAttr) -> IExpandableAttr:
        raise NotImplementedError
from __future__ import annotations

import copy
from abc import abstractmethod

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllocks import DmlLocks
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder import DmlNvHolder
else:
    DmlLocks = _lazy_import(globals(), 'DmlLocks', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllocks', 'DmlLocks')


class DmlCnvPrBase(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__locks: DmlLocks = DmlLocks()

    def clone(self) -> DmlCnvPrBase:
        lhs = copy.copy(self)
        lhs.__locks = self.__locks.clone()
        lhs.extensions = self.clone_extensions()
        return lhs

    @property
    @abstractmethod
    def holder(self) -> DmlNvHolder:
        raise NotImplementedError

    @property
    def locks(self) -> DmlLocks:
        return self.__locks
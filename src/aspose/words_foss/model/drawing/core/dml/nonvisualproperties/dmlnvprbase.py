from __future__ import annotations

import copy
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprbase import DmlCnvPrBase
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties import DmlNvDrawingProperties
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder import DmlNvHolder


class DmlNvPrBase(ABC):
    def __init__(self) -> None:
        self.__nv_drawing_properties: DmlNvDrawingProperties = None
        self.__c_nv_properties: DmlCnvPrBase = None

    @property
    def c_nv_properties(self) -> DmlCnvPrBase:
        return self.__c_nv_properties

    @c_nv_properties.setter
    def c_nv_properties(self, value: DmlCnvPrBase) -> None:
        self.__c_nv_properties = value

    def clone(self) -> DmlNvPrBase:
        lhs = copy.copy(self)
        if self.__nv_drawing_properties is not None:
            lhs.__nv_drawing_properties = self.__nv_drawing_properties.clone()
        if self.__c_nv_properties is not None:
            lhs.__c_nv_properties = self.__c_nv_properties.clone()
        return lhs

    @property
    @abstractmethod
    def holder(self) -> DmlNvHolder:
        raise NotImplementedError

    @property
    def nv_drawing_properties(self) -> DmlNvDrawingProperties:
        return self.__nv_drawing_properties

    @nv_drawing_properties.setter
    def nv_drawing_properties(self, value: DmlNvDrawingProperties) -> None:
        self.__nv_drawing_properties = value
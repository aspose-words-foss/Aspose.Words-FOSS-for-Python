from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprbase import DmlCnvPrBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder import DmlNvHolder
else:
    DmlNvHolder = _lazy_import(globals(), 'DmlNvHolder', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder', 'DmlNvHolder')


class DmlCnvPrShape(DmlCnvPrBase):
    def __init__(self) -> None:
        super().__init__()
        self.__text_box: bool = False

    @property
    def holder(self) -> DmlNvHolder:
        return DmlNvHolder.Shape

    @property
    def text_box(self) -> bool:
        return self.__text_box

    @text_box.setter
    def text_box(self, value: bool) -> None:
        self.__text_box = value
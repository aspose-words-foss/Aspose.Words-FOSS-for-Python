from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprbase import DmlCnvPrBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder import DmlNvHolder
else:
    DmlNvHolder = _lazy_import(globals(), 'DmlNvHolder', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder', 'DmlNvHolder')


class DmlCnvPrPicture(DmlCnvPrBase):

    def __init__(self) -> None:
        super().__init__()
        self.__prefer_relative_resize: bool = True

    @property
    def holder(self) -> DmlNvHolder:
        return DmlNvHolder.Picture

    @property
    def prefer_relative_resize(self) -> bool:
        return self.__prefer_relative_resize

    @prefer_relative_resize.setter
    def prefer_relative_resize(self, value: bool) -> None:
        self.__prefer_relative_resize = value
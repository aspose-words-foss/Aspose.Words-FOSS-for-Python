from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprbase import DmlCnvPrBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder import DmlNvHolder
else:
    DmlNvHolder = _lazy_import(globals(), 'DmlNvHolder', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder', 'DmlNvHolder')


class DmlCnvPrContentPart(DmlCnvPrBase):
    def __init__(self) -> None:
        super().__init__()
        self.__is_comment: bool = True

    @property
    def holder(self) -> DmlNvHolder:
        return DmlNvHolder.ContentPart

    @property
    def is_comment(self) -> bool:
        return self.__is_comment

    @is_comment.setter
    def is_comment(self, value: bool) -> None:
        self.__is_comment = value
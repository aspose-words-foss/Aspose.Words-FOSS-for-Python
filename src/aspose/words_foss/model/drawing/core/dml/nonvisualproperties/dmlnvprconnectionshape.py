from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprbase import DmlNvPrBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder import DmlNvHolder
else:
    DmlNvHolder = _lazy_import(globals(), 'DmlNvHolder', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder', 'DmlNvHolder')


class DmlNvPrConnectionShape(DmlNvPrBase):

    @property
    def holder(self) -> DmlNvHolder:
        return DmlNvHolder.ConnectionShape
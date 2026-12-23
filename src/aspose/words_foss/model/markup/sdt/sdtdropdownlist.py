from __future__ import annotations
from aspose.words_foss.model.markup.sdt.sdtdropdownlistbase import SdtDropDownListBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')


class SdtDropDownList(SdtDropDownListBase):
    @property
    def type_(self) -> SdtType:
        return SdtType.DropDownList
from __future__ import annotations
from aspose.words_foss.model.markup.sdt.sdtcontrolproperties import SdtControlProperties
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')


class SdtRepeatingSectionItem(SdtControlProperties):
    @property
    def type_(self) -> SdtType:
        return SdtType.RepeatingSectionItem
from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.dml.geometries.dmladjusttype import DmlAdjustType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class DmlAdjustHandle:
    def clone(self) -> DmlAdjustHandle:
        raise NotImplementedError

    @staticmethod
    def compare_adjust_names(adjustName: str, guideReference: str) -> bool:
        if not stringutil.has_chars(adjustName):
            return False

        if not stringutil.has_chars(guideReference):
            return False

        return adjustName == guideReference

    def get_adjust_type(self, adjustName: str) -> DmlAdjustType:
        raise NotImplementedError
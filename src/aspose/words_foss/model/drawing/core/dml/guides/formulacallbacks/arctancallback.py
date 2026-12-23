from __future__ import annotations
import math

from aspose.words_foss.model.drawing.core.dml.guides.idmltwoargumentformulacallback import IDmlTwoArgumentFormulaCallback
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')


class ArcTanCallback(IDmlTwoArgumentFormulaCallback):
    def calculate(self, x: float, y: float) -> float:
        result = math.atan2(y, x)
        return convertutilcore.radians_to_dml_angles(result)
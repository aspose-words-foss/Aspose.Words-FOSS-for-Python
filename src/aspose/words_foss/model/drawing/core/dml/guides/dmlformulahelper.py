from __future__ import annotations
import math

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.core.dml.guides.idmlguidevalueprovider import IDmlGuideValueProvider
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')


def get_value(valueString: str, valueProvider: IDmlGuideValueProvider) -> float:
    result = formatterpal.try_parse_double_invariant(valueString)
    if not math.isnan(result):
        return result

    return valueProvider.get_value(valueString)
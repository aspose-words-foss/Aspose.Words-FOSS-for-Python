from __future__ import annotations

import copy
import math
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.guides import dmlformulahelper
    from aspose.words_foss.model.nrx import nrxxmlreader
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.core.dml.guides.idmlguidevalueprovider import IDmlGuideValueProvider
else:
    dmlformulahelper = _lazy_import(globals(), 'dmlformulahelper', 'aspose.words_foss.model.drawing.core.dml.guides', 'dmlformulahelper')
    nrxxmlreader = _lazy_import(globals(), 'nrxxmlreader', 'aspose.words_foss.model.nrx', 'nrxxmlreader')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')


class DmlAdjustableCoordinate:
    @overload
    def __init__(self, value: float, /) -> None: ...
    @overload
    def __init__(self, value: str, /) -> None: ...
    def __init__(self, value: float | str, /) -> None:
        if isinstance(value, str):
            if not stringutil.has_chars(value):
                self.__string = "0"
            else:
                self.__string = value
        else:
            self.__string = formatterpal.double_to_str_9_decimals(value)

    def clone(self) -> DmlAdjustableCoordinate:
        return copy.copy(self)

    def get_value(self, guideValueProvider: IDmlGuideValueProvider) -> float:
        result = formatterpal.try_parse_double_invariant(self.__string)
        if not math.isnan(result):
            return result

        result = nrxxmlreader.NrxXmlReader.try_convert_universal_measure_to_emus(self.__string, None)
        if not math.isnan(result):
            return result

        return dmlformulahelper.get_value(self.__string, guideValueProvider)

    @property
    def string(self) -> str:
        return self.__string
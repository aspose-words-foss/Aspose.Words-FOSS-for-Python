from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.guides import dmlformulahelper
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.core.dml.guides.idmlguidevalueprovider import IDmlGuideValueProvider
else:
    dmlformulahelper = _lazy_import(globals(), 'dmlformulahelper', 'aspose.words_foss.model.drawing.core.dml.guides', 'dmlformulahelper')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')


class DmlAdjustableAngle:
    @overload
    def __init__(self, value: float, /) -> None: ...
    @overload
    def __init__(self, value: str, /) -> None: ...
    def __init__(self, value: float | str, /) -> None:
        if value is None or isinstance(value, str):
            if value is None or not stringutil.has_chars(value):
                self.__string = "0"
            else:
                self.__string = value
        else:
            self.__string = formatterpal.double_to_str_9_decimals(value)

    def get_value(self, guideValueProvider: IDmlGuideValueProvider) -> float:
        return dmlformulahelper.get_value(self.__string, guideValueProvider)

    def get_value_in_radians(self, guideValueProvider: IDmlGuideValueProvider) -> float:
        return convertutilcore.dml_angles_to_radians(self.get_value(guideValueProvider))

    @property
    def string(self) -> str:
        return self.__string
from __future__ import annotations

import copy
import math
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletsizetype import DmlTextBulletSizeType
    from aspose.words_foss.model.drawing.core.dml.common.dmltextpoints import DmlTextPoints
else:
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')
    DmlTextBulletSizeType = _lazy_import(globals(), 'DmlTextBulletSizeType', 'aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletsizetype', 'DmlTextBulletSizeType')
    DmlTextPoints = _lazy_import(globals(), 'DmlTextPoints', 'aspose.words_foss.model.drawing.core.dml.common.dmltextpoints', 'DmlTextPoints')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.runpr import RunPr


def _cs_int(value: float) -> int:
    # C# (int) cast of a double: truncates toward zero, saturates, NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


class DmlTextBulletSize:
    def __init__(self, value: float, sizeType: DmlTextBulletSizeType) -> None:
        self.__value: float = value
        self.__size_type: DmlTextBulletSizeType = sizeType

    def clone(self) -> DmlTextBulletSize:
        return copy.copy(self)

    @property
    def follow_text(self) -> bool:
        return self.__size_type == DmlTextBulletSizeType.FolowText

    def get_bullet_size(self, runPr: RunPr) -> int:
        size_type = self.__size_type
        if size_type == DmlTextBulletSizeType.Points:
            points = DmlTextPoints(_cs_int(self.value))
            return _cs_int(points.value_in_points * 2)
        if size_type == DmlTextBulletSizeType.Percentage:
            fraction = dmlpercentageutil.from_dml_percent(self.value)
            return _cs_int(fraction * runPr.size)
        return runPr.size

    @property
    def size_type(self) -> DmlTextBulletSizeType:
        return self.__size_type

    @property
    def value(self) -> float:
        return self.__value
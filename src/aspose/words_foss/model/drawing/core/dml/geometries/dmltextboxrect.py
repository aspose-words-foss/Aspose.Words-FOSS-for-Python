from __future__ import annotations

import math
import struct

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.guides.dmlguides import DmlGuides
    from dotnet.drawing import RectangleF
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')


def _to_float32(value: float) -> float:
    """Round a double to the nearest float32, as a C# (float) cast does."""
    try:
        return struct.unpack("f", struct.pack("f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


class DmlTextBoxRect:
    def __init__(self, l: str, t: str, r: str, b: str) -> None:
        self.__left: str = l
        self.__top: str = t
        self.__right: str = r
        self.__bottom: str = b

    @property
    def bottom(self) -> str:
        return self.__bottom

    def clone(self) -> DmlTextBoxRect:
        other = DmlTextBoxRect.__new__(DmlTextBoxRect)
        other.__dict__.update(self.__dict__)
        return other

    def get_rectangle(self, guides: DmlGuides, isUpArrow: bool) -> RectangleF:
        try:
            l = self.get_value(self.__left, guides)
            t = self.get_value(self.__top, guides)
            r = self.get_value(self.__right, guides)
            b = self.get_value(self.__bottom, guides)
            result = RectangleF.from_ltrb(l, t, r, b)
            if isUpArrow:
                # WORDSNET-15365 "upArrow" shape is an exception, height specifies Y position instead of height.
                # And height should be calculated as difference between real shape height and Y position.
                height = self.get_value("h", guides)
                result = RectangleF(result.x, result.height, result.width, height - result.height)

            return result
        except Exception:
            return RectangleF.empty

    @staticmethod
    def get_value(value: str, guides: DmlGuides) -> float:
        result = NrxXmlReader.try_convert_universal_measure_to_emus(value, None)
        if not math.isnan(result):
            return _to_float32(result)

        return _to_float32(guides.get_value(value))

    @property
    def left(self) -> str:
        return self.__left

    @property
    def right(self) -> str:
        return self.__right

    @property
    def top(self) -> str:
        return self.__top
from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.fonts.embeddedopentype.ctf import tripletencoding
else:
    tripletencoding = _lazy_import(globals(), 'tripletencoding', 'aspose.foundation.fonts.embeddedopentype.ctf', 'tripletencoding')


class CtfGlyphPoint:
    def __init__(self) -> None:
        self.X: int = 0
        self.Y: int = 0
        self.IsOnCurve: bool = False

    @staticmethod
    def read(reader: BigEndianBinaryReader, flag: int) -> CtfGlyphPoint:
        point = CtfGlyphPoint()
        tripletencoding.TripletEncoding.read_triplet(reader, flag, point)
        return point
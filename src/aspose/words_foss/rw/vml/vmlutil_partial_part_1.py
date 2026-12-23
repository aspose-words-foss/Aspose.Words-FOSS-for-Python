from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from aspose.foundation.crypto.crcmaker import CrcMaker
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    CrcMaker = _lazy_import(globals(), 'CrcMaker', 'aspose.foundation.crypto.crcmaker', 'CrcMaker')


def calculate_diagram_hash(shapeName: str) -> int:
    # RK MS Word 2007 prepends # before the shape name and looks like it has to be excluded from hash.
    namebytes = Encoding.unicode.get_bytes(shapeName.strip('#'))

    crc_maker = CrcMaker()
    return crc_maker.make_crc(namebytes)
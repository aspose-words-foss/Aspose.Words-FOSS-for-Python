from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.rw.doc.fclcb import FcLcb
else:
    FcLcb = _lazy_import(globals(), 'FcLcb', 'aspose.words_foss.rw.doc.fclcb', 'FcLcb')


class RgFcLcb2000:
    def __init__(self) -> None:
        self.PlcfTch: FcLcb = FcLcb()            # 0x382
        self.RmdfThreading: FcLcb = FcLcb()      # 0x38a
        self.Mid: FcLcb = FcLcb()                # 0x392
        self.SttbRgtplc: FcLcb = FcLcb()         # 0x39a
        self.MsoEnvelope: FcLcb = FcLcb()        # 0x3a2
        self.PlcfLad: FcLcb = FcLcb()            # 0x3aa
        self.RgDofr: FcLcb = FcLcb()             # 0x3b2
        self.Plcosl: FcLcb = FcLcb()             # 0x3ba
        self.PlcfCookieOld: FcLcb = FcLcb()      # 0x3c2
        self.PgdMotherOld: FcLcb = FcLcb()       # 0x3ca
        self.BkdMotherOld: FcLcb = FcLcb()       # 0x3d2
        self.PgdFtnOld: FcLcb = FcLcb()          # 0x3da
        self.BkdFtnOld: FcLcb = FcLcb()          # 0x3e2
        self.PgdEdnOld: FcLcb = FcLcb()          # 0x3ea
        self.BkdEdnOld: FcLcb = FcLcb()          # 0x3f2

    @property
    def has_envelope_data(self) -> bool:
        return self.MsoEnvelope.Lcb > 0

    @property
    def has_grammar_checker_options(self) -> bool:
        return self.Plcosl.Lcb > 0

    @property
    def has_hybrid_list_formats(self) -> bool:
        return self.SttbRgtplc.Lcb > 0

    @property
    def has_language_auto_detect_data(self) -> bool:
        return self.PlcfLad.Lcb > 0

    @property
    def has_threading_data(self) -> bool:
        return self.RmdfThreading.Lcb > 0

    def read(self, reader: BinaryReader) -> None:
        self.PlcfTch.read(reader)
        self.RmdfThreading.read(reader)
        # 95
        self.Mid.read(reader)
        self.SttbRgtplc.read(reader)
        self.MsoEnvelope.read(reader)
        self.PlcfLad.read(reader)
        self.RgDofr.read(reader)
        # 100
        self.Plcosl.read(reader)
        self.PlcfCookieOld.read(reader)
        self.PgdMotherOld.read(reader)
        self.BkdMotherOld.read(reader)
        self.PgdFtnOld.read(reader)
        # 105
        self.BkdFtnOld.read(reader)
        self.PgdEdnOld.read(reader)
        self.BkdEdnOld.read(reader)

    def set_dummy_fc(self, fc: int) -> None:
        self.PlcfTch.Fc = fc

    def write(self, writer: BinaryWriter) -> None:
        self.PlcfTch.write(writer)
        self.RmdfThreading.write(writer)
        # 95
        self.Mid.write(writer)
        self.SttbRgtplc.write(writer)
        self.MsoEnvelope.write(writer)
        self.PlcfLad.write(writer)
        self.RgDofr.write(writer)
        # 100
        self.Plcosl.write(writer)
        self.PlcfCookieOld.write(writer)
        self.PgdMotherOld.write(writer)
        self.BkdMotherOld.write(writer)
        self.PgdFtnOld.write(writer)
        # 105
        self.BkdFtnOld.write(writer)
        self.PgdEdnOld.write(writer)
        self.BkdEdnOld.write(writer)
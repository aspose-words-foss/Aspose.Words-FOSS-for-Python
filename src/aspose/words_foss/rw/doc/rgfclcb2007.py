from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.rw.doc.fclcb import FcLcb
else:
    FcLcb = _lazy_import(globals(), 'FcLcb', 'aspose.words_foss.rw.doc.fclcb', 'FcLcb')


class RgFcLcb2007:
    def __init__(self) -> None:
        self.Plcfmthd: FcLcb = FcLcb()
        self.SttbfBkmkMoveFrom: FcLcb = FcLcb()
        self.PlcfBkfMoveFrom: FcLcb = FcLcb()
        self.PlcfBklMoveFrom: FcLcb = FcLcb()
        self.SttbfBkmkMoveTo: FcLcb = FcLcb()
        self.PlcfBkfMoveTo: FcLcb = FcLcb()
        self.PlcfBklMoveTo: FcLcb = FcLcb()
        self.Unused1: FcLcb = FcLcb()
        self.Unused2: FcLcb = FcLcb()
        self.Unused3: FcLcb = FcLcb()
        self.SttbfBkmkArto: FcLcb = FcLcb()
        self.PlcfBkfArto: FcLcb = FcLcb()
        self.PlcfBklArto: FcLcb = FcLcb()
        self.ArtoData: FcLcb = FcLcb()
        self.Unused4: FcLcb = FcLcb()
        self.Unused5: FcLcb = FcLcb()
        self.Unused6: FcLcb = FcLcb()
        self.OssTheme: FcLcb = FcLcb()
        self.ColorSchemeMapping: FcLcb = FcLcb()

    def read(self, reader: BinaryReader) -> None:
        # Read this only for testing purposes.
        self.Plcfmthd.read(reader)
        self.SttbfBkmkMoveFrom.read(reader)
        self.PlcfBkfMoveFrom.read(reader)
        self.PlcfBklMoveFrom.read(reader)
        self.SttbfBkmkMoveTo.read(reader)
        self.PlcfBkfMoveTo.read(reader)
        self.PlcfBklMoveTo.read(reader)
        self.Unused1.read(reader)
        self.Unused2.read(reader)
        self.Unused3.read(reader)
        self.SttbfBkmkArto.read(reader)
        self.PlcfBkfArto.read(reader)
        self.PlcfBklArto.read(reader)
        self.ArtoData.read(reader)
        self.Unused4.read(reader)
        self.Unused5.read(reader)
        self.Unused6.read(reader)
        self.OssTheme.read(reader)
        self.ColorSchemeMapping.read(reader)

    def write(self, writer: BinaryWriter) -> None:
        self.Plcfmthd.write(writer)
        self.SttbfBkmkMoveFrom.write(writer)
        self.PlcfBkfMoveFrom.write(writer)
        self.PlcfBklMoveFrom.write(writer)
        self.SttbfBkmkMoveTo.write(writer)
        self.PlcfBkfMoveTo.write(writer)
        self.PlcfBklMoveTo.write(writer)
        self.Unused1.write(writer)
        self.Unused2.write(writer)
        self.Unused3.write(writer)
        self.SttbfBkmkArto.write(writer)
        self.PlcfBkfArto.write(writer)
        self.PlcfBklArto.write(writer)
        self.ArtoData.write(writer)
        self.Unused4.write(writer)
        self.Unused5.write(writer)
        self.Unused6.write(writer)
        self.OssTheme.write(writer)
        self.ColorSchemeMapping.write(writer)
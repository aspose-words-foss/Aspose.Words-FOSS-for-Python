from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.rw.doc.fclcb import FcLcb
else:
    FcLcb = _lazy_import(globals(), 'FcLcb', 'aspose.words_foss.rw.doc.fclcb', 'FcLcb')


class RgFcLcb2002:
    def __init__(self) -> None:
        self.__unused_2: FcLcb = FcLcb()
        self.PlcfPgp: FcLcb = FcLcb()
        self.Plcfuim: FcLcb = FcLcb()
        self.PlfguidUim: FcLcb = FcLcb()
        self.AtrdExtra: FcLcb = FcLcb()
        self.Plrsid: FcLcb = FcLcb()
        self.SttbfBkmkFactoid: FcLcb = FcLcb()
        self.PlcfBkfFactoid: FcLcb = FcLcb()
        self.Plcfcookie: FcLcb = FcLcb()
        self.PlcfBklFactoid: FcLcb = FcLcb()
        self.FactoidData: FcLcb = FcLcb()
        self.DocUndo: FcLcb = FcLcb()
        self.SttbfBkmkFcc: FcLcb = FcLcb()
        self.PlcfBkfFcc: FcLcb = FcLcb()
        self.__plcf_bkl_fcc: FcLcb = FcLcb()
        self.SttbfbkmkBPRepairs: FcLcb = FcLcb()
        self.PlcfbkfBPRepairs: FcLcb = FcLcb()
        self.PlcfbklBPRepairs: FcLcb = FcLcb()
        self.PmsNew: FcLcb = FcLcb()
        self.ODSO: FcLcb = FcLcb()
        self.PlcfpmiOldXP: FcLcb = FcLcb()
        self.PlcfpmiNewXP: FcLcb = FcLcb()
        self.PlcfpmiMixedXP: FcLcb = FcLcb()
        self.EncryptedProps: FcLcb = FcLcb()
        self.Plcffactoid: FcLcb = FcLcb()
        self.PlcflvcOldXP: FcLcb = FcLcb()
        self.PlcflvcNewXP: FcLcb = FcLcb()
        self.PlcflvcMixedXP: FcLcb = FcLcb()

    @property
    def has_consistency_checker_bookmarks(self) -> bool:
        return (self.SttbfBkmkFcc.Lcb > 0) or (self.PlcfBkfFcc.Lcb > 0) or (self.__plcf_bkl_fcc.Lcb > 0)

    @property
    def has_grammar_checker_cookies(self) -> bool:
        return self.Plcfcookie.Lcb > 0

    @property
    def has_repair_bookmarks(self) -> bool:
        return (self.SttbfbkmkBPRepairs.Lcb > 0) or (self.PlcfbkfBPRepairs.Lcb > 0) or (self.PlcfbklBPRepairs.Lcb > 0)

    @property
    def has_smart_tag_recognizer_data(self) -> bool:
        return self.Plcffactoid.Lcb > 0

    @property
    def has_text_framework_data(self) -> bool:
        return (self.PlfguidUim.Lcb > 0) or (self.Plcfuim.Lcb > 0)

    def read(self, reader: BinaryReader) -> None:
        # 108
        self.__unused_2.read(reader)  # 0x3fa
        self.PlcfPgp.read(reader)  # 0x402

        # RK According to the spec, end of Word 2000 data is here.

        self.Plcfuim.read(reader)  # 0x40a
        # 110
        self.PlfguidUim.read(reader)  # 0x412
        self.AtrdExtra.read(reader)  # 0x41a
        self.Plrsid.read(reader)  # 0x422
        self.SttbfBkmkFactoid.read(reader)  # 0x42a
        self.PlcfBkfFactoid.read(reader)  # 0x432
        # 115
        self.Plcfcookie.read(reader)  # 0x43a
        self.PlcfBklFactoid.read(reader)  # 0x442
        self.FactoidData.read(reader)  # 0x44a
        self.DocUndo.read(reader)  # 0x452
        self.SttbfBkmkFcc.read(reader)  # 0x45a
        # 120
        self.PlcfBkfFcc.read(reader)  # 0x462
        self.__plcf_bkl_fcc.read(reader)  # 0x46a
        self.SttbfbkmkBPRepairs.read(reader)  # 0x472
        self.PlcfbkfBPRepairs.read(reader)  # 0x47a
        self.PlcfbklBPRepairs.read(reader)  # 0x482
        # 125
        self.PmsNew.read(reader)  # 0x48a
        self.ODSO.read(reader)  # 0x492
        self.PlcfpmiOldXP.read(reader)  # 0x49a
        self.PlcfpmiNewXP.read(reader)  # 0x4a2
        self.PlcfpmiMixedXP.read(reader)  # 0x4aa
        # 130
        self.EncryptedProps.read(reader)  # 0x4b2
        self.Plcffactoid.read(reader)  # 0x4ba
        self.PlcflvcOldXP.read(reader)  # 0x4c2
        self.PlcflvcNewXP.read(reader)  # 0x4ca
        self.PlcflvcMixedXP.read(reader)  # 0x4d2

    def write(self, writer: BinaryWriter) -> None:
        # 108
        self.__unused_2.write(writer)  # 0x3fa
        self.PlcfPgp.write(writer)  # 0x402

        # RK According to the spec, end of Word 2000 data is here.

        self.Plcfuim.write(writer)  # 0x40a
        # 110
        self.PlfguidUim.write(writer)  # 0x412
        self.AtrdExtra.write(writer)  # 0x41a
        self.Plrsid.write(writer)  # 0x422
        self.SttbfBkmkFactoid.write(writer)  # 0x42a
        self.PlcfBkfFactoid.write(writer)  # 0x432
        # 115
        self.Plcfcookie.write(writer)  # 0x43a
        self.PlcfBklFactoid.write(writer)  # 0x442
        self.FactoidData.write(writer)  # 0x44a
        self.DocUndo.write(writer)  # 0x452
        self.SttbfBkmkFcc.write(writer)  # 0x45a
        # 120
        self.PlcfBkfFcc.write(writer)  # 0x462
        self.__plcf_bkl_fcc.write(writer)  # 0x46a
        self.SttbfbkmkBPRepairs.write(writer)  # 0x472
        self.PlcfbkfBPRepairs.write(writer)  # 0x47a
        self.PlcfbklBPRepairs.write(writer)  # 0x482
        # 125
        self.PmsNew.write(writer)  # 0x48a
        self.ODSO.write(writer)  # 0x492
        self.PlcfpmiOldXP.write(writer)  # 0x49a
        self.PlcfpmiNewXP.write(writer)  # 0x4a2
        self.PlcfpmiMixedXP.write(writer)  # 0x4aa
        # 130
        self.EncryptedProps.write(writer)  # 0x4b2
        self.Plcffactoid.write(writer)  # 0x4ba
        self.PlcflvcOldXP.write(writer)  # 0x4c2
        self.PlcflvcNewXP.write(writer)  # 0x4ca
        self.PlcflvcMixedXP.write(writer)  # 0x4d2
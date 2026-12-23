from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.rw.doc.fclcb import FcLcb
else:
    FcLcb = _lazy_import(globals(), 'FcLcb', 'aspose.words_foss.rw.doc.fclcb', 'FcLcb')


class RgFcLcb2003:
    def __init__(self) -> None:
        self.Hplxsdr: FcLcb = FcLcb()
        self.SttbfBkmkSdt: FcLcb = FcLcb()
        self.PlcfBkfSdt: FcLcb = FcLcb()
        self.PlcfBklSdt: FcLcb = FcLcb()
        self.CustomXForm: FcLcb = FcLcb()
        self.SttbfBkmkProt: FcLcb = FcLcb()
        self.PlcfBkfProt: FcLcb = FcLcb()
        self.PlcfBklProt: FcLcb = FcLcb()
        self.SttbProtUser: FcLcb = FcLcb()
        self.Unused: FcLcb = FcLcb()
        self.PlcfpmiOld: FcLcb = FcLcb()
        self.PlcfpmiOldInline: FcLcb = FcLcb()
        self.PlcfpmiNew: FcLcb = FcLcb()
        self.PlcfpmiNewInline: FcLcb = FcLcb()
        self.PlcflvcOld: FcLcb = FcLcb()
        self.PlcflvcOldInline: FcLcb = FcLcb()
        self.PlcflvcNew: FcLcb = FcLcb()
        self.PlcflvcNewInline: FcLcb = FcLcb()
        self.PgdMother: FcLcb = FcLcb()
        self.BkdMother: FcLcb = FcLcb()
        self.AfdMother: FcLcb = FcLcb()
        self.PgdFtn: FcLcb = FcLcb()
        self.BkdFtn: FcLcb = FcLcb()
        self.AfdFtn: FcLcb = FcLcb()
        self.PgdEdn: FcLcb = FcLcb()
        self.BkdEdn: FcLcb = FcLcb()
        self.AfdEdn: FcLcb = FcLcb()
        self.Afd: FcLcb = FcLcb()

    @property
    def has_revisions_author_selection(self) -> bool:
        return self.Afd.Lcb > 0

    def read(self, reader: BinaryReader) -> None:
        self.Hplxsdr.read(reader)
        self.SttbfBkmkSdt.read(reader)
        self.PlcfBkfSdt.read(reader)
        self.PlcfBklSdt.read(reader)
        self.CustomXForm.read(reader)
        self.SttbfBkmkProt.read(reader)
        self.PlcfBkfProt.read(reader)
        self.PlcfBklProt.read(reader)
        self.SttbProtUser.read(reader)

        # Below fields are ignored and ain't written but read them for test reason.
        self.Unused.read(reader)
        self.PlcfpmiOld.read(reader)
        self.PlcfpmiOldInline.read(reader)
        self.PlcfpmiNew.read(reader)
        self.PlcfpmiNewInline.read(reader)
        self.PlcflvcOld.read(reader)
        self.PlcflvcOldInline.read(reader)
        self.PlcflvcNew.read(reader)
        self.PlcflvcNewInline.read(reader)
        self.PgdMother.read(reader)
        self.BkdMother.read(reader)
        self.AfdMother.read(reader)
        self.PgdFtn.read(reader)
        self.BkdFtn.read(reader)
        self.AfdFtn.read(reader)
        self.PgdEdn.read(reader)
        self.BkdEdn.read(reader)
        self.AfdEdn.read(reader)
        self.Afd.read(reader)

    def write(self, writer: BinaryWriter, dummyFc: int) -> None:
        self.Hplxsdr.write(writer)
        self.SttbfBkmkSdt.write(writer)
        self.PlcfBkfSdt.write(writer)
        self.PlcfBklSdt.write(writer)
        self.CustomXForm.write(writer)

        self.SttbfBkmkProt.write(writer)
        self.PlcfBkfProt.write(writer)
        self.PlcfBklProt.write(writer)
        self.SttbProtUser.write(writer)

        # This MUST be zero per spec. Otherwise BffValidator fails.
        self.Unused.Fc = 0
        self.Unused.Lcb = 0

        self.PlcfpmiOld.Fc = dummyFc
        self.PlcfpmiOldInline.Fc = dummyFc
        self.PlcfpmiNew.Fc = dummyFc
        self.PlcfpmiNewInline.Fc = dummyFc
        self.PlcflvcOld.Fc = dummyFc
        self.PlcflvcOldInline.Fc = dummyFc
        self.PlcflvcNew.Fc = dummyFc
        self.PlcflvcNewInline.Fc = dummyFc
        self.PgdMother.Fc = dummyFc
        self.BkdMother.Fc = dummyFc
        self.AfdMother.Fc = dummyFc
        self.PgdFtn.Fc = dummyFc
        self.BkdFtn.Fc = dummyFc
        self.AfdFtn.Fc = dummyFc
        self.PgdEdn.Fc = dummyFc
        self.BkdEdn.Fc = dummyFc
        self.AfdEdn.Fc = dummyFc
        self.Afd.Fc = dummyFc

        self.Unused.write(writer)
        self.PlcfpmiOld.write(writer)
        self.PlcfpmiOldInline.write(writer)
        self.PlcfpmiNew.write(writer)
        self.PlcfpmiNewInline.write(writer)
        self.PlcflvcOld.write(writer)
        self.PlcflvcOldInline.write(writer)
        self.PlcflvcNew.write(writer)
        self.PlcflvcNewInline.write(writer)
        self.PgdMother.write(writer)
        self.BkdMother.write(writer)
        self.AfdMother.write(writer)
        self.PgdFtn.write(writer)
        self.BkdFtn.write(writer)
        self.AfdFtn.write(writer)
        self.PgdEdn.write(writer)
        self.BkdEdn.write(writer)
        self.AfdEdn.write(writer)
        self.Afd.write(writer)
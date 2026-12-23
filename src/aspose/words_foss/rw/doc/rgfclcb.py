from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.doc.fclcb import FcLcb
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
else:
    FcLcb = _lazy_import(globals(), 'FcLcb', 'aspose.words_foss.rw.doc.fclcb', 'FcLcb')


class RgFcLcb:
    def __init__(self) -> None:
        self.StshfOrig = FcLcb()
        self.Stshf = FcLcb()
        self.PlcffndRef = FcLcb()
        self.PlcffndTxt = FcLcb()
        self.PlcfAndRef = FcLcb()
        self.PlcfAndTxt = FcLcb()
        self.PlcfSed = FcLcb()
        self.PlcPad = FcLcb()
        self.PlcfPhe = FcLcb()
        self.SttbfGlsy = FcLcb()
        self.PlcfGlsy = FcLcb()
        self.PlcfHdd = FcLcb()
        self.PlcfBteChpx = FcLcb()
        self.PlcfBtePapx = FcLcb()
        self.PlcfSea = FcLcb()
        self.SttbfFfn = FcLcb()
        self.PlcfFldMom = FcLcb()
        self.PlcfFldHdr = FcLcb()
        self.PlcfFldFtn = FcLcb()
        self.PlcfFldAtn = FcLcb()
        self.PlcfFldMcr = FcLcb()
        self.SttbfBkmk = FcLcb()
        self.PlcfBkf = FcLcb()
        self.PlcfBkl = FcLcb()
        self.Cmds = FcLcb()
        self.__plcf_mcr = FcLcb()
        self.SttbfMcr = FcLcb()
        self.PrDrvr = FcLcb()
        self.PrEnvPort = FcLcb()
        self.PrEnvLand = FcLcb()
        self.Wss = FcLcb()
        self.Dop = FcLcb()
        self.SttbfAssoc = FcLcb()
        self.Clx = FcLcb()
        self.PlcfPgdFtn = FcLcb()
        self.AutosaveSource = FcLcb()
        self.GrpXstAtnOwners = FcLcb()
        self.SttbfAtnBkmk = FcLcb()
        self.PlcfdoaMom = FcLcb()
        self.PlcfdoaHdr = FcLcb()
        self.PlcfSpaMom = FcLcb()
        self.PlcfSpaHdr = FcLcb()
        self.PlcfAtnBkf = FcLcb()
        self.PlcfAtnBkl = FcLcb()
        self.Pms = FcLcb()
        self.FormFldSttbs = FcLcb()
        self.PlcfendRef = FcLcb()
        self.PlcfendTxt = FcLcb()
        self.PlcfFldEdn = FcLcb()
        self.PlcfpgdEdn = FcLcb()
        self.DggInfo = FcLcb()
        self.SttbfRMark = FcLcb()
        self.SttbfCaption = FcLcb()
        self.SttbfAutoCaption = FcLcb()
        self.PlcfWkb = FcLcb()
        self.PlcfSpl = FcLcb()
        self.PlcftxbxTxt = FcLcb()
        self.PlcfFldTxbx = FcLcb()
        self.PlcfHdrtxbxTxt = FcLcb()
        self.PlcffldHdrTxbx = FcLcb()
        self.StwUser = FcLcb()
        self.SttbTtmbd = FcLcb()
        self.CookieData = FcLcb()
        self.PgdMotherOldOld = FcLcb()
        self.BkdMotherOldOld = FcLcb()
        self.PgdFtnOldOld = FcLcb()
        self.BkdFtnOldOld = FcLcb()
        self.PgdEdnOldOld = FcLcb()
        self.BkdEdnOldOld = FcLcb()
        self.SttbfIntlFld = FcLcb()
        self.RouteSlip = FcLcb()
        self.SttbSavedBy = FcLcb()
        self.SttbFnm = FcLcb()
        self.PlcfLst = FcLcb()
        self.PlfLfo = FcLcb()
        self.PlcfTxbxBkd = FcLcb()
        self.PlcfTxbxHdrBkd = FcLcb()
        self.DocUndoWord9 = FcLcb()
        self.Rgbuse = FcLcb()
        self.Usp = FcLcb()
        self.Uskf = FcLcb()
        self.PlcupcRgbUse = FcLcb()
        self.PlcupcUsp = FcLcb()
        self.SttbGlsyStyle = FcLcb()
        self.Plgosl = FcLcb()
        self.Plcocx = FcLcb()
        self.PlcfBteLvc = FcLcb()
        self.__dw_low_date_time = 0
        self.__dw_high_date_time = 0
        self.PlcfLvcPre10 = FcLcb()
        self.PlcfAsumy = FcLcb()
        self.PlcfGram = FcLcb()
        self.SttbListNames = FcLcb()
        self.SttbfUssr = FcLcb()

    @property
    def has_auto_captions(self) -> bool:
        return self.SttbfCaption.Lcb > 0 or self.SttbfAutoCaption.Lcb > 0

    @property
    def has_auto_summary_priorities(self) -> bool:
        return self.PlcfAsumy.Lcb > 0

    @property
    def has_deprecated_ocx_data(self) -> bool:
        return self.Plcocx.Lcb > 0

    @property
    def has_grammar_checker_data(self) -> bool:
        return self.CookieData.Lcb > 0 or self.Plgosl.Lcb > 0 or self.PlcfGram.Lcb > 0

    @property
    def has_last_selection_data(self) -> bool:
        return self.Wss.Lcb > 0

    @property
    def has_printer_driver_data(self) -> bool:
        return self.PrDrvr.Lcb > 0 or self.PrEnvPort.Lcb > 0 or self.PrEnvLand.Lcb > 0

    @property
    def has_route_slip(self) -> bool:
        return self.RouteSlip.Lcb > 0

    @property
    def has_save_history(self) -> bool:
        return self.SttbSavedBy.Lcb > 0

    @property
    def has_spell_checker_data(self) -> bool:
        return self.PlcfSpl.Lcb > 0

    @property
    def has_versioning(self) -> bool:
        return (
            self.DocUndoWord9.Lcb > 0
            or self.Rgbuse.Lcb > 0
            or self.Usp.Lcb > 0
            or self.Uskf.Lcb > 0
            or self.PlcupcRgbUse.Lcb > 0
            or self.PlcupcUsp.Lcb > 0
            or self.SttbfUssr.Lcb > 0
        )

    def read(self, reader: BinaryReader) -> None:
        # 0
        self.StshfOrig.read(reader)
        self.Stshf.read(reader)
        self.PlcffndRef.read(reader)
        self.PlcffndTxt.read(reader)
        self.PlcfAndRef.read(reader)
        self.PlcfAndTxt.read(reader)
        self.PlcfSed.read(reader)
        self.PlcPad.read(reader)
        self.PlcfPhe.read(reader)
        self.SttbfGlsy.read(reader)
        # 10
        self.PlcfGlsy.read(reader)
        self.PlcfHdd.read(reader)
        self.PlcfBteChpx.read(reader)
        self.PlcfBtePapx.read(reader)
        self.PlcfSea.read(reader)
        self.SttbfFfn.read(reader)
        self.PlcfFldMom.read(reader)
        self.PlcfFldHdr.read(reader)
        self.PlcfFldFtn.read(reader)
        self.PlcfFldAtn.read(reader)
        # 20
        self.PlcfFldMcr.read(reader)
        self.SttbfBkmk.read(reader)
        self.PlcfBkf.read(reader)
        self.PlcfBkl.read(reader)
        self.Cmds.read(reader)
        self.__plcf_mcr.read(reader)
        self.SttbfMcr.read(reader)
        self.PrDrvr.read(reader)
        self.PrEnvPort.read(reader)
        self.PrEnvLand.read(reader)
        # 30
        self.Wss.read(reader)
        self.Dop.read(reader)
        self.SttbfAssoc.read(reader)
        self.Clx.read(reader)
        self.PlcfPgdFtn.read(reader)
        self.AutosaveSource.read(reader)
        self.GrpXstAtnOwners.read(reader)
        self.SttbfAtnBkmk.read(reader)
        self.PlcfdoaMom.read(reader)
        self.PlcfdoaHdr.read(reader)
        # 40
        self.PlcfSpaMom.read(reader)
        self.PlcfSpaHdr.read(reader)
        self.PlcfAtnBkf.read(reader)
        self.PlcfAtnBkl.read(reader)
        self.Pms.read(reader)
        self.FormFldSttbs.read(reader)
        self.PlcfendRef.read(reader)
        self.PlcfendTxt.read(reader)
        self.PlcfFldEdn.read(reader)
        self.PlcfpgdEdn.read(reader)
        # 50
        self.DggInfo.read(reader)
        self.SttbfRMark.read(reader)
        self.SttbfCaption.read(reader)
        self.SttbfAutoCaption.read(reader)
        self.PlcfWkb.read(reader)
        # 55
        self.PlcfSpl.read(reader)
        self.PlcftxbxTxt.read(reader)
        self.PlcfFldTxbx.read(reader)
        self.PlcfHdrtxbxTxt.read(reader)
        self.PlcffldHdrTxbx.read(reader)
        # 60
        self.StwUser.read(reader)
        self.SttbTtmbd.read(reader)
        self.CookieData.read(reader)
        self.PgdMotherOldOld.read(reader)
        self.BkdMotherOldOld.read(reader)
        # 65
        self.PgdFtnOldOld.read(reader)
        self.BkdFtnOldOld.read(reader)
        self.PgdEdnOldOld.read(reader)
        self.BkdEdnOldOld.read(reader)
        self.SttbfIntlFld.read(reader)
        # 70
        self.RouteSlip.read(reader)
        self.SttbSavedBy.read(reader)
        self.SttbFnm.read(reader)
        self.PlcfLst.read(reader)
        self.PlfLfo.read(reader)
        # 75
        self.PlcfTxbxBkd.read(reader)
        self.PlcfTxbxHdrBkd.read(reader)
        self.DocUndoWord9.read(reader)
        self.Rgbuse.read(reader)
        self.Usp.read(reader)
        # 80
        self.Uskf.read(reader)
        self.PlcupcRgbUse.read(reader)
        self.PlcupcUsp.read(reader)
        self.SttbGlsyStyle.read(reader)
        self.Plgosl.read(reader)
        # 85
        self.Plcocx.read(reader)
        self.PlcfBteLvc.read(reader)
        self.__dw_low_date_time = reader.read_int_32()
        self.__dw_high_date_time = reader.read_int_32()
        self.PlcfLvcPre10.read(reader)
        self.PlcfAsumy.read(reader)
        # 90
        self.PlcfGram.read(reader)
        self.SttbListNames.read(reader)
        self.SttbfUssr.read(reader)

    def read_word_60_part_1(self, reader: BinaryReader) -> None:
        self.StshfOrig.read(reader)
        self.Stshf.read(reader)
        self.PlcffndRef.read(reader)
        self.PlcffndTxt.read(reader)
        self.PlcfAndRef.read(reader)
        self.PlcfAndTxt.read(reader)
        self.PlcfSed.read(reader)
        self.PlcPad.read(reader)
        self.PlcfPhe.read(reader)
        self.SttbfGlsy.read(reader)
        # 10
        self.PlcfGlsy.read(reader)
        self.PlcfHdd.read(reader)
        self.PlcfBteChpx.read(reader)
        self.PlcfBtePapx.read(reader)
        self.PlcfSea.read(reader)
        self.SttbfFfn.read(reader)
        self.PlcfFldMom.read(reader)
        self.PlcfFldHdr.read(reader)
        self.PlcfFldFtn.read(reader)
        self.PlcfFldAtn.read(reader)
        # 20
        self.PlcfFldMcr.read(reader)
        self.SttbfBkmk.read(reader)
        self.PlcfBkf.read(reader)
        self.PlcfBkl.read(reader)
        self.Cmds.read(reader)
        self.__plcf_mcr.read(reader)
        self.SttbfMcr.read(reader)
        self.PrDrvr.read(reader)
        self.PrEnvPort.read(reader)
        self.PrEnvLand.read(reader)
        # 30
        self.Wss.read(reader)
        self.Dop.read(reader)
        self.SttbfAssoc.read(reader)
        self.Clx.read(reader)
        self.PlcfPgdFtn.read(reader)
        self.AutosaveSource.read(reader)
        self.GrpXstAtnOwners.read(reader)
        self.SttbfAtnBkmk.read(reader)

    def read_word_60_part_2(self, reader: BinaryReader) -> None:
        self.PlcfdoaMom.read(reader)
        self.PlcfdoaHdr.read(reader)
        # 40
        FcLcb().read(reader)  # unused1
        FcLcb().read(reader)  # unused2

        self.PlcfAtnBkf.read(reader)
        self.PlcfAtnBkl.read(reader)
        self.Pms.read(reader)
        self.FormFldSttbs.read(reader)
        self.PlcfendRef.read(reader)
        self.PlcfendTxt.read(reader)
        self.PlcfFldEdn.read(reader)
        self.PlcfpgdEdn.read(reader)
        # 50
        FcLcb().read(reader)  # unused3
        self.SttbfRMark.read(reader)
        self.SttbfCaption.read(reader)
        self.SttbfAutoCaption.read(reader)
        self.PlcfWkb.read(reader)
        # 55
        FcLcb().read(reader)  # unused4
        self.PlcftxbxTxt.read(reader)
        self.PlcfFldTxbx.read(reader)
        self.PlcfHdrtxbxTxt.read(reader)
        self.PlcffldHdrTxbx.read(reader)
        # 60
        self.StwUser.read(reader)
        self.SttbTtmbd.read(reader)
        FcLcb().read(reader)  # unused5
        self.PgdMotherOldOld.read(reader)
        self.BkdMotherOldOld.read(reader)
        # 65
        self.PgdFtnOldOld.read(reader)
        self.BkdFtnOldOld.read(reader)
        self.PgdEdnOldOld.read(reader)
        self.BkdEdnOldOld.read(reader)
        self.SttbfIntlFld.read(reader)
        # 70
        self.RouteSlip.read(reader)
        self.SttbSavedBy.read(reader)
        self.SttbFnm.read(reader)

    def set_dummy_fc(self, position: int) -> None:
        self.PlcfPhe.Fc = position
        self.PlcfSea.Fc = position
        self.SttbfGlsy.Fc = position
        self.PlcfGlsy.Fc = position

    def write(self, writer: BinaryWriter) -> None:
        self.StshfOrig.write(writer)
        self.Stshf.write(writer)
        self.PlcffndRef.write(writer)
        self.PlcffndTxt.write(writer)
        self.PlcfAndRef.write(writer)
        # 5
        self.PlcfAndTxt.write(writer)
        self.PlcfSed.write(writer)
        self.PlcPad.write(writer)
        self.PlcfPhe.write(writer)
        self.SttbfGlsy.write(writer)
        # 10
        self.PlcfGlsy.write(writer)
        self.PlcfHdd.write(writer)
        self.PlcfBteChpx.write(writer)
        self.PlcfBtePapx.write(writer)
        self.PlcfSea.write(writer)
        # 15
        self.SttbfFfn.write(writer)
        self.PlcfFldMom.write(writer)
        self.PlcfFldHdr.write(writer)
        self.PlcfFldFtn.write(writer)
        self.PlcfFldAtn.write(writer)
        # 20
        self.PlcfFldMcr.write(writer)
        self.SttbfBkmk.write(writer)
        self.PlcfBkf.write(writer)
        self.PlcfBkl.write(writer)
        self.Cmds.write(writer)
        # 25
        self.__plcf_mcr.write(writer)
        self.SttbfMcr.write(writer)
        self.PrDrvr.write(writer)
        self.PrEnvPort.write(writer)
        self.PrEnvLand.write(writer)
        # 30
        self.Wss.write(writer)
        self.Dop.write(writer)
        self.SttbfAssoc.write(writer)
        self.Clx.write(writer)
        self.PlcfPgdFtn.write(writer)
        # 35
        self.AutosaveSource.write(writer)
        self.GrpXstAtnOwners.write(writer)
        self.SttbfAtnBkmk.write(writer)
        self.PlcfdoaMom.write(writer)
        self.PlcfdoaHdr.write(writer)
        # 40
        self.PlcfSpaMom.write(writer)
        self.PlcfSpaHdr.write(writer)
        self.PlcfAtnBkf.write(writer)
        self.PlcfAtnBkl.write(writer)
        self.Pms.write(writer)
        # 45
        self.FormFldSttbs.write(writer)
        self.PlcfendRef.write(writer)
        self.PlcfendTxt.write(writer)
        self.PlcfFldEdn.write(writer)
        self.PlcfpgdEdn.write(writer)
        # 50
        self.DggInfo.write(writer)
        self.SttbfRMark.write(writer)
        self.SttbfCaption.write(writer)
        self.SttbfAutoCaption.write(writer)
        self.PlcfWkb.write(writer)
        # 55
        self.PlcfSpl.write(writer)
        self.PlcftxbxTxt.write(writer)
        self.PlcfFldTxbx.write(writer)
        self.PlcfHdrtxbxTxt.write(writer)
        self.PlcffldHdrTxbx.write(writer)
        # 60
        self.StwUser.write(writer)
        self.SttbTtmbd.write(writer)
        self.CookieData.write(writer)
        self.PgdMotherOldOld.write(writer)
        self.BkdMotherOldOld.write(writer)
        # 65
        self.PgdFtnOldOld.write(writer)
        self.BkdFtnOldOld.write(writer)
        self.PgdEdnOldOld.write(writer)
        self.BkdEdnOldOld.write(writer)
        self.SttbfIntlFld.write(writer)
        # 70
        self.RouteSlip.write(writer)
        self.SttbSavedBy.write(writer)
        self.SttbFnm.write(writer)
        self.PlcfLst.write(writer)
        self.PlfLfo.write(writer)
        # 75
        self.PlcfTxbxBkd.write(writer)
        self.PlcfTxbxHdrBkd.write(writer)
        self.DocUndoWord9.write(writer)
        self.Rgbuse.write(writer)
        self.Usp.write(writer)
        # 80
        self.Uskf.write(writer)
        self.PlcupcRgbUse.write(writer)
        self.PlcupcUsp.write(writer)
        self.SttbGlsyStyle.write(writer)
        self.Plgosl.write(writer)
        # 85
        self.Plcocx.write(writer)
        self.PlcfBteLvc.write(writer)
        writer.write_int_32(self.__dw_low_date_time)
        writer.write_int_32(self.__dw_high_date_time)
        self.PlcfLvcPre10.write(writer)
        self.PlcfAsumy.write(writer)
        # 90
        self.PlcfGram.write(writer)
        self.SttbListNames.write(writer)
        self.SttbfUssr.write(writer)
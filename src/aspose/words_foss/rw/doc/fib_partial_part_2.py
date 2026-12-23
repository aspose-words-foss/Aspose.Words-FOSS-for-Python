from __future__ import annotations
import os
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.doc.fclcb import FcLcb
    from aspose.words_foss.rw.doc.nfibvalue import NFibValue
    from aspose.words_foss.model.nrx.subdoctype import SubDocType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FcLcb = _lazy_import(globals(), 'FcLcb', 'aspose.words_foss.rw.doc.fclcb', 'FcLcb')
    NFibValue = _lazy_import(globals(), 'NFibValue', 'aspose.words_foss.rw.doc.nfibvalue', 'NFibValue')
    SubDocType = _lazy_import(globals(), 'SubDocType', 'aspose.words_foss.model.nrx.subdoctype', 'SubDocType')


class Fib_partial_part_2:
    @property
    def is_pre_word_60(self) -> bool:
        return self.is_pre_word_60_value(self.nFib)

    @staticmethod
    def is_pre_word_60_value(nFib: NFibValue) -> bool:
        return nFib < NFibValue.Word60ForWin

    @property
    def is_valid(self) -> bool:
        if self.cbMac < 0:
            return False

        if self.nFib in (
            NFibValue.Word60ForWin,
            NFibValue.Word60ForMac,
            NFibValue.Value106,
            NFibValue.Value191,
            NFibValue.Word95,
            NFibValue.Word97,
            NFibValue.Word97Empty,
            NFibValue.Word97BiDi,
            NFibValue.Word2000,
            NFibValue.Word2002,
            NFibValue.Word2003,
            NFibValue.Word2007,
        ):
            return True

        return False

    @property
    def is_word_60_ext_char(self) -> bool:
        return self.is_word_60 and self._Fib__f_ext_char

    def read_part_2(self, reader: BinaryReader, offset: int) -> None:
        from aspose.words_foss.rw.doc.fib import Fib

        if self.is_word_60:
            reader.base_stream.seek(offset + 88)

            self.RgFcLcb.read_word_60_part_1(reader)

            reader.read_int_16()  # wSpare4Fib

            self._Fib__pn_chp_first = reader.read_int_16()
            self._Fib__pn_pap_first = reader.read_int_16()
            self._Fib__cpn_bte_chp = reader.read_int_16()
            self._Fib__cpn_bte_pap = reader.read_int_16()

            self.RgFcLcb.read_word_60_part_2(reader)

            # Warnings.
            self.warnings()
            return

        reader.base_stream.seek(offset + Fib.NotEncryptedHeaderLength)

        self._Fib__l_product_created = reader.read_int_32()
        self._Fib__l_product_revised = reader.read_int_32()

        self.ccpText = reader.read_int_32()
        self.ccpFtn = reader.read_int_32()
        self.ccpHdr = reader.read_int_32()
        self._Fib__ccp_mcr = reader.read_int_32()
        self.ccpAtn = reader.read_int_32()
        self.ccpEdn = reader.read_int_32()
        self.ccpTxbx = reader.read_int_32()
        self.ccpHdrTxbx = reader.read_int_32()

        self._Fib__pn_fbp_chp_first = reader.read_int_32()
        self._Fib__pn_chp_first = reader.read_int_32()
        self._Fib__cpn_bte_chp = reader.read_int_32()
        self._Fib__pn_fbp_pap_first = reader.read_int_32()
        self._Fib__pn_pap_first = reader.read_int_32()
        self._Fib__cpn_bte_pap = reader.read_int_32()
        self._Fib__pn_fbp_lvc_first = reader.read_int_32()
        self._Fib__pn_lvc_first = reader.read_int_32()
        self._Fib__cpn_bte_lvc = reader.read_int_32()
        self._Fib__fc_island_first = reader.read_int_32()
        self._Fib__fc_island_lim = reader.read_int_32()

        # This is the count of pairs of longs.
        # The offset at this point is 154 (0x9a).
        self._Fib__cb_rg_fc_lcb = reader.read_u_int_16()
        fc_lcb_pos = int(reader.base_stream.tell())

        # Beginning of array of FC/LCB pairs.
        self.RgFcLcb.read(reader)

        # End of table as documented per Word 97 specification.
        # Offset here is 0x382, meaning only 93 Fc/Lcb pairs have been read so far.
        # All tables from here are for versions greater than Word 97.

        # This block of data is for Word 2000 and later. 108 Fc/Lcb pairs.
        if self._Fib__cb_rg_fc_lcb >= Fib.FcLcbCountWord2000:
            self.RgFcLcb2000.read(reader)

        # This block of data is for Word 2002 and later. 136 Fc/Lcb pairs.
        if self._Fib__cb_rg_fc_lcb >= Fib.FcLcbCountWord2002:
            self.RgFcLcb2002.read(reader)

        # This block of data is for Word 2003 and later. 164 Fc/Lcb pairs.
        if self._Fib__cb_rg_fc_lcb >= Fib.FcLcbCountWord2003:
            self.RgFcLcb2003.read(reader)

        # This block of data is for Word 2007 and later. 183 Fc/Lcb pairs.
        if self._Fib__cb_rg_fc_lcb >= Fib.FcLcbCountWord2007:
            self.RgFcLcb2007.read(reader)

        # This is one more block of properties. I think it was added in Word 2000.
        # We detect it by looking at the number of cfclcb pairs.
        if self._Fib__cb_rg_fc_lcb >= Fib.FcLcbCountWord2000:
            reader.base_stream.seek(fc_lcb_pos + self._Fib__cb_rg_fc_lcb * 8)

            csw_new = reader.read_u_int_16()

            # These are entries I know so far.
            if csw_new >= 2:
                self.RgCswNew = FcLcb(int(reader.base_stream.tell()), csw_new * 2)

                # New FIB value is stored here.
                self.nFib = NFibValue(reader.read_u_int_16())
                # Force NFib to be at least NFibValue.Word2000.
                if self.nFib < NFibValue.Word2000:
                    self.nFib = NFibValue.Word2000
                self.cQuickSaves = reader.read_u_int_16()

        # WORDSNET-11471 Ensure that ccpText is valid.
        total_ccp = (
            self.ccpText + self.ccpFtn + self.ccpHdr + self._Fib__ccp_mcr
            + self.ccpAtn + self.ccpEdn + self.ccpTxbx + self.ccpHdrTxbx + 1
        )
        if self._Fib__f_ext_char:
            total_ccp *= 2

        min_ccp = self.fcMac - 2048
        if (self.nFib == NFibValue.Word97) and (total_ccp < min_ccp):
            # Adjust main subdoc character count and zero all other subdocs.
            self.ccpText = min_ccp
            self.ccpFtn = 0
            self.ccpHdr = 0
            self._Fib__ccp_mcr = 0
            self.ccpAtn = 0
            self.ccpEdn = 0
            self.ccpTxbx = 0
            self.ccpHdrTxbx = 0

        # Warnings.
        self.warnings()

    @property
    def table_stream_name(self) -> str:
        return "1Table" if self.fWhichTblStm else "0Table"

    def to_global_cp(self, subDocType: SubDocType, localCP: int) -> int:
        global_cp = localCP

        if subDocType == SubDocType.Main:
            return global_cp
        global_cp += self.ccpText

        if subDocType == SubDocType.Footnote:
            return global_cp
        global_cp += self.ccpFtn

        if subDocType == SubDocType.Header:
            return global_cp
        global_cp += self.ccpHdr

        global_cp += self._Fib__ccp_mcr

        if subDocType == SubDocType.Comment:
            return global_cp
        global_cp += self.ccpAtn

        if subDocType == SubDocType.Endnote:
            return global_cp
        global_cp += self.ccpEdn

        if subDocType == SubDocType.Textbox:
            return global_cp
        global_cp += self.ccpTxbx

        if subDocType == SubDocType.HeaderTextBox:
            return global_cp

        raise InvalidOperationException("Unknown subdocument type specified.")

    def to_local_cp(self, globalCP: int) -> int:
        local_cp = globalCP

        if local_cp < self.ccpText:
            return local_cp
        local_cp -= self.ccpText

        if local_cp < self.ccpFtn:
            return local_cp
        local_cp -= self.ccpFtn

        if local_cp < self.ccpHdr:
            return local_cp
        local_cp -= self.ccpHdr

        if local_cp < self._Fib__ccp_mcr:
            return local_cp
        local_cp -= self._Fib__ccp_mcr

        if local_cp < self.ccpAtn:
            return local_cp
        local_cp -= self.ccpAtn

        if local_cp < self.ccpEdn:
            return local_cp
        local_cp -= self.ccpEdn

        if local_cp < self.ccpTxbx:
            return local_cp
        local_cp -= self.ccpTxbx

        if local_cp < self.ccpHdrTxbx:
            return local_cp

        raise InvalidOperationException(
            "Attempted to aim " + str(local_cp)
            + " characters past the end of the text. "
        )

    def to_string(self) -> str:
        return stringutil.object_to_log_string(self, "FIB")

    def __str__(self) -> str:
        return self.to_string()

    def write(self, stream: typing.IO[bytes]) -> None:
        writer = BinaryWriter(stream, Encoding.unicode)

        writer.write_u_int_16(self._Fib__w_ident)
        # RK This is what Word 2003 writes. It is an "old" value superseded by nFib at the end of the FIB.
        writer.write_u_int_16(int(NFibValue.Word97))
        writer.write_u_int_16(self._Fib__n_product)
        writer.write_u_int_16(self.lid)
        writer.write_u_int_16(self.pnNext)

        n_bits_16 = 0
        if self.fDot:
            n_bits_16 |= 0x0001
        if self.fGlsy:
            n_bits_16 |= 0x0002
        if self.fComplex:
            n_bits_16 |= 0x0004
        if self.fHasPic:
            n_bits_16 |= 0x0008
        n_bits_16 |= 0xF0 & (self.cQuickSaves << 4)
        if self.fEncrypted:
            n_bits_16 |= 0x0100
        if self.fWhichTblStm:
            n_bits_16 |= 0x0200
        if self.fReadOnlyRecommended:
            n_bits_16 |= 0x0400
        if self.fWriteReservation:
            n_bits_16 |= 0x0800
        if self._Fib__f_ext_char:
            n_bits_16 |= 0x1000
        writer.write_u_int_16(n_bits_16)

        writer.write_u_int_16(self.nFibBack)
        writer.write_int_32(self.lKey)
        writer.write_byte(self._Fib__envr)

        n_bits_8 = 0
        if self._Fib__f_mac:
            n_bits_8 |= 0x0001
        if self._Fib__f_empty_special:
            n_bits_8 |= 0x0002
        if self._Fib__f_load_override_page:
            n_bits_8 |= 0x0004
        if self._Fib__f_future_saved_undo:
            n_bits_8 |= 0x0008
        if self._Fib__f_word_97_saved:
            n_bits_8 |= 0x0010
        writer.write_byte(n_bits_8)

        writer.write_u_int_16(self._Fib__chse)
        writer.write_u_int_16(self._Fib__chse_tables)
        writer.write_int_32(self.fcMin)
        writer.write_int_32(self.fcMac)

        # Beginning of the array of shorts "rgsw".
        writer.write_u_int_16(self._Fib__csw)
        writer.write_u_int_16(self._Fib__w_magic_created)
        writer.write_u_int_16(self._Fib__w_magic_revised)
        writer.write_u_int_16(self._Fib__w_magic_created_private)
        writer.write_u_int_16(self._Fib__w_magic_revised_private)
        # Skip 9 * Int16 unused data.
        writer.seek(9 * 2, os.SEEK_CUR)
        writer.write_u_int_16(self._Fib__lid_fe)
        writer.write_u_int_16(self._Fib__cslw)

        # Beginning of the array of longs "rclw".
        writer.write_int_32(self.cbMac)

        writer.write_int_32(self._Fib__l_product_created)
        writer.write_int_32(self._Fib__l_product_revised)

        writer.write_int_32(self.ccpText)
        writer.write_int_32(self.ccpFtn)
        writer.write_int_32(self.ccpHdr)
        writer.write_int_32(self._Fib__ccp_mcr)
        writer.write_int_32(self.ccpAtn)
        writer.write_int_32(self.ccpEdn)
        writer.write_int_32(self.ccpTxbx)
        writer.write_int_32(self.ccpHdrTxbx)

        writer.write_int_32(self._Fib__pn_fbp_chp_first)
        writer.write_int_32(self._Fib__pn_chp_first)
        writer.write_int_32(self._Fib__cpn_bte_chp)
        writer.write_int_32(self._Fib__pn_fbp_pap_first)
        writer.write_int_32(self._Fib__pn_pap_first)
        writer.write_int_32(self._Fib__cpn_bte_pap)
        writer.write_int_32(self._Fib__pn_fbp_lvc_first)
        writer.write_int_32(self._Fib__pn_lvc_first)
        writer.write_int_32(self._Fib__cpn_bte_lvc)
        writer.write_int_32(self._Fib__fc_island_first)
        writer.write_int_32(self._Fib__fc_island_lim)
        writer.write_u_int_16(self._Fib__cb_rg_fc_lcb)

        # Beginning of array of FC/LCB pairs "rgfclcb".
        fc_lcb_start_pos = int(writer.base_stream.tell())
        # 0
        self.RgFcLcb.write(writer)
        # *** End of Word 97 PLCF pairs.

        self.RgFcLcb2000.write(writer)
        # 0x3fa. End of Word 2000 data. 108 Fc/Lcb pairs.

        # Word 2002 PLCF pairs start here.
        self.RgFcLcb2002.write(writer)
        # 0x4da. End of Word 2002 data. 136 plcf pairs.

        # Some of the Word 2003 PLCF pairs here.
        self.RgFcLcb2003.write(writer, self.RgFcLcb.Clx.Fc)

        # 0x5ba. End of Word 2003 data here. 164 plcf pairs.

        if self.nFib == NFibValue.Word2007:
            self.RgFcLcb2007.write(writer)

        # Verify that all FcLcb pairs are written.
        fc_lcb_pairs_written = (int(writer.base_stream.tell()) - fc_lcb_start_pos) // 8  # 8 bytes each pair.
        dummy_plcf_pairs_to_write = self._Fib__cb_rg_fc_lcb - fc_lcb_pairs_written

        # New array of shorts since Word 2000.
        # Number of the following entries.
        writer.write_u_int_16(2)
        # The actual FIB version.
        writer.write_u_int_16(int(self.nFib))
        # New quick saves value.
        writer.write_u_int_16(0)
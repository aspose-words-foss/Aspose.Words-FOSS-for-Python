from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.doc.fib_partial_part_1 import Fib_partial_part_1
from aspose.words_foss.rw.doc.fib_partial_part_2 import Fib_partial_part_2
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss import assemblyconstants
    from dotnet.encoding import BinaryReader
    from aspose.words_foss.rw.doc.fclcb import FcLcb
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.rw.doc.nfibvalue import NFibValue
    from aspose.words_foss.rw.doc.rgfclcb import RgFcLcb
    from aspose.words_foss.rw.doc.rgfclcb2000 import RgFcLcb2000
    from aspose.words_foss.rw.doc.rgfclcb2002 import RgFcLcb2002
    from aspose.words_foss.rw.doc.rgfclcb2003 import RgFcLcb2003
    from aspose.words_foss.rw.doc.rgfclcb2007 import RgFcLcb2007
else:
    assemblyconstants = _lazy_import(globals(), 'assemblyconstants', 'aspose.words_foss', 'assemblyconstants')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    FcLcb = _lazy_import(globals(), 'FcLcb', 'aspose.words_foss.rw.doc.fclcb', 'FcLcb')
    NFibValue = _lazy_import(globals(), 'NFibValue', 'aspose.words_foss.rw.doc.nfibvalue', 'NFibValue')
    RgFcLcb = _lazy_import(globals(), 'RgFcLcb', 'aspose.words_foss.rw.doc.rgfclcb', 'RgFcLcb')
    RgFcLcb2000 = _lazy_import(globals(), 'RgFcLcb2000', 'aspose.words_foss.rw.doc.rgfclcb2000', 'RgFcLcb2000')
    RgFcLcb2002 = _lazy_import(globals(), 'RgFcLcb2002', 'aspose.words_foss.rw.doc.rgfclcb2002', 'RgFcLcb2002')
    RgFcLcb2003 = _lazy_import(globals(), 'RgFcLcb2003', 'aspose.words_foss.rw.doc.rgfclcb2003', 'RgFcLcb2003')
    RgFcLcb2007 = _lazy_import(globals(), 'RgFcLcb2007', 'aspose.words_foss.rw.doc.rgfclcb2007', 'RgFcLcb2007')


class Fib(Fib_partial_part_1, Fib_partial_part_2):
    NotEncryptedHeaderLength = 68
    FcLcbCountWord97 = 93
    FcLcbCountWord2000 = 108
    FcLcbCountWord2002 = 136
    FcLcbCountWord2003 = 164
    FcLcbCountWord2007 = 183
    __fib_length_word_97 = 0x382
    logSwitch = False

    @overload
    def __init__(self, targetNFib: NFibValue, /) -> None: ...
    @overload
    def __init__(self, reader: BinaryReader, warningCallback: IWarningCallback, offset: int, /) -> None: ...
    def __init__(self, targetNFib: NFibValue | BinaryReader, warningCallback: IWarningCallback = ..., offset: int = ..., /) -> None:
        # Field initializers and zero defaults, which every constructor runs first.
        self.__w_ident: int = 0
        self.nFib: NFibValue = NFibValue(0)
        self.__n_product: int = 0
        self.lid: int = 0
        self.pnNext: int = 0
        self.fDot: bool = False
        self.fGlsy: bool = False
        self.fComplex: bool = False
        self.fHasPic: bool = False
        self.cQuickSaves: int = 0
        self.fEncrypted: bool = False
        self.fWhichTblStm: bool = False
        self.fReadOnlyRecommended: bool = False
        self.fWriteReservation: bool = False
        self.__f_ext_char: bool = False
        self.__f_load_override: bool = False
        self.__f_far_east: bool = False
        self.fObfuscation: bool = False
        self.nFibBack: int = 0
        self.lKey: int = 0
        self.__envr: int = 0
        self.__f_mac: bool = False
        self.__f_empty_special: bool = False
        self.__f_load_override_page: bool = False
        self.__f_future_saved_undo: bool = False
        self.__f_word_97_saved: bool = False
        self.__chse: int = 0
        self.__chse_tables: int = 0
        self.fcMin: int = 0
        self.fcMac: int = 0
        self.__csw: int = 0
        self.__w_magic_created: int = 0
        self.__w_magic_revised: int = 0
        self.__w_magic_created_private: int = 0
        self.__w_magic_revised_private: int = 0
        self.__lid_fe: int = 0
        self.__cslw: int = 0
        self.cbMac: int = 0
        self.__l_product_created: int = 0
        self.__l_product_revised: int = 0
        self.ccpText: int = 0
        self.ccpFtn: int = 0
        self.ccpHdr: int = 0
        self.__ccp_mcr: int = 0
        self.ccpAtn: int = 0
        self.ccpEdn: int = 0
        self.ccpTxbx: int = 0
        self.ccpHdrTxbx: int = 0
        self.__pn_fbp_chp_first: int = 0
        self.__pn_chp_first: int = 0
        self.__cpn_bte_chp: int = 0
        self.__pn_fbp_pap_first: int = 0
        self.__pn_pap_first: int = 0
        self.__cpn_bte_pap: int = 0
        self.__pn_fbp_lvc_first: int = 0
        self.__pn_lvc_first: int = 0
        self.__cpn_bte_lvc: int = 0
        self.__fc_island_first: int = 0
        self.__fc_island_lim: int = 0
        self.__cb_rg_fc_lcb: int = 0
        self.RgFcLcb: RgFcLcb = RgFcLcb()
        self.RgFcLcb2000: RgFcLcb2000 = RgFcLcb2000()
        self.RgFcLcb2002: RgFcLcb2002 = RgFcLcb2002()
        self.RgFcLcb2003: RgFcLcb2003 = RgFcLcb2003()
        self.RgFcLcb2007: RgFcLcb2007 = RgFcLcb2007()
        self.RgCswNew: FcLcb = FcLcb()
        self.__warning_callback: IWarningCallback = None

        if isinstance(targetNFib, BinaryReader):
            self.__warning_callback = warningCallback
            self.read_part_1(targetNFib, offset)
        else:
            self.__w_ident = 0xA5EC

            if targetNFib == NFibValue.Word2007:
                self.nFib = NFibValue.Word2007
                self.__cb_rg_fc_lcb = Fib.FcLcbCountWord2007
            else:
                self.nFib = NFibValue.Word2003
                self.__cb_rg_fc_lcb = Fib.FcLcbCountWord2003

            self.__n_product = 0x6021
            self.lid = 1033
            self.fComplex = True
            self.__f_ext_char = True
            self.nFibBack = 191
            self.__f_word_97_saved = True
            self.__csw = 14
            self.__w_magic_created = 0x5741
            self.__w_magic_revised = 0x004E
            self.__w_magic_created_private = (
                ord(assemblyconstants.AssemblyConstants.Version[0])
                | (ord(assemblyconstants.AssemblyConstants.Version[1]) << 8)
            ) & 0xFFFF
            self.__w_magic_revised_private = (
                ord(assemblyconstants.AssemblyConstants.Version[2])
                | (ord(assemblyconstants.AssemblyConstants.Version[3]) << 8)
            ) & 0xFFFF
            self.__lid_fe = 1033
            self.__cslw = 22
            self.__pn_fbp_chp_first = 0x000FFFFF
            self.__pn_fbp_pap_first = 0x000FFFFF
            self.__pn_fbp_lvc_first = 0x000FFFFF
            self.__l_product_created = 0xC73E
            self.__l_product_revised = 0xC73E

    @property
    def is_word_60(self) -> bool:
        return Fib.is_word_60_value(self.nFib)

    @staticmethod
    def is_word_60_value(nFib: NFibValue) -> bool:
        return (NFibValue.Word60ForWin <= nFib) and (nFib < NFibValue.Value106)

    def read_part_1(self, reader: BinaryReader, offset: int) -> None:
        reader.base_stream.seek(offset)

        # 2.5.2 FibBase
        self.__w_ident = reader.read_u_int_16()
        self.nFib = NFibValue(reader.read_u_int_16())

        self.__n_product = reader.read_u_int_16()
        self.lid = reader.read_int_16()
        self.pnNext = reader.read_int_16()

        flags = reader.read_byte()
        self.fDot = (flags & 0x01) != 0
        self.fGlsy = (flags & 0x02) != 0

        self.fComplex = (flags & 0x04) != 0
        self.fHasPic = (flags & 0x08) != 0
        self.cQuickSaves = (flags & 0xF0) >> 4

        flags = reader.read_byte()
        self.fEncrypted = (flags & 0x01) != 0
        self.fWhichTblStm = (flags & 0x02) != 0
        self.fReadOnlyRecommended = (flags & 0x04) != 0
        self.fWriteReservation = (flags & 0x08) != 0
        self.__f_ext_char = (flags & 0x10) != 0
        self.__f_load_override = (flags & 0x20) != 0
        self.__f_far_east = (flags & 0x40) != 0
        self.fObfuscation = (flags & 0x80) != 0

        self.nFibBack = reader.read_u_int_16()
        self.lKey = reader.read_int_32()
        self.__envr = reader.read_byte() & 0xFF

        flags = reader.read_byte()
        self.__f_mac = (flags & 0x01) != 0
        self.__f_empty_special = (flags & 0x02) != 0
        self.__f_load_override_page = (flags & 0x04) != 0
        self.__f_future_saved_undo = (flags & 0x08) != 0
        self.__f_word_97_saved = (flags & 0x10) != 0

        self.__chse = reader.read_u_int_16()
        self.__chse_tables = reader.read_u_int_16()
        self.fcMin = reader.read_int_32()
        self.fcMac = reader.read_int_32()

        if self.is_word_60:
            self.cbMac = reader.read_int_32()

            # Ignore spare0.
            reader.read_int_32()
            # Ignore spare1.
            reader.read_int_32()
            # Ignore spare2.
            reader.read_int_32()
            # Ignore spare3.
            reader.read_int_32()

            self.ccpText = reader.read_int_32()
            self.ccpFtn = reader.read_int_32()
            self.ccpHdr = reader.read_int_32()
            self.__ccp_mcr = reader.read_int_32()
            self.ccpAtn = reader.read_int_32()
            self.ccpEdn = reader.read_int_32()
            self.ccpTxbx = reader.read_int_32()
            self.ccpHdrTxbx = reader.read_int_32()

            reader.read_int_32()  # ccpSpare2
        else:
            # 2.5.3 FibRgW97
            self.__csw = reader.read_u_int_16()

            self.__w_magic_created = reader.read_u_int_16()
            self.__w_magic_revised = reader.read_u_int_16()
            self.__w_magic_created_private = reader.read_u_int_16()
            self.__w_magic_revised_private = reader.read_u_int_16()
            # Skip 9 * Int16 not used data.
            reader.base_stream.seek(9 * 2, 1)
            self.__lid_fe = reader.read_int_16()

            # 2.5.4 FibRgLw97
            self.__cslw = reader.read_u_int_16()

            self.cbMac = reader.read_int_32()
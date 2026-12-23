from __future__ import annotations
from aspose.foundation.fonts.truetype.tttable import TTTable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.fonts.truetype.fontcodepageranges import FontCodepageRanges
    from aspose.foundation.fonts.truetype.fontfstype import FontFsType
    from aspose.foundation.fonts.fontpanose import FontPanose
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.foundation.fonts.truetype.fontunicoderanges import FontUnicodeRanges
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FontCodepageRanges = _lazy_import(globals(), 'FontCodepageRanges', 'aspose.foundation.fonts.truetype.fontcodepageranges', 'FontCodepageRanges')
    FontFsType = _lazy_import(globals(), 'FontFsType', 'aspose.foundation.fonts.truetype.fontfstype', 'FontFsType')
    FontPanose = _lazy_import(globals(), 'FontPanose', 'aspose.foundation.fonts.fontpanose', 'FontPanose')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    FontUnicodeRanges = _lazy_import(globals(), 'FontUnicodeRanges', 'aspose.foundation.fonts.truetype.fontunicoderanges', 'FontUnicodeRanges')


class FontMetrics(TTTable):
    __fs_selection_use_typo_metrics_mask: int = 0x0080
    __fs_selection_version_0_mask: int = 0x003F

    SemiBoldWeightValue: int = 600
    BoldWeightValue: int = 700
    RegularWeightValue: int = 400

    def __init__(self, reader: BigEndianBinaryReader) -> None:
        super().__init__()
        # Field initializers and C# defaults, set before the body reads anything.
        self.ulCodePageRanges = FontCodepageRanges.Empty
        self.sxHeight = 0
        self.sCapHeight = 0
        self.usDefaultChar = 0
        self.usBreakChar = 0
        self.usMaxContext = 0

        self.version = reader.read_u_int_16()
        self.xAvgCharWidth = reader.read_int_16()
        self.usWeightClass = reader.read_u_int_16()
        self.usWidthClass = reader.read_u_int_16()
        self.fsType = FontFsType(reader.read_u_int_16())

        self.ySubscriptXSize = reader.read_int_16()
        self.ySubscriptYSize = reader.read_int_16()
        self.ySubscriptXOffset = reader.read_int_16()
        self.ySubscriptYOffset = reader.read_int_16()

        self.ySuperscriptXSize = reader.read_int_16()
        self.ySuperscriptYSize = reader.read_int_16()
        self.ySuperscriptXOffset = reader.read_int_16()
        self.ySuperscriptYOffset = reader.read_int_16()

        self.yStrikeoutSize = reader.read_int_16()
        self.yStrikeoutPosition = reader.read_int_16()
        self.sFamilyClass = reader.read_int_16()

        self.panose = FontPanose(reader.read_bytes(10))

        ulUnicodeRange1 = reader.read_u_int_32()
        ulUnicodeRange2 = reader.read_u_int_32()
        ulUnicodeRange3 = reader.read_u_int_32()
        ulUnicodeRange4 = reader.read_u_int_32()
        self.ulUnicodeRanges = FontUnicodeRanges(
            ulUnicodeRange1, ulUnicodeRange2, ulUnicodeRange3, ulUnicodeRange4)

        self.achVendID = reader.read_bytes(4)

        self.fsSelection = reader.read_u_int_16()
        self.usFirstCharIndex = reader.read_u_int_16()
        self.usLastCharIndex = reader.read_u_int_16()

        self.sTypoAscender = reader.read_int_16()
        self.sTypoDescender = reader.read_int_16()
        self.sTypoLineGap = reader.read_int_16()

        # WORDSNET-9896 Spec says that these values are unsigned and GDI+ returns them as unsigned too.
        # Despite that MW seems to read them as signed. Do the same for now.
        self.usWinAscent = reader.read_int_16()
        self.usWinDescent = reader.read_int_16()

        # WORDSNET-15710 Seems that MW and Windows consider the font invalid when usWinAscent + usWinDescent = 0.
        if self.usWinAscent + self.usWinDescent == 0:
            raise InvalidOperationException("Invalid font metrics.")

        # The following attributes are available only in True Type Font Version greater than 0.
        if self.version <= 0:
            return

        ulCodePageRange1 = reader.read_u_int_32()
        ulCodePageRange2 = reader.read_u_int_32()
        self.ulCodePageRanges = FontCodepageRanges(ulCodePageRange1, ulCodePageRange2)

        # The following attributes are available only in True Type Font Version greater than 1.
        if self.version <= 1:
            return

        self.sxHeight = reader.read_int_16()
        self.sCapHeight = reader.read_int_16()

        self.usDefaultChar = reader.read_u_int_16()
        self.usBreakChar = reader.read_u_int_16()
        self.usMaxContext = reader.read_u_int_16()

    def fix_version_compatibility(self) -> None:
        # WORDSNET-10817 fsSelection bits 7-9 are allowed only in version 4.
        if (self.fsSelection & ~self.__fs_selection_version_0_mask) != 0:
            if self.version <= 1:
                # Version 0 and 1 has different layout than version 4. So remove prohibited bits to fix the problem.
                self.fsSelection = (self.fsSelection & self.__fs_selection_version_0_mask) & 0xFFFF
            else:
                # Version 2, 3 and 4 have the same layout. So we could simply update the version to 4 in this case.
                # Moreover experiments shows that MW considers bit 7 (USE_TYPO_METRICS) in version 3.
                self.version = 4

    @property
    def style(self) -> FontStyle:
        style = FontStyle(0)
        if (self.fsSelection & 0x01) != 0:
            style |= FontStyle.Italic
        if (self.fsSelection & 0x02) != 0:
            style |= FontStyle.Underline
        # 0x04 - Negative
        # 0x08 - Outlined
        if (self.fsSelection & 0x10) != 0:
            style |= FontStyle.Strikeout
        if (self.fsSelection & 0x20) != 0:
            style |= FontStyle.Bold
        # 0x40 - Regular
        return style

    @property
    def use_typo_metrics(self) -> bool:
        return bitutil.is_set_u_int_16(
            self.fsSelection, self.__fs_selection_use_typo_metrics_mask)

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_u_int_16(self.version)
        writer.write_int_16(self.xAvgCharWidth)
        writer.write_u_int_16(self.usWeightClass)
        writer.write_u_int_16(self.usWidthClass)
        writer.write_u_int_16(self.fsType.value)

        writer.write_int_16(self.ySubscriptXSize)
        writer.write_int_16(self.ySubscriptYSize)
        writer.write_int_16(self.ySubscriptXOffset)
        writer.write_int_16(self.ySubscriptYOffset)

        writer.write_int_16(self.ySuperscriptXSize)
        writer.write_int_16(self.ySuperscriptYSize)
        writer.write_int_16(self.ySuperscriptXOffset)
        writer.write_int_16(self.ySuperscriptYOffset)

        writer.write_int_16(self.yStrikeoutSize)
        writer.write_int_16(self.yStrikeoutPosition)
        writer.write_int_16(self.sFamilyClass)

        writer.write_bytes(self.panose.values)

        writer.write_u_int_32(self.ulUnicodeRanges.range_1)
        writer.write_u_int_32(self.ulUnicodeRanges.range_2)
        writer.write_u_int_32(self.ulUnicodeRanges.range_3)
        writer.write_u_int_32(self.ulUnicodeRanges.range_4)

        writer.write_bytes(self.achVendID)

        writer.write_u_int_16(self.fsSelection)
        writer.write_u_int_16(self.usFirstCharIndex)
        writer.write_u_int_16(self.usLastCharIndex)

        writer.write_int_16(self.sTypoAscender)
        writer.write_int_16(self.sTypoDescender)
        writer.write_int_16(self.sTypoLineGap)

        writer.write_int_16(self.usWinAscent)
        writer.write_int_16(self.usWinDescent)

        # The following attributes are available only in True Type Font Version greater than 0.
        if self.version <= 0:
            return

        writer.write_u_int_32(self.ulCodePageRanges.range_1)
        writer.write_u_int_32(self.ulCodePageRanges.range_2)

        # The following attributes are available only in True Type Font Version greater than 1.
        if self.version <= 1:
            return

        writer.write_int_16(self.sxHeight)
        writer.write_int_16(self.sCapHeight)

        writer.write_u_int_16(self.usDefaultChar)
        writer.write_u_int_16(self.usBreakChar)
        writer.write_u_int_16(self.usMaxContext)
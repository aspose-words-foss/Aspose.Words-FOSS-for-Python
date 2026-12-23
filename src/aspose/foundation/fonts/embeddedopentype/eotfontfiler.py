from aspose.foundation.base import bitutil
from aspose.foundation.charset import codepage
from aspose.foundation.fonts import fontutil
from aspose.foundation.fonts.embeddedopentype import mtxcoder
from dotnet.encoding import BinaryReader, BinaryWriter, Encoding, MemoryStream, streams
from dotnet.exceptions import InvalidOperationException
from aspose.foundation.fonts.embeddedopentype.eotversion import EotVersion
from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
from aspose.foundation.fonts.memoryfontdata import MemoryFontData
from aspose.foundation.fonts.truetype.opentypereader import OpenTypeReader

SubsetFlag = 0x00000001
CompressedFlag = 0x00000004
XorEncryptedFlag = 0x10000000
MagicNumber = 0x504C
__xor_key = 0x50
__offset_family_name_size = 82
__padding = 0x0000


def compress_open_type_to_eot(openTypeFile: list[int], fontName: str, isSubsetted: bool) -> list[int]:
    with MemoryStream() as out_stream:
        # MS Word uses MTX encoding for EOT files when font size is not greater than 4 Mb.
        # Otherwise it performs XOR encoding only.
        font_data_length = len(openTypeFile)
        if font_data_length < fontutil.MtxEncodeSizeLimit:
            font_data = mtxcoder.encode(openTypeFile)
            processing_flags = CompressedFlag
        else:
            font_data = list(openTypeFile)
            xor_font_data(font_data)
            processing_flags = XorEncryptedFlag

        if font_data is None:
            return None

        if isSubsetted:
            processing_flags |= SubsetFlag

        writer = BinaryWriter(out_stream)

        # MS Word seem uses EOT format version 2.2 for a moment.
        with MemoryStream(openTypeFile) as font_stream:
            open_type_reader = OpenTypeReader.create(font_stream, MemoryFontData(openTypeFile), fontName)
            open_type_reader.read_header()
            header_size = write_eot_header_v_22(writer, open_type_reader, [])

        # Write version specific values to a header.
        saved_position = writer.base_stream.tell()
        writer.base_stream.seek(0)

        # EOT Size
        eot_size = (header_size + len(font_data)) & 0xFFFFFFFF
        writer.write_u_int_32(eot_size)

        # Font data Size.
        writer.write_u_int_32(len(font_data) & 0xFFFFFFFF)

        # EOT format version.
        writer.write_u_int_32(int(EotVersion.Version22))

        # Processing flags.
        writer.write_u_int_32(processing_flags)
        writer.base_stream.seek(saved_position)

        # Write font data.
        writer.write_bytes(font_data)

        return out_stream.to_array()


def extract_open_type_from_eot(eotFile: list[int]) -> list[int]:
    if eotFile is None or len(eotFile) == 0:
        return None

    with BinaryReader(MemoryStream(eotFile)) as reader:
        stream = reader.base_stream

        # Verify EOTSize field.
        eot_size = reader.read_u_int_32()
        if eot_size != streams.length(stream):
            raise InvalidOperationException("The EOT file is not valid.")

        font_data_size = reader.read_u_int_32()

        # Verify Version field.
        version = parse_version(reader.read_int_32())
        if version == EotVersion.Unknown:
            raise InvalidOperationException("Unsupported EOT version.")

        flags = reader.read_int_32()

        stream.seek(stream.tell() + 18)

        # Verify MagicNumber field.
        magic_number = reader.read_int_16()
        if magic_number != MagicNumber:
            raise InvalidOperationException("The EOT file is not valid.")

        stream.seek(stream.tell() + 46)

        family_name_size = reader.read_u_int_16()
        stream.seek(stream.tell() + family_name_size + 2)

        style_name_size = reader.read_u_int_16()
        stream.seek(stream.tell() + style_name_size + 2)

        version_name_size = reader.read_u_int_16()
        stream.seek(stream.tell() + version_name_size + 2)

        full_name_size = reader.read_u_int_16()
        stream.seek(stream.tell() + full_name_size)

        if version == EotVersion.Version21 or version == EotVersion.Version22:
            stream.seek(stream.tell() + 2)

            root_string_size = reader.read_u_int_16()
            stream.seek(stream.tell() + root_string_size)

            if version == EotVersion.Version22:
                stream.seek(stream.tell() + 10)

                signature_size = reader.read_u_int_16()
                stream.seek(stream.tell() + signature_size)

                stream.seek(stream.tell() + 4)

                eudc_font_size = reader.read_u_int_32()
                stream.seek(stream.tell() + eudc_font_size)

        # Verify FontDataSize filed.
        if stream.tell() + font_data_size != streams.length(stream):
            raise InvalidOperationException("The EOT file is not valid.")

        font_data = reader.read_bytes(font_data_size)

        if bitutil.is_set_int_32(flags, XorEncryptedFlag):
            xor_font_data(font_data)

        if bitutil.is_set_int_32(flags, CompressedFlag):
            font_data = mtxcoder.decode(font_data)

        return font_data


def get_eot_size(eotFile: list[int]) -> int:
    return int.from_bytes(bytes(eotFile[0:4]), "little", signed=True)


def get_family_name_size(eotFile: list[int]) -> int:
    offset = __offset_family_name_size
    return int.from_bytes(bytes(eotFile[offset:offset + 2]), "little", signed=False)


def get_flags(eotFile: list[int]) -> int:
    offset_flags = 12
    return int.from_bytes(bytes(eotFile[offset_flags:offset_flags + 4]), "little", signed=False)


def get_font_data_size(eotFile: list[int]) -> int:
    return int.from_bytes(bytes(eotFile[4:8]), "little", signed=True)


def get_header_size(eotFile: list[int]) -> int:
    return get_eot_size(eotFile) - get_font_data_size(eotFile)


def get_root_string_checksum(rootString: list[int]) -> int:
    checksum = 0
    for t in rootString:
        checksum = (checksum + t) & 0xFFFFFFFF

    # Value taken from the EOT spec - 4.3.2 RootString Checksum Calculation.
    root_string_xor_key = 0x50475342
    return checksum ^ root_string_xor_key


def get_style_name(eotFile: list[int]) -> str:
    # Font family name goes before font style name and has variable length,
    # so we need to determine it to skip a number of it's bytes.
    family_name_size = get_family_name_size(eotFile)
    # Offset of the style name size is equal to offset of font family size
    # plus 2 bytes of it's value plus font family name size plus 2 bytes of font style name size.
    offset_style_name_size = __offset_family_name_size + 2 + family_name_size + 2

    style_name_size = int.from_bytes(
        bytes(eotFile[offset_style_name_size:offset_style_name_size + 2]), "little", signed=False)

    # The string with style name starts from the offset of style name size plus 2 bytes of it's value.
    # This string is always stored in UTF16 encoding.
    return Encoding.unicode.get_string(eotFile, offset_style_name_size + 2, style_name_size)


def get_style_unicode_name(style: FontStyle) -> list[int]:
    if bool(style & FontStyle.Italic) and bool(style & FontStyle.Bold):
        return Encoding.unicode.get_bytes("BoldItalic\0")
    if bool(style & FontStyle.Italic):
        return Encoding.unicode.get_bytes("Italic\0")
    if bool(style & FontStyle.Bold):
        return Encoding.unicode.get_bytes("Bold\0")

    return Encoding.unicode.get_bytes("Regular\0")


def is_subset(eotFile: list[int]) -> bool:
    flags = get_flags(eotFile)
    return (flags & SubsetFlag) != 0


def parse_version(version: int) -> EotVersion:
    if version == int(EotVersion.Version10):
        return EotVersion.Version10
    if version == int(EotVersion.Version21):
        return EotVersion.Version21
    if version == int(EotVersion.Version22):
        return EotVersion.Version22
    return EotVersion.Unknown


def try_extract_open_type_from_eot(eotFile: list[int]) -> list[int]:
    try:
        return extract_open_type_from_eot(eotFile)
    except Exception:
        return None


def write_eot_header_v_10(writer: BinaryWriter, reader: OpenTypeReader) -> None:
    # Family name should be ended with '\0' character.
    family_name_value = reader.name.family_name
    family_name_str = ("" if family_name_value is None else str(family_name_value)) + "\0"
    family_name = Encoding.unicode.get_bytes(family_name_str)
    style_name = get_style_unicode_name(reader.os_2.style)
    version_name = Encoding.unicode.get_bytes(reader.name.version_string)
    full_name = Encoding.unicode.get_bytes(reader.name.full_font_name)

    # We are not writing EOT size, font data size and processing flags upon writing of a header.
    # EOT size.
    writer.write_u_int_32(0x0)

    # Font data size.
    writer.write_u_int_32(0x0)

    # EOT format version.
    writer.write_u_int_32(int(EotVersion.Version10))

    # Processing flags.
    writer.write_u_int_32(0x0)
    writer.write_bytes(reader.os_2.panose.values)
    writer.write_byte(reader.os_2.ulCodePageRanges.get_charset())

    # Italic.
    writer.write_byte(1 if (reader.os_2.fsSelection & 0x01) != 0 else 0)
    writer.write_u_int_32(reader.os_2.usWeightClass)

    # Type flags that provide information about embedding permissions.
    writer.write_u_int_16(reader.os_2.fsType.value)

    # Magic number for EOT file - 0x504C. Used to check for data corruption.
    writer.write_int_16(MagicNumber)

    # os/2.UnicodeRange1 (bits 0-31)
    writer.write_u_int_32(reader.os_2.ulUnicodeRanges.range_1)
    # os/2.UnicodeRange2 (bits 32-63)
    writer.write_u_int_32(reader.os_2.ulUnicodeRanges.range_2)
    # os/2.UnicodeRange3 (bits 64-95)
    writer.write_u_int_32(reader.os_2.ulUnicodeRanges.range_3)
    # os/2.UnicodeRange4 (bits 96-127)
    writer.write_u_int_32(reader.os_2.ulUnicodeRanges.range_4)

    # CodePageRange1 (bits 0-31)
    writer.write_u_int_32(reader.os_2.ulCodePageRanges.range_1)
    # CodePageRange2 (bits 32-63)
    writer.write_u_int_32(reader.os_2.ulCodePageRanges.range_2)

    # head.CheckSumAdjustment - See http://www.microsoft.com/typography/otspec/head.htm
    writer.write_u_int_32(reader.head.CheckSumAdjustment)

    # Reserved1
    writer.write_u_int_32(0x0)

    # Reserved2
    writer.write_u_int_32(0x0)

    # Reserved3
    writer.write_u_int_32(0x0)

    # Reserved4
    writer.write_u_int_32(0x0)

    writer.write_u_int_16(__padding)
    writer.write_u_int_16(len(family_name) & 0xFFFF)
    writer.write_bytes(family_name)

    writer.write_u_int_16(__padding)
    writer.write_u_int_16(len(style_name) & 0xFFFF)
    writer.write_bytes(style_name)

    writer.write_u_int_16(__padding)
    writer.write_u_int_16(len(version_name) & 0xFFFF)
    writer.write_bytes(version_name)

    writer.write_u_int_16(__padding)
    writer.write_u_int_16(len(full_name) & 0xFFFF)
    writer.write_bytes(full_name)


def write_eot_header_v_21(writer: BinaryWriter, reader: OpenTypeReader, rootString: list[int]) -> None:
    write_eot_header_v_10(writer, reader)

    writer.write_u_int_16(__padding)
    writer.write_u_int_16(len(rootString) & 0xFFFF)
    writer.write_bytes(rootString)


def write_eot_header_v_22(writer: BinaryWriter, reader: OpenTypeReader, rootString: list[int]) -> int:
    write_eot_header_v_21(writer, reader, rootString)

    writer.write_u_int_32(get_root_string_checksum(rootString))

    # Codepage value needed for EUDC font support. Default Windows ANSI for a moment.
    writer.write_u_int_32(int(codepage.WindowsLatin1CodePage) & 0xFFFFFFFF)
    writer.write_u_int_16(__padding)

    # Number of bytes used by the Signature array. Currently reserved and should be set to 0x0000.
    writer.write_u_int_16(0x0000)

    # Processing flags for the EUDC font. Zero for a moment.
    writer.write_u_int_32(0x0)

    # Number of bytes used for the EUDC font data. Zero for a moment.
    writer.write_u_int_32(0x0)

    return writer.base_stream.tell() & 0xFFFFFFFF


def xor_font_data(fontData: list[int]) -> None:
    # See http://www.w3.org/Submission/EOT/#Processing.
    for i in range(len(fontData)):
        fontData[i] = fontData[i] ^ __xor_key
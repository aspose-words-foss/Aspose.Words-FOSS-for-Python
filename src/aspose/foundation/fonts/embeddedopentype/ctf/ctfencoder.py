from aspose.foundation.fonts.embeddedopentype.ctf import ctfcoderutil
from aspose.foundation.fonts.embeddedopentype.ctf import ctfglyphencoder
from aspose.foundation.fonts.truetype import opentypetabletag
from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
from aspose.foundation.fonts.embeddedopentype.ctf.ctfencodeddata import CtfEncodedData
from dotnet.encoding import MemoryStream
from aspose.foundation.fonts.truetype.fontheader import FontHeader
from aspose.foundation.fonts.truetype.hdmxtable import HdmxTable
from aspose.foundation.fonts.truetype.horizontalheader import HorizontalHeader
from aspose.foundation.fonts.truetype.horizontalmetrics import HorizontalMetrics
from aspose.foundation.fonts.embeddedopentype.ctf.magnitudewriter import MagnitudeWriter
from aspose.foundation.fonts.truetype.maximumprofile import MaximumProfile
from aspose.foundation.fonts.sfnt.sfntbuilder import SfntBuilder
from aspose.foundation.fonts.sfnt.sfntreader import SfntReader
from aspose.foundation.fonts.truetype.vdmxgroup import VdmxGroup
from aspose.foundation.fonts.truetype.vdmxvtable import VdmxVTable


def encode(fontTables: list[int]) -> CtfEncodedData:
    with MemoryStream(fontTables) as fontTablesStream:
        fontTablesReader = SfntReader(fontTablesStream)
        if not fontTablesReader.try_read_header():
            return None

        # These tables are required to encode data.
        fontTablesReader.seek_to_table(opentypetabletag.Head)
        head = FontHeader.read(fontTablesReader.binary_reader)

        fontTablesReader.seek_to_table(opentypetabletag.Maxp)
        maxp = MaximumProfile(fontTablesReader.binary_reader)

        fontTablesReader.seek_to_table(opentypetabletag.Hhea)
        hhea = HorizontalHeader(fontTablesReader.binary_reader)

        fontTablesReader.seek_to_table(opentypetabletag.Hmtx)
        hmtx = HorizontalMetrics.read(fontTablesReader.binary_reader, hhea.NumberOfHMetrics, maxp.NumGlyphs)

        builder = SfntBuilder(fontTablesReader.offset_table.version)

        ctfEncodedData = CtfEncodedData()
        for tableRecord in fontTablesReader.table_record_entries.values:
            tag = tableRecord.Tag
            if tag == opentypetabletag.Hdmx:
                hdmx = fontTablesReader.read_table(tag)
                hdmxEncoded = encode_hdmx_table(hdmx, maxp.NumGlyphs, head.UnitsPerEm, hmtx)
                builder.add_table(tag, hdmxEncoded)
            elif tag == opentypetabletag.Vdmx:
                builder.add_table(tag, encode_vdmx_table(fontTablesReader.read_table(tag)))
            elif tag == opentypetabletag.Cvt:
                builder.add_table(tag, encode_cvt_table(fontTablesReader.read_table(tag)))
            elif tag == opentypetabletag.Loca:
                # 'loca' table will be constructed from the 'glyf' table in decoder,
                # but it must be written with zero length.
                builder.add_table(tag, [])
            elif tag == opentypetabletag.Glyf:
                ctfEncodedData = ctfglyphencoder.encode_glyph_data(fontTablesReader, head.is_loca_short)
                builder.add_table(tag, ctfEncodedData.font_table)
            else:
                # All other tables should be added not encoded.
                builder.add_table(tag, fontTablesReader.read_table(tag))

        ctfEncodedData.font_table = builder.write_file_to_byte_array()
        return ctfEncodedData


def encode_cvt_table(tableData: list[int]) -> list[int]:
    with MemoryStream(tableData) as inStream:
        reader = BigEndianBinaryReader(inStream)

        with MemoryStream() as outStream:
            writer = BigEndianBinaryWriter(outStream)

            cvtLength = len(tableData) // 2
            writer.write_int_16(cvtLength)

            previousValue = 0
            for i in range(cvtLength):
                value = reader.read_int_16()
                difference = value - previousValue
                previousValue = value

                isNegative = difference < 0
                positiveDifference = (0x00 - difference) if isNegative else difference

                index = positiveDifference // ctfcoderutil.CvtLowestCode

                if index <= 8 and difference != -32768:
                    if isNegative:
                        code = ctfcoderutil.CvtNegative0 + index
                        writer.write_byte(code & 0xFF)
                        positiveDifference = positiveDifference - index * ctfcoderutil.CvtLowestCode
                        writer.write_byte(positiveDifference & 0xFF)
                    else:
                        if index > 0:
                            code = ctfcoderutil.CvtPositive1 + index - 1
                            writer.write_byte(code & 0xFF)
                            positiveDifference = positiveDifference - index * ctfcoderutil.CvtLowestCode
                        writer.write_byte(positiveDifference & 0xFF)
                else:
                    writer.write_byte(ctfcoderutil.CvtLowestCode & 0xFF)
                    writer.write_int_16(difference)

            return outStream.to_array()


def encode_hdmx_table(tableData: list[int], numGlyphs: int, unitsPerEm: int, hmtx: HorizontalMetrics) -> list[int]:
    with MemoryStream(tableData) as inStream:
        reader = BigEndianBinaryReader(inStream)

        hdmx = HdmxTable.read(reader, numGlyphs)

        with MemoryStream() as outStream:
            writer = BigEndianBinaryWriter(outStream)

            hdmx.write_header(writer)

            for i in range(len(hdmx.DeviceRecords)):
                hdmx.DeviceRecords[i].write(writer)

            magnitudeWriter = MagnitudeWriter(outStream)
            bitsOffset = 0
            for i in range(len(hdmx.DeviceRecords)):
                record = hdmx.DeviceRecords[i]
                for glyphId in range(len(record.Widths)):
                    width = record.Widths[glyphId]

                    prediction = ctfcoderutil.calculate_prediction(hdmx.DeviceRecords[i], hmtx.get_h_metric(glyphId), unitsPerEm)
                    predictionError = width - prediction

                    # CtfHeader size = 8 and each width is byte size.
                    newLength = 8 + (bitsOffset + abs(predictionError) + 2 + 7) // 8

                    if newLength > len(tableData):
                        # Encoded table size is greater than original table size.
                        # Set version to 0xFFFF-real version and just copy data.
                        return ctfcoderutil.clone_with_version(tableData, (0xFFFF - hdmx.Version) & 0xFFFF)

                    bitsOffset += magnitudeWriter.write_value(((predictionError + 0x8000) & 0xFFFF) - 0x8000)

            magnitudeWriter.flush()
            return outStream.to_array()


def encode_vdmx_table(tableData: list[int]) -> list[int]:
    with MemoryStream(tableData) as inStream:
        reader = BigEndianBinaryReader(inStream)

        with MemoryStream() as outStream:
            writer = BigEndianBinaryWriter(outStream)

            version = reader.read_u_int_16()
            numRecs = reader.read_u_int_16()
            numRatios = reader.read_u_int_16()

            writer.write_u_int_16(version)
            writer.write_u_int_16(numRecs)
            writer.write_u_int_16(numRatios)

            # Ratios (4 bytes) and offsets (2 bytes) are not encoded.
            writer.write_bytes(reader.read_bytes(4 * numRatios))
            offsets = [0] * numRatios
            for i in range(numRatios):
                offsets[i] = reader.read_u_int_16()
                writer.write_u_int_16(offsets[i])

            vdmxGroups = [None] * numRatios
            for i in range(numRatios):
                reader.base_stream.seek(offsets[i])
                vdmxGroups[i] = VdmxGroup.read(reader)

            for i in range(numRatios):
                write_vdmx_group(writer, vdmxGroups[i])

                if outStream.position > len(tableData):
                    # Encoded table size is greater than original table size.
                    # Set version to 0xFFFF-real version and just copy data.
                    return ctfcoderutil.clone_with_version(tableData, (0xFFFF - version) & 0xFFFF)

            return outStream.to_array()


def write_vdmx_group(writer: BigEndianBinaryWriter, vdmxGroup: VdmxGroup) -> None:
    writer.write_u_int_16(len(vdmxGroup.VTables))
    writer.write_int_16(vdmxGroup.y_max_multiplier)
    writer.write_int_16(vdmxGroup.y_min_multiplier)

    predictedYPelHeight = 8
    outStream = writer.base_stream
    magnitudeWriter = MagnitudeWriter(outStream)
    for vTable in vdmxGroup.VTables:
        write_vdmx_v_table(magnitudeWriter, vTable, vdmxGroup, predictedYPelHeight)
        predictedYPelHeight = (predictedYPelHeight + 1) & 0xFFFF
    magnitudeWriter.flush()


def write_vdmx_v_table(magnitudeWriter: MagnitudeWriter, vTable: VdmxVTable, vdmxGroup: VdmxGroup, predictedYPelHeight: int) -> None:
    numerator = vTable.YPelHeight * vdmxGroup.y_max_multiplier + 1024
    predictedYMax = abs(numerator) // 2048 if numerator >= 0 else -(abs(numerator) // 2048)
    numerator = -(vTable.YPelHeight * vdmxGroup.y_min_multiplier + 1024)
    predictedYMin = abs(numerator) // 2048 if numerator >= 0 else -(abs(numerator) // 2048)

    yPelHeightError = vTable.YPelHeight - predictedYPelHeight
    yMaxError = vTable.YMax - predictedYMax
    yMinError = vTable.YMin - predictedYMin

    magnitudeWriter.write_value(((yPelHeightError + 0x8000) & 0xFFFF) - 0x8000)
    magnitudeWriter.write_value(((yMaxError + 0x8000) & 0xFFFF) - 0x8000)
    magnitudeWriter.write_value(((yMinError + 0x8000) & 0xFFFF) - 0x8000)
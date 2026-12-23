from dotnet.encoding import MemoryStream
from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
from aspose.foundation.fonts.embeddedopentype.ctf.ctfcoderutil import CvtLowestCode, CvtNegative0, CvtNegative8, CvtPositive1, CvtPositive8, calculate_prediction, clone_with_version
from aspose.foundation.fonts.embeddedopentype.ctf.ctfglyphdecoder import decode_glyph_data
from aspose.foundation.fonts.embeddedopentype.ctf.ctfhdmxdevicerecord import CtfHdmxDeviceRecord
from aspose.foundation.fonts.truetype.fontheader import FontHeader
from aspose.foundation.fonts.truetype.hdmxdevicerecord import HdmxDeviceRecord
from aspose.foundation.fonts.truetype.hdmxtable import HdmxTable
from aspose.foundation.fonts.truetype.horizontalheader import HorizontalHeader
from aspose.foundation.fonts.truetype.horizontalmetrics import HorizontalMetrics
from aspose.foundation.fonts.embeddedopentype.ctf.magnitudereader import MagnitudeReader
from aspose.foundation.fonts.truetype.maximumprofile import MaximumProfile
from aspose.foundation.fonts.truetype.opentypetabletag import Cvt, Glyf, Hdmx, Head, Hhea, Hmtx, Loca, Maxp, Vdmx
from aspose.foundation.fonts.sfnt.sfntbuilder import SfntBuilder
from aspose.foundation.fonts.sfnt.sfntreader import SfntReader
from aspose.foundation.fonts.truetype.vdmxgroup import VdmxGroup
from aspose.foundation.fonts.truetype.vdmxvtable import VdmxVTable


def decode(fontTables: list[int], glyphPushData: list[int], glyphInstructions: list[int]) -> list[int]:
    with MemoryStream(fontTables) as font_tables_stream:
        font_tables_reader = SfntReader(font_tables_stream)
        font_tables_reader.read_header()

        # These tables required to decode data.
        font_tables_reader.seek_to_table(Head)
        head = FontHeader.read(font_tables_reader.binary_reader)

        font_tables_reader.seek_to_table(Maxp)
        maxp = MaximumProfile(font_tables_reader.binary_reader)

        font_tables_reader.seek_to_table(Hhea)
        hhea = HorizontalHeader(font_tables_reader.binary_reader)

        font_tables_reader.seek_to_table(Hmtx)
        hmtx = HorizontalMetrics.read(font_tables_reader.binary_reader, hhea.NumberOfHMetrics, maxp.NumGlyphs)

        builder = SfntBuilder(font_tables_reader.offset_table.version)

        for table_record in font_tables_reader.table_record_entries.values:
            tag = table_record.Tag
            if tag == Hdmx:
                builder.add_table(
                    tag,
                    decode_hdmx_table(
                        font_tables_reader.read_table(tag),
                        maxp.NumGlyphs,
                        head.UnitsPerEm,
                        hmtx,
                    ),
                )
            elif tag == Vdmx:
                builder.add_table(tag, decode_vdmx_table(font_tables_reader.read_table(tag)))
            elif tag == Cvt:
                builder.add_table(tag, decode_cvt_table(font_tables_reader.read_table(tag)))
            elif tag == Loca:
                # loca table will be created during glyf table processing.
                pass
            elif tag == Glyf:
                decode_glyph_data(
                    builder,
                    font_tables_reader.read_table(tag),
                    glyphPushData,
                    glyphInstructions,
                    head,
                )
            elif tag == Head:
                # head table could be updated and will be added to builder after decoding.
                pass
            else:
                # All other table are not encoded.
                builder.add_table(tag, font_tables_reader.read_table(tag))

        builder.add_table(Head, head.to_byte_array())

        return builder.write_file_to_byte_array()


def decode_cvt_table(tableData: list[int]) -> list[int]:
    with MemoryStream(tableData) as in_stream:
        reader = BigEndianBinaryReader(in_stream)
        num_entries = reader.read_u_int_16()

        with MemoryStream(num_entries * 2) as out_stream:
            writer = BigEndianBinaryWriter(out_stream)

            previous_value = 0
            for i in range(num_entries):
                byte1 = reader.read_byte()
                if byte1 < CvtLowestCode:
                    new_value = previous_value + byte1
                elif CvtPositive1 <= byte1 <= CvtPositive8:
                    byte2 = reader.read_byte()
                    difference = CvtLowestCode * (byte1 - CvtPositive1 + 1) + byte2
                    new_value = previous_value + difference
                elif CvtNegative0 <= byte1 <= CvtNegative8:
                    byte2 = reader.read_byte()
                    difference = -(CvtLowestCode * (byte1 - CvtNegative0) + byte2)
                    new_value = previous_value + difference
                else:
                    new_value = previous_value + reader.read_int_16()

                if new_value < -32768:
                    new_value += 1 << 16
                elif new_value > 32767:
                    new_value -= 1 << 16

                writer.write_int_16(new_value)
                previous_value = ((new_value + 32768) & 0xFFFF) - 32768

            return out_stream.to_array()


def decode_hdmx_table(
    tableData: list[int],
    numGlyphs: int,
    unitsPerEm: int,
    hmtx: HorizontalMetrics,
) -> list[int]:
    with MemoryStream(tableData) as in_stream:
        reader = BigEndianBinaryReader(in_stream)

        version = reader.read_u_int_16()
        if version == 0xFFFF:
            # Table is not encoded.
            return clone_with_version(tableData, (0xFFFF - version) & 0xFFFF)

        hdmx = HdmxTable()
        hdmx.Version = version
        hdmx.NumGlyphs = numGlyphs
        num_records = reader.read_u_int_16()
        hdmx.DeviceRecordSize = reader.read_int_32()

        hdmx.DeviceRecords = [None] * num_records
        for i in range(num_records):
            ctf_record = CtfHdmxDeviceRecord.read(reader)
            record = HdmxDeviceRecord()
            record.MaxWidth = ctf_record.MaxWidth
            record.PixelSize = ctf_record.PixelSize
            record.Widths = [0] * numGlyphs
            hdmx.DeviceRecords[i] = record

        magnitude_reader = MagnitudeReader(in_stream)
        for i in range(num_records):
            for glyph_id in range(numGlyphs):
                # Each width is encoded by its prediction error.
                # Prediction is calculated by following formula for correct rounding.
                prediction = calculate_prediction(
                    hdmx.DeviceRecords[i],
                    hmtx.get_h_metric(glyph_id),
                    unitsPerEm,
                )
                prediction_error = magnitude_reader.read_value()
                hdmx.DeviceRecords[i].Widths[glyph_id] = (prediction + prediction_error) & 0xFF

        # Ignore original record size and use optimal value.
        hdmx.set_optimal_record_size()

        return hdmx.to_byte_array()


def decode_vdmx_table(tableData: list[int]) -> list[int]:
    with MemoryStream(tableData) as in_stream:
        reader = BigEndianBinaryReader(in_stream)

        with MemoryStream() as out_stream:
            version = reader.read_u_int_16()
            if version == 0xFFFF or version == (0xFFFF - 0x0001):
                # Table is not encoded.
                return clone_with_version(tableData, (0xFFFF - version) & 0xFFFF)

            writer = BigEndianBinaryWriter(out_stream)

            num_recs = reader.read_u_int_16()
            num_ratios = reader.read_u_int_16()

            writer.write_u_int_16(version)
            writer.write_u_int_16(num_recs)
            writer.write_u_int_16(num_ratios)

            # Ratios and offsets are not encoded.
            writer.write_bytes(reader.read_bytes(num_ratios * 6))

            for i in range(num_recs):
                predicted_ppem = 8
                group_num_recs = reader.read_u_int_16()
                y_max_mult = reader.read_int_16()
                y_min_mult = reader.read_int_16()

                group = VdmxGroup()
                group.VTables = [None] * group_num_recs

                magnitude_reader = MagnitudeReader(in_stream)
                for j in range(group_num_recs):
                    group.VTables[j] = VdmxVTable()

                    ppem_error = magnitude_reader.read_value()
                    y_max_error = magnitude_reader.read_value()
                    y_min_error = magnitude_reader.read_value()

                    vtable = group.VTables[j]
                    vtable.YPelHeight = (predicted_ppem + ppem_error) & 0xFFFF

                    # C# integer division truncates toward zero.
                    numerator_max = vtable.YPelHeight * y_max_mult + 1024
                    q_max = abs(numerator_max) // 2048
                    predicted_y_max = q_max if numerator_max >= 0 else -q_max

                    numerator_min = -(vtable.YPelHeight * y_min_mult + 1024)
                    q_min = abs(numerator_min) // 2048
                    predicted_y_min = q_min if numerator_min >= 0 else -q_min

                    vtable.YMax = ((predicted_y_max + y_max_error + 32768) & 0xFFFF) - 32768
                    vtable.YMin = ((predicted_y_min + y_min_error + 32768) & 0xFFFF) - 32768

                    predicted_ppem = (predicted_ppem + 1) & 0xFFFF

                group.write(writer)

            return out_stream.to_array()
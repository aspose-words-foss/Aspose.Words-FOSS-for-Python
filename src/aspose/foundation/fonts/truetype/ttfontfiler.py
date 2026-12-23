import typing

from aspose.foundation.fonts.truetype import opentypetabletag
from aspose.foundation.fonts.truetype.cmap import Cmap
from aspose.foundation.fonts.truetype.fontheader import FontHeader
from aspose.foundation.fonts.truetype.fontmetrics import FontMetrics
from aspose.foundation.fonts.truetype.glyftablebuilder import GlyfTableBuilder
from aspose.foundation.fonts.truetype.glyftablereader import GlyfTableReader
from aspose.foundation.fonts.truetype.horizontalheader import HorizontalHeader
from aspose.foundation.fonts.truetype.horizontalmetric import HorizontalMetric
from aspose.foundation.fonts.truetype.horizontalmetrics import HorizontalMetrics
from aspose.foundation.fonts.ifontbuilder import IFontBuilder
from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
from aspose.foundation.fonts.truetype.maximumprofile import MaximumProfile
from aspose.foundation.fonts.memoryfontdata import MemoryFontData
from aspose.foundation.fonts.truetype.opentypereader import OpenTypeReader
from aspose.foundation.fonts.physicalfontdata import PhysicalFontData
from aspose.foundation.fonts.sfnt.sfntbuilder import SfntBuilder
from aspose.foundation.fonts.sfnt.sfntreader import SfntReader
from aspose.foundation.fonts.truetype.ttfont import TTFont
from aspose.foundation.fonts.truetype.ttfontbuilder import TTFontBuilder


def choose_h_metric(m1: HorizontalMetric, m2: HorizontalMetric) -> HorizontalMetric:
    # Note: Ideally, we should check the presence of the glyph in cmap or glyph table. But probably
    # it is OK just to check if advance is not zero.
    if m2.advance_width != 0 or m2.left_side_bearing != 0:
        return m2
    return m1


def contains_tag(tagsToWrite: list[str], tag: str) -> bool:
    for tag_to_write in tagsToWrite:
        if tag == tag_to_write:
            return True
    return False


def extract_font_from_ttc(font: TTFont, dstStream: typing.IO[bytes]) -> None:
    with font.data.open_stream() as src_stream:
        reader = OpenTypeReader.create(src_stream, font.physical_data)
        reader.read_header()

        # Copy all font tables from TTC file to builder.
        builder = SfntBuilder(reader.sfnt_reader.offset_table.version)
        for tag in reader.sfnt_reader.table_record_entries.keys:
            builder.add_table(tag, reader.sfnt_reader.read_table(tag))

        builder.write_file_to_stream(dstStream)


def init_glyf_table_reader(reader: SfntReader) -> GlyfTableReader:
    reader.seek_to_table(opentypetabletag.Head)
    font_header = FontHeader.read(reader.binary_reader)

    loca = reader.table_record_entries[opentypetabletag.Loca]
    glyf = reader.table_record_entries[opentypetabletag.Glyf]
    return GlyfTableReader(reader.binary_reader, loca, glyf, font_header.is_loca_short)


def join_cmap(newCmap: Cmap, joinedCmap: Cmap) -> bool:
    new_entries_added = False
    for i in range(newCmap.CharMap.count):
        char_code = newCmap.CharMap.get_key(i)
        glyph_index = newCmap.CharMap.get_by_index(i)
        if not joinedCmap.CharMap.contains_key(char_code):
            joinedCmap.CharMap[char_code] = glyph_index
            new_entries_added = True

    return new_entries_added


def join_embedded_subsets(toJoin: list[TTFont]) -> TTFont:
    if toJoin is None or len(toJoin) == 0:
        return None

    if len(toJoin) == 1:
        return toJoin[0]

    # Note: In most cases MW only clears the unneeded glyphs data. But in rare cases MW also
    # clears cmap, hmtx so we should join them too.
    # Note: At the moment cmap writing code is not optimal and large cmap's could cause overflow. Try to
    # use already encoded cmap as a base if nothing is joined into it.
    # Note: AW at the moment only clears the glyph data when subsetting and embedding to DOCX. In some older
    # versions AW used compact subsets but joining such subsets is not supported here.
    builder: IFontBuilder = SfntBuilder()
    tags_to_join = ['head', 'OS/2', 'hhea', 'maxp', 'cmap', 'hmtx', 'glyf', 'loca']
    use_unparsed_cmap = True
    unparsed_cmap_data = None

    with toJoin[0].data.open_stream() as base_subset_data:
        reader = SfntReader(base_subset_data)
        reader.read_header()
        builder.sfnt_version = reader.offset_table.version
        reader.seek_to_table(opentypetabletag.Maxp)
        joined_maxp = MaximumProfile(reader.binary_reader)
        reader.seek_to_table(opentypetabletag.Head)
        joined_head = FontHeader.read(reader.binary_reader)
        reader.seek_to_table(opentypetabletag.Os2)
        joined_os2 = FontMetrics(reader.binary_reader)
        reader.seek_to_table(opentypetabletag.Hhea)
        joined_hhea = HorizontalHeader(reader.binary_reader)

        unparsed_cmap_data = reader.read_table(opentypetabletag.Cmap)
        reader.seek_to_table(opentypetabletag.Cmap)
        joined_cmap = Cmap.read(reader.binary_reader)

        reader.seek_to_table(opentypetabletag.Hmtx)
        hmtx = HorizontalMetrics.read(
            reader.binary_reader,
            joined_hhea.NumberOfHMetrics,
            joined_maxp.NumGlyphs)
        joined_metrics = list(hmtx.width_pairs)
        joined_lsb = hmtx.left_side_bearings
        glyph_data = IntToObjDictionary(joined_maxp.NumGlyphs)
        join_glyf(reader, glyph_data)

        for entry in reader.table_record_entries.values:
            if not contains_tag(tags_to_join, entry.Tag):
                builder.add_table(entry.Tag, reader.read_table(entry.Tag))

    for subset_number in range(1, len(toJoin)):
        subset = toJoin[subset_number]
        with subset.data.open_stream() as stream:
            reader = SfntReader(stream)
            reader.read_header()
            join_os_2(joined_os2, reader)
            join_maxp(joined_maxp, reader)
            join_glyf(reader, glyph_data)

            # Note: Sometimes MW writes full cmap into one subset (mostly regular style) and truncated cmaps
            # into other subsets. Take the largest cmap as a base cmap and join others into it.
            reader.seek_to_table(opentypetabletag.Cmap)
            new_cmap = Cmap.read(reader.binary_reader)
            if new_cmap.CharMap.count > joined_cmap.CharMap.count:
                unparsed_cmap_data = reader.read_table(opentypetabletag.Cmap)
                temp = joined_cmap
                joined_cmap = new_cmap
                new_cmap = temp
                use_unparsed_cmap = True

            if join_cmap(new_cmap, joined_cmap):
                use_unparsed_cmap = False

            reader.seek_to_table(opentypetabletag.Hhea)
            hhea = HorizontalHeader(reader.binary_reader)
            reader.seek_to_table(opentypetabletag.Hmtx)
            hmtx = HorizontalMetrics.read(
                reader.binary_reader,
                hhea.NumberOfHMetrics,
                joined_maxp.NumGlyphs)
            if hhea.NumberOfHMetrics > len(joined_metrics):
                for i in range(len(joined_metrics), hhea.NumberOfHMetrics):
                    joined_metrics.append(hmtx.width_pairs[i])
                joined_lsb = hmtx.left_side_bearings

            for i in range(len(hmtx.width_pairs)):
                joined_metrics[i] = choose_h_metric(joined_metrics[i], hmtx.width_pairs[i])

    glyf_builder = GlyfTableBuilder(joined_head.is_loca_short)
    for i in range(joined_maxp.NumGlyphs):
        if not glyph_data.contains_key(i):
            glyf_builder.write_empty_glyph()
            continue

        glyf_builder.write_glyph(glyph_data[i])

    glyf_builder.end_table()
    glyf_builder.loca_table.choose_format()
    glyf_builder.build_loca_stream()

    joined_head.is_loca_short = glyf_builder.loca_table.is_loca_short
    joined_hhea.NumberOfHMetrics = len(joined_metrics) & 0xFFFF
    joined_hmtx = HorizontalMetrics(list(joined_metrics), joined_lsb)
    builder.add_table(opentypetabletag.Head, joined_head.to_byte_array())
    builder.add_table(opentypetabletag.Os2, joined_os2.to_byte_array())
    builder.add_table(opentypetabletag.Maxp, joined_maxp.to_byte_array())
    builder.add_table(opentypetabletag.Glyf, glyf_builder.glyf_stream.to_array())
    builder.add_table(opentypetabletag.Loca, glyf_builder.loca_stream.to_array())
    builder.add_table(opentypetabletag.Hhea, joined_hhea.to_byte_array())
    builder.add_table(
        opentypetabletag.Cmap,
        unparsed_cmap_data
        if use_unparsed_cmap
        else joined_cmap.to_byte_array())
    builder.add_table(opentypetabletag.Hmtx, joined_hmtx.to_byte_array())

    joined_data = builder.write_file_to_byte_array()
    is_embedded = toJoin[0].is_embedded
    return TTFontBuilder.read(PhysicalFontData(MemoryFontData(joined_data, None, is_embedded)))


def join_glyf(reader: SfntReader, glyphData: IntToObjDictionary[list[int]]) -> None:
    glyf_reader = init_glyf_table_reader(reader)
    for i in range(glyf_reader.glyph_count):
        if glyf_reader.get_glyph_length(i) > 0 and not glyphData.contains_key(i):
            glyphData[i] = glyf_reader.get_glyph_bytes(i)


def join_maxp(joined: MaximumProfile, reader: SfntReader) -> None:
    reader.seek_to_table(opentypetabletag.Maxp)
    maxp = MaximumProfile(reader.binary_reader)
    joined.MaxContours = ushort_max(joined.MaxContours, maxp.MaxContours)
    joined.MaxPoints = ushort_max(joined.MaxPoints, maxp.MaxPoints)
    joined.MaxStorage = ushort_max(joined.MaxStorage, maxp.MaxStorage)
    joined.MaxZones = ushort_max(joined.MaxZones, maxp.MaxZones)
    joined.MaxComponentDepth = ushort_max(joined.MaxComponentDepth, maxp.MaxComponentDepth)
    joined.MaxComponentElements = ushort_max(joined.MaxComponentElements, maxp.MaxComponentElements)
    joined.MaxCompositeContours = ushort_max(joined.MaxCompositeContours, maxp.MaxCompositeContours)
    joined.MaxCompositePoints = ushort_max(joined.MaxCompositePoints, maxp.MaxCompositePoints)
    joined.MaxFunctionDefs = ushort_max(joined.MaxFunctionDefs, maxp.MaxFunctionDefs)
    joined.MaxInstructionDefs = ushort_max(joined.MaxInstructionDefs, maxp.MaxInstructionDefs)
    joined.MaxStackElements = ushort_max(joined.MaxStackElements, maxp.MaxStackElements)
    joined.MaxTwilightPoints = ushort_max(joined.MaxTwilightPoints, maxp.MaxTwilightPoints)
    joined.MaxSizeOfInstructions = ushort_max(joined.MaxSizeOfInstructions, maxp.MaxSizeOfInstructions)


def join_os_2(joined: FontMetrics, reader: SfntReader) -> None:
    reader.seek_to_table(opentypetabletag.Os2)
    os2 = FontMetrics(reader.binary_reader)
    joined.usLastCharIndex = ushort_max(joined.usLastCharIndex, os2.usLastCharIndex)


def ushort_max(val1: int, val2: int) -> int:
    # Java doesn't have unsigned short value and need some conversion to compare and save max value
    return max(val1, val2)
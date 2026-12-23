from __future__ import annotations
from aspose.foundation.fonts.truetype.tttable import TTTable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class PostScript(TTTable):
    Version10: int = 0x00010000
    Version20: int = 0x00020000
    Version25: int = 0x00025000
    Version30: int = 0x00030000
    __standard_macintosh_glyph_count: int = 258

    def __init__(self, reader: BigEndianBinaryReader, tableLength: int) -> None:
        super().__init__()
        table_start_position = reader.base_stream.tell()
        self.Version: int = reader.read_int_32()  # uint in file
        self.ItalicAngle: int = reader.read_int_32()  # uint in file
        self.UnderlinePosition: int = reader.read_int_16()
        self.UnderlineThickness: int = reader.read_int_16()
        self.IsFixedPitch: int = reader.read_int_32()  # uint in file
        self.MinMemType42: int = reader.read_int_32()  # uint in file
        self.MaxMemType42: int = reader.read_int_32()  # uint in file
        self.MinMemType1: int = reader.read_int_32()  # uint in file
        self.MaxMemType1: int = reader.read_int_32()  # uint in file

        if self.Version == PostScript.Version20:
            self.NumberOfGlyphs: int = reader.read_u_int_16()

            self.GlyphNameIndexes: list[int] = [0] * self.NumberOfGlyphs
            max_glyph_name_index = 0
            for i in range(len(self.GlyphNameIndexes)):
                index = reader.read_u_int_16()
                self.GlyphNameIndexes[i] = index

                # According to the spec, indexes over 32767 are reserved.
                if index <= 32767:
                    max_glyph_name_index = max(index, max_glyph_name_index)

            # The first 258 indexes are standard names not stored on file.
            # C# sizes the list from the name count; the capacity has no effect.
            self.Names: list[str] = []
            name_index = self.__standard_macintosh_glyph_count
            while True:
                # There is no need to read names that are not referenced even if they are present in the table.
                if name_index > max_glyph_name_index:
                    break

                # WORDSNET-10428 Stop reading when we reach the end of the table.
                if reader.base_stream.tell() >= table_start_position + tableLength:
                    break

                self.Names.append(PostScript.read_pascal_string(reader))
                name_index += 1
        elif self.Version in (PostScript.Version10, PostScript.Version30):
            # No PostScript names are provided in this file.
            pass
        else:
            # WORDSNET-26737 Custom font with version 2.8: treated as version 3.0.
            self.Version = PostScript.Version30

    def subset(self, usedGlyphs: SortedIntegerListGeneric[int]) -> None:
        # It is easier for us to set these all to zeroes so the print driver figures it out for itself.
        self.MinMemType42 = 0
        self.MaxMemType42 = 0
        self.MinMemType1 = 0
        self.MaxMemType1 = 0

        if self.Version == PostScript.Version20:
            self.subset_version_20_fields(usedGlyphs)
        elif self.Version in (PostScript.Version10, PostScript.Version30):
            # No PostScript names are provided in this file.
            pass
        else:
            raise InvalidOperationException("Unexpected PostScript table version.")

    def subset_version_20_fields(self, usedGlyphs: SortedIntegerListGeneric[int]) -> None:
        new_glyph_name_indexes = [0] * usedGlyphs.count
        new_names: list[str] = []

        # This loop copies only used glyph names into new arrays.
        for i in range(usedGlyphs.count):
            old_glyph_index = usedGlyphs.get_key(i)
            new_glyph_index = usedGlyphs.get_by_index(i)

            # WORDSNET-21910 The NumberOfGlyphs in post table is less than actual number of glyphs in the font
            # for subsets embedded into the customer document.
            if old_glyph_index < self.NumberOfGlyphs:
                if not 0 <= old_glyph_index < len(self.GlyphNameIndexes):
                    raise IndexOutOfRangeException()
                old_name_index = self.GlyphNameIndexes[old_glyph_index]
            else:
                old_name_index = 0

            if old_name_index < self.__standard_macintosh_glyph_count or old_name_index > 32767:
                # System or reserved value. Names for these are not stored in the file.
                if not 0 <= new_glyph_index < len(new_glyph_name_indexes):
                    raise IndexOutOfRangeException()
                new_glyph_name_indexes[new_glyph_index] = old_name_index & 0xFFFF
                continue

            # For values 258..32767 need to subtract 258 and then use as an index into the name array.
            old_name_index_normalized = old_name_index - self.__standard_macintosh_glyph_count

            # WORDSNET-10428 If there is no name for the glyph in the file then set it to 0.
            if old_name_index_normalized >= len(self.Names):
                if not 0 <= new_glyph_index < len(new_glyph_name_indexes):
                    raise IndexOutOfRangeException()
                new_glyph_name_indexes[new_glyph_index] = 0
                continue

            if not 0 <= old_name_index_normalized < len(self.Names):
                raise ArgumentOutOfRangeException("index")
            name = self.Names[old_name_index_normalized]

            # Store the name and its index in the new array.
            new_names.append(name)
            new_name_index = len(new_names) - 1
            if not 0 <= new_glyph_index < len(new_glyph_name_indexes):
                raise IndexOutOfRangeException()
            new_glyph_name_indexes[new_glyph_index] = (new_name_index + self.__standard_macintosh_glyph_count) & 0xFFFF

        self.NumberOfGlyphs = usedGlyphs.count & 0xFFFF
        self.GlyphNameIndexes = new_glyph_name_indexes
        self.Names = new_names

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_int_32(self.Version)  # uint in file
        writer.write_int_32(self.ItalicAngle)  # uint in file
        writer.write_int_16(self.UnderlinePosition)
        writer.write_int_16(self.UnderlineThickness)
        writer.write_int_32(self.IsFixedPitch)  # uint in file
        writer.write_int_32(self.MinMemType42)  # uint in file
        writer.write_int_32(self.MaxMemType42)  # uint in file
        writer.write_int_32(self.MinMemType1)  # uint in file
        writer.write_int_32(self.MaxMemType1)  # uint in file

        if self.Version == PostScript.Version20:
            writer.write_int_16(self.NumberOfGlyphs)

            for index in self.GlyphNameIndexes:
                writer.write_int_16(index)

            for name in self.Names:
                PostScript.write_pascal_string(name, writer)
        elif self.Version in (PostScript.Version10, PostScript.Version30):
            # No PostScript names are provided in this file.
            pass
        else:
            raise InvalidOperationException("Unexpected PostScript table version.")

    @staticmethod
    def read_pascal_string(reader: BigEndianBinaryReader) -> str:
        char_count = reader.read_byte()

        if reader.base_stream.tell() + char_count > streams.length(reader.base_stream):
            remaining = streams.length(reader.base_stream) - reader.base_stream.tell()
            char_count = ((remaining + 2**31) & 0xFFFFFFFF) - 2**31  # (int) cast of a long

        data = reader.read_bytes(char_count)

        encoding = Encoding.ASCII
        return encoding.get_string(data)

    @staticmethod
    def write_pascal_string(s: str, writer: BigEndianBinaryWriter) -> None:
        # s.Length counts UTF-16 code units: a character beyond the BMP is two of them.
        if sum(2 if ord(c) > 0xFFFF else 1 for c in s) > 255:
            raise InvalidOperationException("The PostScript glyph name is too long.")

        encoding = Encoding.ASCII
        data = encoding.get_bytes(s)

        writer.write_byte(len(data) & 0xFF)
        writer.write_bytes(data, 0, len(data))
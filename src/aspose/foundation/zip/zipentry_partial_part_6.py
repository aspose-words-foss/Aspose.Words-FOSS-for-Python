from __future__ import annotations
import math
import os
from datetime import datetime, timezone

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.compressionlevel import CompressionLevel
    from dotnet.encoding import Encoding
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import NotSupportedException
    from aspose.foundation.common.zip64option import Zip64Option
    from aspose.foundation.zip.enums.zipentrysource import ZipEntrySource
else:
    CompressionLevel = _lazy_import(globals(), 'CompressionLevel', 'aspose.foundation.zip.compressionlevel', 'CompressionLevel')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    Zip64Option = _lazy_import(globals(), 'Zip64Option', 'aspose.foundation.common.zip64option', 'Zip64Option')
    ZipEntrySource = _lazy_import(globals(), 'ZipEntrySource', 'aspose.foundation.zip.enums.zipentrysource', 'ZipEntrySource')

_FILETIME_EPOCH = datetime(1601, 1, 1)


def _le_bytes(value: int, size: int) -> list:
    return [(value >> (8 * k)) & 0xFF for k in range(size)]


def _to_file_time(value: datetime) -> int:
    utc = value.astimezone(timezone.utc).replace(tzinfo=None)
    delta = utc - _FILETIME_EPOCH
    return (delta.days * 86400 + delta.seconds) * 10_000_000 + delta.microseconds * 10


def _double_to_int32(v: float) -> int:
    if math.isnan(v):
        return 0
    if v >= 2147483647:
        return 2147483647
    if v <= -2147483648:
        return -2147483648
    return int(v)


class ZipEntry_partial_part_6:

    @property
    def compression_flags(self) -> int:
        level = self._zipfile.compression_level
        if level == CompressionLevel.Level1:
            return 0x06
        if level in (CompressionLevel.Level2, CompressionLevel.Level3):
            return 0x04
        if level in (
            CompressionLevel.Level4,
            CompressionLevel.Level5,
            CompressionLevel.Level6,
            CompressionLevel.Level7,
            CompressionLevel.Level8,
        ):
            return 0x00
        if level == CompressionLevel.Level9:
            return 0x02
        raise NotSupportedException()

    def cons_extra_field(self, forCentralDirectory: bool) -> list:
        from aspose.foundation.zip.zipentry import ZipEntry

        list_of_blocks = []
        block = None

        # Always emit an extra field with zip64 information.
        if self._zipfile._zip64 != Zip64Option.Never:
            sz = 4 + (28 if forCentralDirectory else 16)
            block = [0] * sz
            i = 0

            if self._ZipEntry__presume_zip_64:
                block[i] = 0x01
                i += 1
                block[i] = 0x00
                i += 1
            else:
                block[i] = 0x99
                i += 1
                block[i] = 0x99
                i += 1

            # DataSize
            block[i] = (sz - 4) & 0xFF
            i += 1
            block[i] = 0x00
            i += 1

            # uncompressed size
            block[i:i + 8] = _le_bytes(self._UncompressedSize, 8)
            i += 8
            # compressed size
            block[i:i + 8] = _le_bytes(self._CompressedSize, 8)

            if forCentralDirectory:
                i += 8
                # relative offset
                block[i:i + 8] = _le_bytes(self._RelativeOffsetOfLocalHeader, 8)
                i += 8
                # starting disk number
                block[i:i + 4] = _le_bytes(0, 4)
            list_of_blocks.append(block)

        if self._ZipEntry__ntfs_times_are_set and self._ZipEntry__emit_ntfs_times:
            block = [0] * (32 + 4)
            i = 0
            # header id
            block[i] = 0x0A
            i += 1
            block[i] = 0x00
            i += 1
            # data size
            block[i] = 32
            i += 1
            block[i] = 0
            i += 1
            # reserved
            i += 4
            # time tag
            block[i] = 0x01
            i += 1
            block[i] = 0x00
            i += 1
            # data size (again)
            block[i] = 24
            i += 1
            block[i] = 0
            i += 1

            z = _to_file_time(self._ZipEntry__mtime)
            block[i:i + 8] = _le_bytes(z, 8)
            i += 8
            z = _to_file_time(self._ZipEntry__atime)
            block[i:i + 8] = _le_bytes(z, 8)
            i += 8
            z = _to_file_time(self._ZipEntry__ctime)
            block[i:i + 8] = _le_bytes(z, 8)

            list_of_blocks.append(block)

        if self._ZipEntry__ntfs_times_are_set and self._ZipEntry__emit_unix_times:
            length = 5 + 4
            if not forCentralDirectory:
                length += 8

            block = [0] * length
            i = 0
            # header id
            block[i] = 0x55
            i += 1
            block[i] = 0x54
            i += 1
            # data size
            block[i] = (length - 4) & 0xFF
            i += 1
            block[i] = 0
            i += 1
            # flags
            block[i] = 0x07
            i += 1

            unix_epoch = ZipEntry._ZipEntry__unix_epoch
            z = _double_to_int32((self._ZipEntry__mtime - unix_epoch).total_seconds())
            block[i:i + 4] = _le_bytes(z, 4)
            i += 4
            if not forCentralDirectory:
                z = _double_to_int32((self._ZipEntry__atime - unix_epoch).total_seconds())
                block[i:i + 4] = _le_bytes(z, 4)
                i += 4
                z = _double_to_int32((self._ZipEntry__ctime - unix_epoch).total_seconds())
                block[i:i + 4] = _le_bytes(z, 4)
            list_of_blocks.append(block)

        # concatenate any blocks we've got
        aggregate_block = None
        if len(list_of_blocks) > 0:
            total_length = 0
            for b in list_of_blocks:
                total_length += len(b)
            aggregate_block = [0] * total_length
            current = 0
            for b in list_of_blocks:
                aggregate_block[current:current + len(b)] = b
                current += len(b)

        return aggregate_block

    def default_want_compression(self) -> bool:
        if self._LocalFileName is not None:
            return self.seems_compressible(self._LocalFileName)

        if self._ZipEntry__file_name_in_archive is not None:
            return self.seems_compressible(self._ZipEntry__file_name_in_archive)

        return True

    def figure_compression_method_for_writing(self, cycle: int) -> None:
        # if we've already tried with compression... turn it off this time
        if cycle > 1:
            self._CompressionMethod = 0x0
        # compression for directories = 0x00 (No Compression)
        elif self.is_directory:
            self._CompressionMethod = 0x0
        elif self._ZipEntry__FileDataPosition != -1:
            # The entry was read from an existing zip archive; keep its data and metadata.
            pass
        else:
            # If __FileDataPosition is zero, the data comes from a file or stream.
            if self._Source == ZipEntrySource.Stream:
                # workitem 7742
                if self._ZipEntry__source_stream is not None and self._ZipEntry__source_stream.seekable():
                    file_length = streams.length(self._ZipEntry__source_stream)
                    if file_length == 0:
                        self._CompressionMethod = 0x00
                        return
            else:
                # special case zero-length files
                file_length = os.path.getsize(self.local_file_name)
                if file_length == 0:
                    self._CompressionMethod = 0x00
                    return

            if self._ZipEntry__force_no_compression or self._zipfile.compression_level == CompressionLevel.None_:
                self._CompressionMethod = 0x00
                return

            if self.want_compression is not None:
                if self.want_compression(self.local_file_name, self._ZipEntry__file_name_in_archive):
                    self._CompressionMethod = 0x08
                else:
                    self._CompressionMethod = 0x00
                return

            # if there is no callback set, we use the default behavior.
            if self.default_want_compression():
                self._CompressionMethod = 0x08
            else:
                self._CompressionMethod = 0x00

    def generate_comment_bytes(self) -> Encoding:
        from aspose.foundation.zip.zipentry import ZipEntry

        ibm437 = ZipEntry._ZipEntry__ibm_437
        self._ZipEntry__comment_bytes = ibm437.get_bytes(self._Comment)
        # need to use this form of GetString() for .NET CF
        s1 = ibm437.get_string(self._ZipEntry__comment_bytes, 0, len(self._ZipEntry__comment_bytes))
        if s1 == self._Comment:
            return ibm437
        else:
            self._ZipEntry__comment_bytes = self._ZipEntry__provisional_alternate_encoding.get_bytes(self._Comment)
            return self._ZipEntry__provisional_alternate_encoding

    @property
    def local_file_name(self) -> str:
        return self._LocalFileName

    @staticmethod
    def seems_compressible(filename: str) -> bool:
        from aspose.foundation.zip.zipentry import ZipEntry

        return ZipEntry._ZipEntry__incompressible_regex.search(filename) is None

    def want_read_again(self) -> bool:
        if self._UncompressedSize < 0x10:
            return False
        if self._CompressionMethod == 0x00:
            return False
        if self._zipfile.compression_level == CompressionLevel.None_:
            return False
        if self._CompressedSize < self._UncompressedSize:
            return False
        if self.force_no_compression:
            return False
        if self._Source == ZipEntrySource.Stream and not self._ZipEntry__source_stream.seekable():
            return False

        if self._zipCrypto is not None and (self.compressed_size - 12) <= self.uncompressed_size:
            return False

        # finally, check the delegate
        if self.will_read_twice_on_inflation is not None:
            return self.will_read_twice_on_inflation(self._UncompressedSize, self._CompressedSize, self.file_name)

        return True

    def get_encoded_file_name_bytes(self) -> list:
        from aspose.foundation.zip.zipentry import ZipEntry

        ibm437 = ZipEntry._ZipEntry__ibm_437
        file_name = self.file_name

        # flip the backslashes to forward-slashes
        slash_fixed = file_name.replace("\\", "/")
        if (
            ZipEntry._ZipEntry__trim_volume_from_fully_qualified_paths
            and len(file_name) >= 3
            and file_name[1] == ':'
            and slash_fixed[2] == '/'
        ):
            # trim off volume letter, colon, and slash
            s1 = slash_fixed[3:]
        elif len(file_name) >= 4 and slash_fixed[0] == '/' and slash_fixed[1] == '/':
            n = slash_fixed.find('/', 2)
            if n == -1:
                raise ArgumentException("The path for that entry appears to be badly formatted")
            s1 = slash_fixed[n + 1:]
        elif len(file_name) >= 3 and slash_fixed[0] == '.' and slash_fixed[1] == '/':
            # trim off dot and slash
            s1 = slash_fixed[2:]
        else:
            s1 = slash_fixed

        # workitem 6513: when writing, use the alternative encoding only when ibm437 will not do.
        result = ibm437.get_bytes(s1)
        # need to use this form of GetString() for .NET CF
        s2 = ibm437.get_string(result, 0, len(result))
        self._ZipEntry__comment_bytes = None
        if s2 == s1:
            # file can be encoded with ibm437, now try comment

            # case 1: no comment.  use ibm437
            if self._Comment is None or len(self._Comment) == 0:
                self._ZipEntry__actual_encoding = ibm437
                return result

            # there is a comment.  Get the encoded form.
            comment_encoding = self.generate_comment_bytes()

            # case 2: if the comment also uses 437, we're good.
            if comment_encoding.code_page == 437:
                self._ZipEntry__actual_encoding = ibm437
                return result

            # case 3: comment requires non-437 code page. Use the same code page for the filename.
            self._ZipEntry__actual_encoding = comment_encoding
            result = comment_encoding.get_bytes(s1)
            return result
        else:
            # Cannot encode with ibm437 safely. Use the provisional encoding.
            result = self._ZipEntry__provisional_alternate_encoding.get_bytes(s1)
            if self._Comment is not None and len(self._Comment) != 0:
                self._ZipEntry__comment_bytes = self._ZipEntry__provisional_alternate_encoding.get_bytes(self._Comment)

            self._ZipEntry__actual_encoding = self._ZipEntry__provisional_alternate_encoding
            return result
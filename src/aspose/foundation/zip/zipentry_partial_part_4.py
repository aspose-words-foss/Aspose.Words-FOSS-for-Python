from __future__ import annotations

import datetime
import os
import typing
from typing import overload

from aspose.foundation.zip.enums.zipconstants import PackedToRemovableMedia, ZipDirEntrySignature, ZipEntrySignature
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from aspose.foundation.zip.badreadexception import BadReadException
    from dotnet.encoding import streams
    from aspose.foundation.zip.enums.extractexistingfileaction import ExtractExistingFileAction
    from aspose.foundation.zip.sharedutilities import SharedUtilities
    from aspose.foundation.zip.enums.zipentrytimestamp import ZipEntryTimestamp
    from aspose.foundation.common.zipexception import ZipException
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    BadReadException = _lazy_import(globals(), 'BadReadException', 'aspose.foundation.zip.badreadexception', 'BadReadException')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ExtractExistingFileAction = _lazy_import(globals(), 'ExtractExistingFileAction', 'aspose.foundation.zip.enums.extractexistingfileaction', 'ExtractExistingFileAction')
    SharedUtilities = _lazy_import(globals(), 'SharedUtilities', 'aspose.foundation.zip.sharedutilities', 'SharedUtilities')
    ZipEntryTimestamp = _lazy_import(globals(), 'ZipEntryTimestamp', 'aspose.foundation.zip.enums.zipentrytimestamp', 'ZipEntryTimestamp')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')

if typing.TYPE_CHECKING:
    from aspose.foundation.zip.zipentry import ZipEntry


def _int16(value: int) -> int:
    return ((value + 0x8000) & 0xFFFF) - 0x8000


def _int32_at(buffer: list[int], j: int) -> int:
    return int.from_bytes(bytes(buffer[j:j + 4]), "little", signed=True)


def _int64_at(buffer: list[int], j: int) -> int:
    return int.from_bytes(bytes(buffer[j:j + 8]), "little", signed=True)


def _utc_now() -> datetime.datetime:
    return datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)


def _file_time_utc(z: int) -> datetime.datetime:
    return datetime.datetime(1601, 1, 1) + datetime.timedelta(microseconds=z // 10)


class ZipEntry_partial_part_4:

    @overload
    def extract(self) -> None: ...

    @overload
    def extract(self, extractExistingFile: ExtractExistingFileAction, /) -> None: ...

    @overload
    def extract(self, stream: typing.IO[bytes], /) -> None: ...

    @overload
    def extract(self, baseDirectory: str, /) -> None: ...

    @overload
    def extract(self, baseDirectory: str, extractExistingFile: ExtractExistingFileAction, /) -> None: ...

    def extract(self, extractExistingFile: ExtractExistingFileAction | typing.IO[bytes] | str = ..., extractExistingFile_2: ExtractExistingFileAction = ..., /) -> None:
        if extractExistingFile is ...:
            self.internal_extract(".", None, None)
            return
        if isinstance(extractExistingFile, ExtractExistingFileAction):
            self.extract_existing_file = extractExistingFile
            self.internal_extract(".", None, None)
        elif isinstance(extractExistingFile, str):
            if extractExistingFile_2 is not ...:
                self.extract_existing_file = extractExistingFile_2
            self.internal_extract(extractExistingFile, None, None)
        else:
            self.internal_extract(None, extractExistingFile, None)

    @overload
    def extract_with_password(self, password: str, /) -> None: ...

    @overload
    def extract_with_password(self, baseDirectory: str, password: str, /) -> None: ...

    @overload
    def extract_with_password(self, extractExistingFile: ExtractExistingFileAction, password: str, /) -> None: ...

    @overload
    def extract_with_password(self, baseDirectory: str, extractExistingFile: ExtractExistingFileAction, password: str, /) -> None: ...

    @overload
    def extract_with_password(self, stream: typing.IO[bytes], password: str, /) -> None: ...

    def extract_with_password(self, password: str | ExtractExistingFileAction | typing.IO[bytes], extractExistingFile: str | ExtractExistingFileAction = ..., password_3: str = ..., /) -> None:
        if password_3 is not ...:
            self.extract_existing_file = extractExistingFile
            self.internal_extract(password, None, password_3)
            return
        if extractExistingFile is ...:
            self.internal_extract(".", None, password)
            return
        pw = extractExistingFile
        if isinstance(password, ExtractExistingFileAction):
            self.extract_existing_file = password
            self.internal_extract(".", None, pw)
        elif isinstance(password, str):
            self.internal_extract(password, None, pw)
        else:
            self.internal_extract(None, password, pw)

    @staticmethod
    def handle_pk_00_prefix(s: typing.IO[bytes]) -> None:
        # in some cases, the zip file begins with "PK00". This is a throwback and is rare,
        # but we handle it anyway. We do not change behavior based on it.
        datum = SharedUtilities.read_int(s) & 0xFFFFFFFF
        if datum != PackedToRemovableMedia:
            s.seek(-4, os.SEEK_CUR)  # unread the block

    @staticmethod
    def handle_unexpected_data_descriptor(entry: ZipEntry) -> None:
        s = entry.archive_stream

        # In some cases, the "data descriptor" is present, without a signature, even when
        # bit 3 of the BitField is NOT SET. This is the CRC, followed
        # by the compressed length and the uncompressed length (4 bytes for each
        # of those three elements). Need to check that here.
        datum = SharedUtilities.read_int(s) & 0xFFFFFFFF
        if datum == entry._Crc32:
            sz = SharedUtilities.read_int(s)
            if sz == entry._CompressedSize:
                sz = SharedUtilities.read_int(s)
                if sz == entry._UncompressedSize:
                    pass  # ignore everything and discard it.
                else:
                    s.seek(-12, os.SEEK_CUR)  # unread the three blocks
            else:
                s.seek(-8, os.SEEK_CUR)  # unread the two blocks
        else:
            s.seek(-4, os.SEEK_CUR)  # unread the block

    @staticmethod
    def is_not_valid_sig(signature: int) -> bool:
        return signature != ZipEntrySignature

    @staticmethod
    def is_not_valid_zip_dir_entry_sig(signature: int) -> bool:
        return signature != ZipDirEntrySignature

    def process_extra_field(self, extraFieldLength: int) -> int:
        additional_bytes_read = 0

        s = self.archive_stream

        if extraFieldLength > 0:
            buffer = [0] * extraFieldLength
            self._Extra = buffer
            additional_bytes_read = streams.read(s, buffer, 0, len(buffer))
            posn = s.tell() - additional_bytes_read
            j = 0
            while j < len(buffer):
                start = j

                header_id = (buffer[j] + buffer[j + 1] * 256) & 0xFFFF
                data_size = _int16(buffer[j + 2] + buffer[j + 3] * 256)

                j += 4

                if header_id == 0x000A:  # NTFS ctime, atime, mtime
                    j = self.process_extra_field_windows_times(buffer, j, data_size, posn)
                elif header_id == 0x5455:  # Unix ctime, atime, mtime
                    j = self.process_extra_field_unix_times(buffer, j, data_size, posn)
                elif header_id == 0x5855:  # Info-zip Extra field (outdated)
                    # This is outdated, so the field is supported on read only.
                    j = self.process_extra_field_info_zip_times(buffer, j, data_size, posn)
                elif header_id == 0x0001:  # ZIP64
                    j = self.process_extra_field_zip_64(buffer, j, data_size, posn)
                elif header_id == 0x0017:  # workitem 7968: handle PKWare Strong encryption header
                    j = self.process_extra_field_pkware_strong_encryption(buffer, j)
                else:
                    # RK There should be a default case and it should be handled in a reasonable manner.
                    pass

                # move to the next Header in the extra field
                j = start + data_size + 4
        return additional_bytes_read

    def process_extra_field_info_zip_times(self, Buffer: list[int], j: int, DataSize: int, posn: int) -> int:
        from aspose.foundation.zip.zipentry import ZipEntry

        if DataSize != 12 and DataSize != 8:
            raise BadReadException(
                "  Unexpected datasize (0x" + format(DataSize & 0xFFFF, "04X")
                + ") for InfoZip v1 extra field at position 0x"
                + format(posn & 0xFFFFFFFFFFFFFFFF, "016X"))

        timet = _int32_at(Buffer, j)
        self._ZipEntry__mtime = ZipEntry._ZipEntry__unix_epoch + datetime.timedelta(seconds=timet)
        j += 4

        timet = _int32_at(Buffer, j)
        self._ZipEntry__atime = ZipEntry._ZipEntry__unix_epoch + datetime.timedelta(seconds=timet)
        j += 4

        self._ZipEntry__ctime = _utc_now()

        self._ZipEntry__ntfs_times_are_set = True
        self._ZipEntry__timestamp |= ZipEntryTimestamp.InfoZip1
        return j

    def process_extra_field_unix_times(self, Buffer: list[int], j: int, DataSize: int, posn: int) -> int:
        from aspose.foundation.zip.zipentry import ZipEntry

        # The Unix filetimes are 32-bit unsigned integers,
        # storing seconds since Unix epoch.
        if DataSize != 13 and DataSize != 9 and DataSize != 5:
            raise BadReadException(
                "  Unexpected datasize (0x" + format(DataSize & 0xFFFF, "04X")
                + ") for Extended Timestamp extra field at position 0x"
                + format(posn & 0xFFFFFFFFFFFFFFFF, "016X"))

        remaining_data = DataSize

        if DataSize == 13 or self._ZipEntry__read_extra_depth > 1:
            flag = Buffer[j]
            j += 1
            remaining_data -= 1
            if (flag & 0x0001) != 0 and remaining_data >= 4:
                timet = _int32_at(Buffer, j)
                self._ZipEntry__mtime = ZipEntry._ZipEntry__unix_epoch + datetime.timedelta(seconds=timet)
                j += 4
                remaining_data -= 4

            if (flag & 0x0002) != 0 and remaining_data >= 4:
                timet = _int32_at(Buffer, j)
                self._ZipEntry__atime = ZipEntry._ZipEntry__unix_epoch + datetime.timedelta(seconds=timet)
                j += 4
                remaining_data -= 4
            else:
                self._ZipEntry__atime = _utc_now()

            if (flag & 0x0004) != 0 and remaining_data >= 4:
                timet = _int32_at(Buffer, j)
                self._ZipEntry__ctime = ZipEntry._ZipEntry__unix_epoch + datetime.timedelta(seconds=timet)
                j += 4
            else:
                self._ZipEntry__ctime = _utc_now()

            self._ZipEntry__timestamp |= ZipEntryTimestamp.Unix
            self._ZipEntry__ntfs_times_are_set = True
            self._ZipEntry__emit_unix_times = True
        else:
            self.read_extra_field()  # will recurse
        return j

    def process_extra_field_windows_times(self, Buffer: list[int], j: int, DataSize: int, posn: int) -> int:
        # The NTFS filetimes are 64-bit unsigned integers, stored in Intel
        # (least significant byte first) byte order. They are expressed as the
        # number of 1.0E-07 seconds past WinNT "epoch", which is
        # "01-Jan-1601 00:00:00 UTC".
        if DataSize != 32:
            raise BadReadException(
                "  Unexpected datasize (0x" + format(DataSize & 0xFFFF, "04X")
                + ") for NTFS times extra field at position 0x"
                + format(posn & 0xFFFFFFFFFFFFFFFF, "016X"))

        j += 4  # reserved
        timetag = Buffer[j] + Buffer[j + 1] * 256
        addlsize = Buffer[j + 2] + Buffer[j + 3] * 256
        j += 4  # tag and size

        if timetag == 0x0001 and addlsize == 24:
            z = _int64_at(Buffer, j)
            self._ZipEntry__mtime = _file_time_utc(z)
            j += 8

            z = _int64_at(Buffer, j)
            self._ZipEntry__atime = _file_time_utc(z)
            j += 8

            z = _int64_at(Buffer, j)
            self._ZipEntry__ctime = _file_time_utc(z)
            j += 8

            self._ZipEntry__ntfs_times_are_set = True
            self._ZipEntry__timestamp |= ZipEntryTimestamp.Windows
            self._ZipEntry__emit_ntfs_times = True
        return j

    def process_extra_field_zip_64(self, Buffer: list[int], j: int, DataSize: int, posn: int) -> int:
        # The PKWare spec says that any of {UncompressedSize, CompressedSize,
        # RelativeOffset} exceeding 0xFFFFFFFF can lead to the ZIP64 header,
        # and the ZIP64 header may contain one or more of those. If the
        # values are present, they will be found in the prescribed order.
        # There may also be a 4-byte "disk start number."
        self._ZipEntry__input_uses_zip_64 = True

        remaining_data = DataSize

        if self._UncompressedSize == 0xFFFFFFFF:
            if remaining_data < 8:
                raise BadReadException(
                    "  Missing data for ZIP64 extra field (Uncompressed Size) at position 0x"
                    + format(posn & 0xFFFFFFFFFFFFFFFF, "016X"))

            self._UncompressedSize = _int64_at(Buffer, j)
            j += 8
            remaining_data -= 8
        if self._CompressedSize == 0xFFFFFFFF:
            if remaining_data < 8:
                raise BadReadException(
                    "  Missing data for ZIP64 extra field (Compressed Size) at position 0x"
                    + format(posn & 0xFFFFFFFFFFFFFFFF, "016X"))

            self._CompressedSize = _int64_at(Buffer, j)
            j += 8
            remaining_data -= 8
        if self._RelativeOffsetOfLocalHeader == 0xFFFFFFFF:
            if remaining_data < 8:
                raise BadReadException(
                    "  Missing data for ZIP64 extra field (Relative Offset) at position 0x"
                    + format(posn & 0xFFFFFFFFFFFFFFFF, "016X"))

            self._RelativeOffsetOfLocalHeader = _int64_at(Buffer, j)
            j += 8

        # Ignore anything else. Potentially there are 4 more bytes for the
        # disk start number. DotNetZip currently doesn't handle multi-disk archives.
        return j

    def read_extra_field(self) -> None:
        self._ZipEntry__read_extra_depth += 1
        # workitem 8098: ok (restore)
        posn = self.archive_stream.tell()

        self._zipfile.seek_from_origin(self._RelativeOffsetOfLocalHeader)
        block = [0] * 30
        streamutil.read(self.archive_stream, block, 0, len(block))

        i = 26
        filename_length = _int16(block[i] + block[i + 1] * 256)
        i += 2
        extra_field_length = _int16(block[i] + block[i + 1] * 256)

        # workitem 8098: ok (relative)
        self.archive_stream.seek(filename_length, os.SEEK_CUR)

        self.process_extra_field(extra_field_length)

        # workitem 8098: ok (restore)
        self.archive_stream.seek(posn, os.SEEK_SET)
        self._ZipEntry__read_extra_depth -= 1

    @staticmethod
    def read_weak_encryption_header(s: typing.IO[bytes], buffer: list[int]) -> int:
        # PKZIP encrypts the compressed data stream. Encrypted files must
        # be decrypted before they can be extracted.

        # read the 12-byte encryption header
        additional_bytes_read = streams.read(s, buffer, 0, 12)
        if additional_bytes_read != 12:
            raise ZipException("Unexpected end of data at position 0x" + format(s.tell() & 0xFFFFFFFF, "08X"))

        return additional_bytes_read
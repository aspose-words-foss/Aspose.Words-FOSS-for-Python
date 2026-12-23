from __future__ import annotations
import datetime
import os
import typing
from typing import overload

from dotnet.exceptions import NotSupportedException
from aspose.foundation.zip.enums.zipconstants import ZipEntryDataDescriptorSignature
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.compressionlevel import CompressionLevel
    from aspose.foundation.zip.compressionmode import CompressionMode
    from aspose.foundation.zip.countingstream import CountingStream
    from aspose.foundation.zip.crccalculatorstream import CrcCalculatorStream
    from aspose.foundation.zip.cryptomode import CryptoMode
    from aspose.foundation.base.datetimeutil import get_now
    from aspose.foundation.zip.deflatestream import DeflateStream
    from dotnet.encoding import streams
    from aspose.foundation.zip.enums.encryptionalgorithm import EncryptionAlgorithm
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.zip.sharedutilities import SharedUtilities
    from aspose.foundation.common.zip64option import Zip64Option
    from aspose.foundation.zip.zipcipherstream import ZipCipherStream
    from aspose.foundation.zip.enums.zipentrysource import ZipEntrySource
    from aspose.foundation.common.zipexception import ZipException
else:
    CompressionLevel = _lazy_import(globals(), 'CompressionLevel', 'aspose.foundation.zip.compressionlevel', 'CompressionLevel')
    CompressionMode = _lazy_import(globals(), 'CompressionMode', 'aspose.foundation.zip.compressionmode', 'CompressionMode')
    CountingStream = _lazy_import(globals(), 'CountingStream', 'aspose.foundation.zip.countingstream', 'CountingStream')
    CrcCalculatorStream = _lazy_import(globals(), 'CrcCalculatorStream', 'aspose.foundation.zip.crccalculatorstream', 'CrcCalculatorStream')
    CryptoMode = _lazy_import(globals(), 'CryptoMode', 'aspose.foundation.zip.cryptomode', 'CryptoMode')
    get_now = _lazy_import(globals(), 'get_now', 'aspose.foundation.base.datetimeutil', 'get_now')
    DeflateStream = _lazy_import(globals(), 'DeflateStream', 'aspose.foundation.zip.deflatestream', 'DeflateStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    EncryptionAlgorithm = _lazy_import(globals(), 'EncryptionAlgorithm', 'aspose.foundation.zip.enums.encryptionalgorithm', 'EncryptionAlgorithm')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    SharedUtilities = _lazy_import(globals(), 'SharedUtilities', 'aspose.foundation.zip.sharedutilities', 'SharedUtilities')
    Zip64Option = _lazy_import(globals(), 'Zip64Option', 'aspose.foundation.common.zip64option', 'Zip64Option')
    ZipCipherStream = _lazy_import(globals(), 'ZipCipherStream', 'aspose.foundation.zip.zipcipherstream', 'ZipCipherStream')
    ZipEntrySource = _lazy_import(globals(), 'ZipEntrySource', 'aspose.foundation.zip.enums.zipentrysource', 'ZipEntrySource')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')

if typing.TYPE_CHECKING:
    from aspose.foundation.zip.zipentry import ZipEntry


def _to_universal_time(value: datetime.datetime) -> datetime.datetime:
    return value.astimezone(datetime.timezone.utc).replace(tzinfo=None)


def _file_time_utc(filename: str, field: str) -> datetime.datetime:
    if not os.path.exists(filename):
        return datetime.datetime(1601, 1, 1)
    value = getattr(os.stat(filename), field)
    return datetime.datetime.fromtimestamp(value, datetime.timezone.utc).replace(tzinfo=None)


def _file_attributes(path: str) -> int:
    attributes = 0
    if os.path.isdir(path):
        attributes |= 0x10
    if not os.access(path, os.W_OK):
        attributes |= 0x01
    if os.path.basename(path).startswith("."):
        attributes |= 0x02
    if attributes == 0:
        attributes = 0x80
    return attributes


def _to_int16(value: int) -> int:
    return ((value + 0x8000) & 0xFFFF) - 0x8000


def _int32_bytes(value: int) -> list:
    return list((value & 0xFFFFFFFF).to_bytes(4, "little"))


def _int64_bytes(value: int) -> list:
    return list((value & 0xFFFFFFFFFFFFFFFF).to_bytes(8, "little"))


class ZipEntry_partial_part_8:

    @property
    def attributes(self) -> int:
        return self._ZipEntry__external_file_attrs

    @attributes.setter
    def attributes(self, value: int) -> None:
        self._ZipEntry__external_file_attrs = int(value)
        # Since the application is explicitly setting the attributes, overwriting
        # whatever was there, we explicitly set the Version made by field.
        self._ZipEntry__version_made_by = (0 << 8) + 45
        self._ZipEntry__metadata_changed = True

    def copy_meta_data(self, source: "ZipEntry") -> None:
        self._ZipEntry__FileDataPosition = source._ZipEntry__FileDataPosition
        self.compression_method = source.compression_method
        self._CompressedFileDataSize = source._CompressedFileDataSize
        self._UncompressedSize = source._UncompressedSize
        self._BitField = source._BitField
        self._Source = source._Source
        self._LastModified = source._LastModified
        self._ZipEntry__mtime = source._ZipEntry__mtime
        self._ZipEntry__atime = source._ZipEntry__atime
        self._ZipEntry__ctime = source._ZipEntry__ctime
        self._ZipEntry__ntfs_times_are_set = source._ZipEntry__ntfs_times_are_set
        self._ZipEntry__emit_unix_times = source._ZipEntry__emit_unix_times
        self._ZipEntry__emit_ntfs_times = source._ZipEntry__emit_ntfs_times

    @overload
    @staticmethod
    def create(filename: str, nameInArchive: str, /) -> "ZipEntry": ...

    @overload
    @staticmethod
    def create(filename: str, nameInArchive: str, isStream: bool, stream: typing.IO[bytes], /) -> "ZipEntry": ...

    @staticmethod
    def create(filename: str, nameInArchive: str, isStream: bool = ..., stream: typing.IO[bytes] = ..., /) -> "ZipEntry":
        from aspose.foundation.zip.zipentry import ZipEntry

        if isStream is ...:
            isStream = False
        if stream is ...:
            stream = None

        if filename is None or len(filename) == 0:
            raise ZipException("The entry name must be non-null and non-empty.")

        entry = ZipEntry()

        # indicates the attributes are FAT Attributes, and v4.5 of the spec
        entry._ZipEntry__version_made_by = (0 << 8) + 45

        if isStream:
            entry._Source = ZipEntrySource.Stream
            entry._ZipEntry__source_stream = stream

            now = _to_universal_time(get_now())
            entry._ZipEntry__mtime = now
            entry._ZipEntry__atime = now
            entry._ZipEntry__ctime = now
        else:
            entry._Source = ZipEntrySource.FileSystem

            entry._ZipEntry__mtime = _file_time_utc(filename, "st_mtime")
            entry._ZipEntry__ctime = _file_time_utc(filename, "st_ctime")
            entry._ZipEntry__atime = _file_time_utc(filename, "st_atime")

            if os.path.isfile(filename) or os.path.isdir(filename):
                entry._ZipEntry__external_file_attrs = _file_attributes(filename)

            entry._ZipEntry__ntfs_times_are_set = True

        entry._LastModified = entry._ZipEntry__mtime
        entry._LocalFileName = filename if isStream else os.path.abspath(filename)
        entry._ZipEntry__file_name_in_archive = nameInArchive.replace("\\", "/")

        return entry

    @property
    def emit_times_in_unix_format_when_saving(self) -> bool:
        return self._ZipEntry__emit_unix_times

    @emit_times_in_unix_format_when_saving.setter
    def emit_times_in_unix_format_when_saving(self, value: bool) -> None:
        self._ZipEntry__emit_unix_times = value
        self._ZipEntry__metadata_changed = True

    @property
    def emit_times_in_windows_format_when_saving(self) -> bool:
        return self._ZipEntry__emit_ntfs_times

    @emit_times_in_windows_format_when_saving.setter
    def emit_times_in_windows_format_when_saving(self, value: bool) -> None:
        self._ZipEntry__emit_ntfs_times = value
        self._ZipEntry__metadata_changed = True

    @property
    def input_stream(self) -> typing.IO[bytes]:
        return self._ZipEntry__source_stream

    @input_stream.setter
    def input_stream(self, value: typing.IO[bytes]) -> None:
        if self._Source != ZipEntrySource.Stream:
            raise ZipException("You must not set the input stream for this ZipEntry.")

        self._ZipEntry__source_was_jit_provided = True
        self._ZipEntry__source_stream = value

    def set_entry_times(self, created: datetime.datetime, accessed: datetime.datetime, modified: datetime.datetime) -> None:
        self._ZipEntry__ntfs_times_are_set = True
        self._ZipEntry__ctime = _to_universal_time(created)
        self._ZipEntry__atime = _to_universal_time(accessed)
        self._ZipEntry__mtime = _to_universal_time(modified)
        self._LastModified = self._ZipEntry__mtime
        self._ZipEntry__emit_ntfs_times = True
        self._ZipEntry__metadata_changed = True

    def write_file_data(self, s: typing.IO[bytes]) -> None:
        # Read in the data from the input stream (often a file in the filesystem),
        # and write it to the output stream, calculating a CRC on it as we go.
        # We will also deflate and encrypt as necessary.
        try:
            # Some write-only streams may fail on tell; the exception is swallowed.
            self._ZipEntry__FileDataPosition = s.tell()
        except Exception:
            pass

        input_ = None
        input1 = None
        output_counter = None
        try:
            file_length = 0
            # get the original stream:
            if self._Source == ZipEntrySource.Stream:
                self.prep_source_stream()
                input_ = self._ZipEntry__source_stream

                # Try to get the length, no big deal if not available.
                try:
                    file_length = streams.length(self._ZipEntry__source_stream)
                except NotSupportedException:
                    pass
            else:
                file_length = os.path.getsize(self.local_file_name)
                input_ = open(self.local_file_name, "rb")

            # wrap a CRC Calculator Stream around the raw input stream.
            input1 = CrcCalculatorStream(input_)

            # Wrap a counting stream around the raw output stream.
            output_counter = CountingStream(s)

            # Maybe wrap an encrypting stream around that.
            output1 = output_counter
            if self.encryption == EncryptionAlgorithm.PkzipWeak:
                output1 = ZipCipherStream(output_counter, self._zipCrypto, CryptoMode.Encrypt)

            # Maybe wrap a DeflateStream around that.
            output2 = None
            must_close_deflate_stream = False
            if self.compression_method == 0x08 and self._zipfile.compression_level != CompressionLevel.None_:
                o = DeflateStream(output1, CompressionMode.Compress, self._zipfile.compression_level, True)
                if self._zipfile.codec_buffer_size > 0:
                    o.buffer_size = self._zipfile.codec_buffer_size
                o.strategy = self._zipfile.strategy
                must_close_deflate_stream = True
                output2 = o
            else:
                output2 = output1

            # as we emit the file, we maybe deflate, then maybe encrypt, then write the bytes.
            buffer = [0] * self.buffer_size
            n = SharedUtilities.read_with_retry(input1, buffer, 0, len(buffer), self.file_name)
            while n != 0:
                output2.write(buffer, 0, n)
                self.on_write_block(input1.total_bytes_slurped, file_length)
                if self._ZipEntry__io_operation_canceled:
                    break

                n = SharedUtilities.read_with_retry(input1, buffer, 0, len(buffer), self.file_name)

            # by closing the deflate stream, we write the footer bytes, as necessary.
            if must_close_deflate_stream:
                output2.close()

            output1.flush()
            output1.close()

            self._LengthOfTrailer = 0
        finally:
            if self._Source != ZipEntrySource.Stream and input_ is not None:
                input_.close()

        if self._ZipEntry__io_operation_canceled:
            return

        self._UncompressedSize = input1.total_bytes_slurped
        self._CompressedFileDataSize = output_counter.bytes_written
        self._CompressedSize = self._CompressedFileDataSize  # may be adjusted
        self._Crc32 = input1.crc

        if self._Password is not None and self.encryption == EncryptionAlgorithm.PkzipWeak:
            self._CompressedSize += 12  # 12 extra bytes for the encryption header

        eh = self._ZipEntry__entry_header
        eh[8] = self.compression_method & 0x00FF
        eh[9] = (self.compression_method & 0xFF00) >> 8

        # CRC - the correct value now
        crc = self._Crc32
        eh[14] = crc & 0x000000FF
        eh[15] = (crc & 0x0000FF00) >> 8
        eh[16] = (crc & 0x00FF0000) >> 16
        eh[17] = (crc & 0xFF000000) >> 24
        i = 18

        # zip64 housekeeping
        if (self._CompressedSize >= 0xFFFFFFFF or self._UncompressedSize >= 0xFFFFFFFF
                or self._RelativeOffsetOfLocalHeader >= 0xFFFFFFFF):
            self._ZipEntry__entry_requires_zip_64 = NullableBool.True_
        else:
            self._ZipEntry__entry_requires_zip_64 = NullableBool.False_

        # validate the ZIP64 usage
        if self._zipfile._zip64 == Zip64Option.Never and self._ZipEntry__entry_requires_zip_64 == NullableBool.True_:
            raise ZipException(
                "Compressed or Uncompressed size, or offset exceeds the maximum value. Consider setting the Zip64Mode save option.")

        if self._zipfile._zip64 == Zip64Option.Always or self._ZipEntry__entry_requires_zip_64 == NullableBool.True_:
            self._ZipEntry__output_uses_zip_64 = NullableBool.True_
        else:
            self._ZipEntry__output_uses_zip_64 = NullableBool.False_

        # (i==26) filename length (Int16)
        filename_length = _to_int16(eh[26] + eh[27] * 256)
        extra_field_length = _to_int16(eh[28] + eh[29] * 256)

        if self._ZipEntry__output_uses_zip_64 == NullableBool.True_:
            # VersionNeededToExtract - set to 45 to indicate zip64
            eh[4] = 45 & 0x00FF
            eh[5] = 0x00

            # CompressedSize and UncompressedSize - 0xFF
            for _j in range(8):
                eh[i] = 0xFF
                i += 1

            # The extra field that follows the filename is emitted again, with final values.
            i = 30 + filename_length
            eh[i] = 0x01  # zip64
            i += 1
            eh[i] = 0x00
            i += 1

            i += 2  # skip over data size, which is 16+4

            eh[i:i + 8] = _int64_bytes(self._UncompressedSize)
            i += 8
            eh[i:i + 8] = _int64_bytes(self._CompressedSize)
        else:
            # VersionNeededToExtract - reset to 20 since no zip64
            eh[4] = 20 & 0x00FF
            eh[5] = 0x00

            # CompressedSize - the correct value now
            i = 18
            eh[i] = self._CompressedSize & 0x000000FF
            i += 1
            eh[i] = (self._CompressedSize & 0x0000FF00) >> 8
            i += 1
            eh[i] = (self._CompressedSize & 0x00FF0000) >> 16
            i += 1
            eh[i] = (self._CompressedSize & 0xFF000000) >> 24
            i += 1

            # UncompressedSize - the correct value now
            eh[i] = self._UncompressedSize & 0x000000FF
            i += 1
            eh[i] = (self._UncompressedSize & 0x0000FF00) >> 8
            i += 1
            eh[i] = (self._UncompressedSize & 0x00FF0000) >> 16
            i += 1
            eh[i] = (self._UncompressedSize & 0xFF000000) >> 24

            # The HeaderId in the extra field header, is already dummied out.
            if extra_field_length != 0:
                i = 30 + filename_length
                # Determine if the first header is a putative zip64 header by its datasize.
                data_size = _to_int16(eh[i + 2] + eh[i + 3] * 256)
                if data_size == 16:
                    # reset to Header Id to dummy value, effectively dummy-ing out the zip64 metadata
                    eh[i] = 0x99
                    i += 1
                    eh[i] = 0x99

        # Seek only when bit 3 is not set; otherwise write a data descriptor.
        if (self._BitField & 0x0008) != 0x0008:
            # seek in the raw output stream, to the beginning of the header for this entry.
            s.seek(self._RelativeOffsetOfLocalHeader, os.SEEK_SET)

            # write the updated header to the output stream
            streams.write(s, eh, 0, len(eh))

            # adjust the count on the CountingStream as necessary
            s1 = s if isinstance(s, CountingStream) else None
            if s1 is not None:
                s1.adjust(len(eh))

            # seek in the raw output stream, to the end of the file data for this entry
            s.seek(self._CompressedSize, os.SEEK_CUR)
        else:
            descriptor = [0] * (16 + (8 if self._ZipEntry__output_uses_zip_64 == NullableBool.True_ else 0))
            i = 0

            # signature
            descriptor[i:i + 4] = _int32_bytes(ZipEntryDataDescriptorSignature)
            i += 4

            # CRC - the correct value now
            descriptor[i:i + 4] = _int32_bytes(self._Crc32)
            i += 4

            if self._ZipEntry__output_uses_zip_64 == NullableBool.True_:
                # CompressedSize - the correct value now
                descriptor[i:i + 8] = _int64_bytes(self._CompressedSize)
                i += 8

                # UncompressedSize - the correct value now
                descriptor[i:i + 8] = _int64_bytes(self._UncompressedSize)
            else:
                # CompressedSize - (lower 32 bits) the correct value now
                descriptor[i] = self._CompressedSize & 0x000000FF
                i += 1
                descriptor[i] = (self._CompressedSize & 0x0000FF00) >> 8
                i += 1
                descriptor[i] = (self._CompressedSize & 0x00FF0000) >> 16
                i += 1
                descriptor[i] = (self._CompressedSize & 0xFF000000) >> 24
                i += 1

                # UncompressedSize - (lower 32 bits) the correct value now
                descriptor[i] = self._UncompressedSize & 0x000000FF
                i += 1
                descriptor[i] = (self._UncompressedSize & 0x0000FF00) >> 8
                i += 1
                descriptor[i] = (self._UncompressedSize & 0x00FF0000) >> 16
                i += 1
                descriptor[i] = (self._UncompressedSize & 0xFF000000) >> 24

            # finally, write the trailing descriptor to the output stream
            streams.write(s, descriptor, 0, len(descriptor))

            self._LengthOfTrailer += len(descriptor)
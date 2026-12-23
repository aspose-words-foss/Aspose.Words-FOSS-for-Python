from __future__ import annotations
import typing

from aspose.foundation.zip.enums.zipconstants import ZipEntrySignature, ZipDirEntrySignature
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.encoding import streams
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.foundation.zip.countingstream import CountingStream
    from aspose.foundation.common.zip64option import Zip64Option
    from aspose.foundation.zip.enums.zipentrysource import ZipEntrySource
    from aspose.foundation.common.zipexception import ZipException
    from aspose.foundation.zip.crc32 import CRC32
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.zip.enums.encryptionalgorithm import EncryptionAlgorithm
    from aspose.foundation.zip.sharedutilities import SharedUtilities
    from aspose.foundation.common.randomutil import get_random_bytes_array
    from aspose.foundation.zip.zipcrypto import ZipCrypto
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    CountingStream = _lazy_import(globals(), 'CountingStream', 'aspose.foundation.zip.countingstream', 'CountingStream')
    Zip64Option = _lazy_import(globals(), 'Zip64Option', 'aspose.foundation.common.zip64option', 'Zip64Option')
    ZipEntrySource = _lazy_import(globals(), 'ZipEntrySource', 'aspose.foundation.zip.enums.zipentrysource', 'ZipEntrySource')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')
    CRC32 = _lazy_import(globals(), 'CRC32', 'aspose.foundation.zip.crc32', 'CRC32')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    EncryptionAlgorithm = _lazy_import(globals(), 'EncryptionAlgorithm', 'aspose.foundation.zip.enums.encryptionalgorithm', 'EncryptionAlgorithm')
    SharedUtilities = _lazy_import(globals(), 'SharedUtilities', 'aspose.foundation.zip.sharedutilities', 'SharedUtilities')
    get_random_bytes_array = _lazy_import(globals(), 'get_random_bytes_array', 'aspose.foundation.common.randomutil', 'get_random_bytes_array')
    ZipCrypto = _lazy_import(globals(), 'ZipCrypto', 'aspose.foundation.zip.zipcrypto', 'ZipCrypto')


def _put(buf, index, value):
    if index < 0 or index >= len(buf):
        raise IndexOutOfRangeException()
    buf[index] = value & 0xFF
    return index + 1


def _put_int(buf, index, value, width):
    for k in range(width):
        _put(buf, index + k, (value >> (8 * k)) & 0xFF)
    return index + width


def _put_fill(buf, index, value, count):
    for k in range(count):
        _put(buf, index + k, value)
    return index + count


class ZipEntry_partial_part_7:

    @property
    def actual_encoding(self) -> Encoding:
        return self._ZipEntry__actual_encoding

    def figure_crc_32(self) -> int:
        if not self._ZipEntry__crc_calculated:
            if self._Source == ZipEntrySource.Stream:
                self.prep_source_stream()
                input_ = self._ZipEntry__source_stream
            else:
                input_ = open(self.local_file_name, "rb")
            crc32 = CRC32()
            self._Crc32 = crc32.get_crc_32(input_)
            if self._ZipEntry__source_stream is None:
                input_.close()
            self._ZipEntry__crc_calculated = True
        return self._Crc32

    @property
    def is_deflated(self) -> bool:
        return self.compression_method == 0x08

    def write_central_directory_entry(self, s: typing.IO[bytes]) -> None:
        self.cons_and_write_central_directory_entry(s)

    def write_header(self, s: typing.IO[bytes], cycle: int) -> None:
        j = 0

        # remember the offset, within the output stream, of this particular entry header
        counter = s if isinstance(s, CountingStream) else None
        self._RelativeOffsetOfLocalHeader = (
            counter.bytes_written if counter is not None else s.tell()
        )

        buf = [0] * 512

        i = 0
        # signature
        i = _put_int(buf, i, ZipEntrySignature, 4)

        # validate the ZIP64 usage
        if (self._zipfile._zip64 == Zip64Option.Never
                and (self._RelativeOffsetOfLocalHeader & 0xFFFFFFFF) >= 0xFFFFFFFF):
            raise ZipException(
                "Offset within the zip archive exceeds 0xFFFFFFFF. Consider setting the Zip64Mode save option.")

        self._ZipEntry__presume_zip_64 = (
            self._zipfile._zip64 == Zip64Option.Always
            or (self._zipfile._zip64 == Zip64Option.AsNecessary and not s.seekable()))
        version_needed_to_extract = 45 if self._ZipEntry__presume_zip_64 else 20

        # (i==4)
        i = _put_int(buf, i, version_needed_to_extract, 2)

        # get byte array including any encoding
        FileNameBytes = self.get_encoded_file_name_bytes()
        filename_length = len(FileNameBytes)

        # general purpose bitfield
        self._BitField = 1 if self.uses_encryption else 0

        # set the UTF8 bit if necessary
        if self.actual_encoding.code_page == Encoding.UTF8.code_page:
            self._BitField = self._BitField | 0x0800

        # workitem 7924 - don't need this for WinZip compat any longer.
        if not s.seekable():
            self._BitField = self._BitField | 0x0008

        bf2 = self._BitField
        if self.is_directory:
            bf2 &= ~0x08  # unset bit 3

        # Set compression method here.
        self.figure_compression_method_for_writing(cycle)

        # WORDSNET-20169 Set flags to BitField that determine which compression option was used.
        if self.is_deflated:
            bf2 |= self.compression_flags

        # (i==6) general purpose bit flag
        i = _put_int(buf, i, bf2, 2)

        if self._ZipEntry__FileDataPosition == -1:
            self._UncompressedSize = 0
            self._CompressedSize = 0
            self._Crc32 = 0
            self._ZipEntry__crc_calculated = False

        # (i==8) compression method
        i = _put_int(buf, i, self.compression_method, 2)

        # LastMod
        self._TimeBlob = SharedUtilities.date_time_to_packed(self.last_modified)

        # (i==10) time blob
        i = _put_int(buf, i, self._TimeBlob, 4)

        # (i==14) CRC
        i = _put_int(buf, i, self._Crc32, 4)

        if self._ZipEntry__presume_zip_64:
            # (i==18) CompressedSize and UncompressedSize - all 0xFF for now
            i = _put_fill(buf, i, 0xFF, 8)
        else:
            # (i==18) CompressedSize (Int32)
            i = _put_int(buf, i, self._CompressedSize, 4)
            # (i==22) UncompressedSize (Int32)
            i = _put_int(buf, i, self._UncompressedSize, 4)

        # (i==26) filename length (Int16)
        i = _put_int(buf, i, filename_length, 2)

        self._Extra = self.cons_extra_field(False)

        # (i==28) extra field length (short)
        extra_field_length = 0 if self._Extra is None else len(self._Extra)
        i = _put_int(buf, i, extra_field_length, 2)

        # The filename written to the archive.
        j = 0
        while j < len(FileNameBytes) and i + j < len(buf):
            _put(buf, i + j, FileNameBytes[j])
            j += 1
        i += j

        # "Extra field"
        if self._Extra is not None:
            for j in range(len(self._Extra)):
                _put(buf, i + j, self._Extra[j])
            i += len(self._Extra)

        self._LengthOfHeader = i

        # finally, write the header to the stream
        streams.write(s, buf, 0, i)

        # preserve this header data, we'll use it again later.
        self._ZipEntry__entry_header = buf[:i]

    def cons_and_write_central_directory_entry(self, s: typing.IO[bytes]) -> None:
        buf = [0] * 4096
        i = 0

        # signature
        i = _put_int(buf, i, ZipDirEntrySignature, 4)

        # Version Made By
        i = _put_int(buf, i, self._ZipEntry__version_made_by, 2)

        # Version Needed
        version_needed_to_extract = 45 if self._ZipEntry__output_uses_zip_64 == NullableBool.True_ else 20
        i = _put_int(buf, i, version_needed_to_extract, 2)

        bf2 = self._BitField
        if self.is_directory:
            bf2 &= ~0x08  # unset bit 3

        # WORDSNET-20169 Set flags to BitField that determine which compression option was used.
        if self.is_deflated:
            bf2 |= self.compression_flags

        i = _put_int(buf, i, bf2, 2)

        i = _put_int(buf, i, self.compression_method, 2)

        i = _put_int(buf, i, self._TimeBlob, 4)
        i = _put_int(buf, i, self._Crc32, 4)

        j = 0
        if self._ZipEntry__output_uses_zip_64 == NullableBool.True_:
            # CompressedSize (Int32) and UncompressedSize - all 0xFF
            i = _put_fill(buf, i, 0xFF, 8)
        else:
            i = _put_int(buf, i, self._CompressedSize, 4)
            i = _put_int(buf, i, self._UncompressedSize, 4)

        FileNameBytes = self.get_encoded_file_name_bytes()
        filename_length = len(FileNameBytes)
        i = _put_int(buf, i, filename_length, 2)

        # do this again because now we have real data
        self._ZipEntry__presume_zip_64 = self._ZipEntry__output_uses_zip_64 == NullableBool.True_
        self._Extra = self.cons_extra_field(True)

        extra_field_length = 0 if self._Extra is None else len(self._Extra)
        i = _put_int(buf, i, extra_field_length, 2)

        # File (entry) Comment Length
        comment_length = 0 if self._ZipEntry__comment_bytes is None else len(self._ZipEntry__comment_bytes)

        # the size of our buffer defines the max length of the comment we can write
        if comment_length + i > len(buf):
            comment_length = len(buf) - i
        i = _put_int(buf, i, comment_length, 2)

        # Disk number start
        i = _put_int(buf, i, 0, 2)

        # internal file attrs
        i = _put(buf, i, 1 if self._ZipEntry__is_text else 0)
        i = _put(buf, i, 0)

        # external file attrs
        i = _put_int(buf, i, self._ZipEntry__external_file_attrs, 4)

        # relative offset of local header
        if self._ZipEntry__output_uses_zip_64 == NullableBool.True_:
            # Value==true means it used Zip64.
            i = _put_fill(buf, i, 0xFF, 4)
        else:
            i = _put_int(buf, i, self._RelativeOffsetOfLocalHeader, 4)

        # actual filename
        for j in range(filename_length):
            _put(buf, i + j, FileNameBytes[j])
        i += filename_length

        # "Extra field"
        if self._Extra is not None:
            for j in range(extra_field_length):
                _put(buf, i + j, self._Extra[j])
            i += extra_field_length

        # file (entry) comment
        if comment_length != 0:
            j = 0
            while j < comment_length and i + j < len(buf):
                _put(buf, i + j, self._ZipEntry__comment_bytes[j])
                j += 1
            i += j

        streams.write(s, buf, 0, i)

    def write_security_metadata(self, outstream: typing.IO[bytes]) -> None:
        if self._Password is None:
            return
        if self.encryption == EncryptionAlgorithm.PkzipWeak:
            # If PKZip (weak) encryption is in use, then the encrypted entry data
            # is preceded by 12-byte "encryption header" for the entry.

            self._zipCrypto = ZipCrypto.for_write(self._Password)

            # generate the random 12-byte header:
            encryption_header = get_random_bytes_array(12)

            # workitem 8271
            if (self._BitField & 0x0008) == 0x0008:
                # bit 3 is set: the high-order byte of the lastmodified time is used
                self._TimeBlob = SharedUtilities.date_time_to_packed(self.last_modified)
                encryption_header[11] = (self._TimeBlob >> 8) & 0xff
            else:
                # the CRC value is required before encryption of the file data begins
                self.figure_crc_32()
                encryption_header[11] = (self._Crc32 >> 24) & 0xff

            # Encrypt the random header, INCLUDING the final byte.
            cipher_text = self._zipCrypto.encrypt_message(encryption_header, len(encryption_header))

            # Write the ciphered bonafide encryption header.
            streams.write(outstream, cipher_text, 0, len(cipher_text))
            self._LengthOfHeader += len(cipher_text)
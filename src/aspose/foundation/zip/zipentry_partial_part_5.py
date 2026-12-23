from __future__ import annotations

import os

from aspose.foundation.zip.enums.zipconstants import EndOfCentralDirectorySignature, Zip64EndOfCentralDirectoryRecordSignature, ZipEntryDataDescriptorSignature, ZipEntrySignature
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.badreadexception import BadReadException
    from dotnet.encoding import Encoding
    from dotnet.encoding import streams
    from aspose.foundation.zip.enums.encryptionalgorithm import EncryptionAlgorithm
    from aspose.foundation.zip.sharedutilities import SharedUtilities
    from aspose.foundation.zip.enums.zipentrysource import ZipEntrySource
    from aspose.foundation.zip.enums.zipentrytimestamp import ZipEntryTimestamp
else:
    BadReadException = _lazy_import(globals(), 'BadReadException', 'aspose.foundation.zip.badreadexception', 'BadReadException')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    EncryptionAlgorithm = _lazy_import(globals(), 'EncryptionAlgorithm', 'aspose.foundation.zip.enums.encryptionalgorithm', 'EncryptionAlgorithm')
    SharedUtilities = _lazy_import(globals(), 'SharedUtilities', 'aspose.foundation.zip.sharedutilities', 'SharedUtilities')
    ZipEntrySource = _lazy_import(globals(), 'ZipEntrySource', 'aspose.foundation.zip.enums.zipentrysource', 'ZipEntrySource')
    ZipEntryTimestamp = _lazy_import(globals(), 'ZipEntryTimestamp', 'aspose.foundation.zip.enums.zipentrytimestamp', 'ZipEntryTimestamp')


def _le(block, i, n):
    v = 0
    for k in range(n):
        v |= block[i + k] << (8 * k)
    return v


def _s16(x):
    return ((x + 0x8000) & 0xFFFF) - 0x8000


def _s32(x):
    return ((x + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _u32(x):
    return x & 0xFFFFFFFF


def _int64_le(block, i):
    return int.from_bytes(bytes(block[i:i + 8]), "little", signed=True)


class ZipEntry_partial_part_5:

    @property
    def is_text(self) -> bool:
        return self._ZipEntry__is_text

    @is_text.setter
    def is_text(self, value: bool) -> None:
        self._ZipEntry__is_text = value

    @staticmethod
    def name_in_archive(filename: str, directoryPathInArchive: str) -> str:
        if directoryPathInArchive is None:
            result = filename
        else:
            if len(directoryPathInArchive) == 0:
                result = os.path.basename(filename)
            else:
                # explicitly specify a pathname for this file
                result = os.path.join(directoryPathInArchive, os.path.basename(filename))
        result = SharedUtilities.trim_volume_and_swap_slashes(result)
        result = SharedUtilities.normalize_fwd_slash_path(result)

        while result.startswith("/"):
            result = result[1:]

        return result

    @staticmethod
    def read(zf: ZipFile, first: bool) -> ZipEntry:
        from aspose.foundation.zip.zipentry import ZipEntry

        s = zf.read_stream

        defaultEncoding = zf.provisional_alternate_encoding
        entry = ZipEntry()
        entry._Source = ZipEntrySource.ZipFile
        entry._zipfile = zf
        entry._archiveStream = s
        zf.on_read_entry(True, None)

        if first:
            ZipEntry.handle_pk_00_prefix(s)

        # Read entry header, including any encryption header
        if not ZipEntry.read_header(entry, defaultEncoding):
            return None

        # Store the position in the stream for this entry
        # change for workitem 8098
        entry._ZipEntry__FileDataPosition = entry._zipfile.relative_offset

        # seek past the data without reading it. We will read on Extract()
        s.seek(entry._CompressedFileDataSize + entry._LengthOfTrailer, os.SEEK_CUR)

        # ReadHeader moves the file pointer to the end of the entry header,
        # as well as any encryption header.

        # workitem 5306
        ZipEntry.handle_unexpected_data_descriptor(entry)

        zf.on_read_bytes(entry)
        zf.on_read_entry(False, entry)

        return entry

    @staticmethod
    def read_dir_entry(zf: ZipFile) -> ZipEntry:
        from aspose.foundation.zip.zipentry import ZipEntry

        s = zf.read_stream
        expectedEncoding = zf.provisional_alternate_encoding

        signature = SharedUtilities.read_signature(s)
        # return null if this is not a local file header signature
        if ZipEntry.is_not_valid_zip_dir_entry_sig(signature):
            s.seek(-4, os.SEEK_CUR)

            # Getting "not a ZipDirEntry signature" here is not always wrong or an
            # error.  This can happen when walking through a zipfile.
            if (signature != EndOfCentralDirectorySignature
                    and signature != Zip64EndOfCentralDirectoryRecordSignature
                    and signature != ZipEntrySignature):
                raise BadReadException(
                    "  ZipEntry::ReadDirEntry(): Bad signature (0x"
                    + format(signature & 0xFFFFFFFF, "08X")
                    + ") at position 0x"
                    + format(s.tell(), "08X")
                )
            return None

        bytesRead = 42 + 4
        block = [0] * 42
        n = streams.read(s, block, 0, len(block))
        if n != len(block):
            return None

        i = 0
        zde = ZipEntry()
        zde._Source = ZipEntrySource.ZipFile
        zde._archiveStream = s
        zde._zipfile = zf

        zde._ZipEntry__version_made_by = _s16(_le(block, i, 2))
        i += 2
        zde._VersionNeeded = _s16(_le(block, i, 2))
        i += 2
        zde._BitField = _s16(_le(block, i, 2))
        i += 2
        zde._CompressionMethod = _s16(_le(block, i, 2))
        i += 2
        zde._TimeBlob = _s32(_le(block, i, 4))
        i += 4
        zde._LastModified = SharedUtilities.packed_to_date_time(zde._TimeBlob)
        zde._ZipEntry__timestamp |= ZipEntryTimestamp.DOS

        zde._Crc32 = _s32(_le(block, i, 4))
        i += 4
        zde._CompressedSize = _u32(_le(block, i, 4))
        i += 4
        zde._UncompressedSize = _u32(_le(block, i, 4))
        i += 4

        zde._ZipEntry__filename_length = _s16(_le(block, i, 2))
        i += 2
        zde._ZipEntry__extra_field_length = _s16(_le(block, i, 2))
        i += 2
        zde._ZipEntry__comment_length = _s16(_le(block, i, 2))
        i += 2
        i += 2

        zde._ZipEntry__internal_file_attrs = _s16(_le(block, i, 2))
        i += 2
        zde._ZipEntry__external_file_attrs = _s32(_le(block, i, 4))
        i += 4

        zde._RelativeOffsetOfLocalHeader = _u32(_le(block, i, 4))
        i += 4

        # workitem 7801
        zde.is_text = ((zde._ZipEntry__internal_file_attrs & 0x01) == 0x01)

        block = [0] * zde._ZipEntry__filename_length
        n = streams.read(s, block, 0, len(block))
        bytesRead += n
        if (zde._BitField & 0x0800) == 0x0800:
            # UTF-8 is in use
            zde._LocalFileName = SharedUtilities.utf_8_string_from_buffer(block)
        else:
            zde._LocalFileName = SharedUtilities.string_from_buffer(block, expectedEncoding)

        zde._ZipEntry__file_name_in_archive = zde._LocalFileName

        if zde.attributes_indicate_directory:
            zde.mark_as_directory()  # may append a slash to filename if nec.

        # workitem 6898
        if zde._LocalFileName.endswith("/"):
            zde.mark_as_directory()

        zde._CompressedFileDataSize = zde._CompressedSize
        if (zde._BitField & 0x01) == 0x01:
            zde._Encryption = EncryptionAlgorithm.PkzipWeak  # may change after processing the Extra field
            zde._ZipEntry__source_is_encrypted = True

        if zde._ZipEntry__extra_field_length > 0:
            zde._ZipEntry__input_uses_zip_64 = (
                zde._CompressedSize == 0xFFFFFFFF
                or zde._UncompressedSize == 0xFFFFFFFF
                or zde._RelativeOffsetOfLocalHeader == 0xFFFFFFFF
            )

            zde.process_extra_field(zde._ZipEntry__extra_field_length)
            zde._CompressedFileDataSize = zde._CompressedSize

        # we've processed the extra field, so we know the encryption method is set now.
        if zde._Encryption == EncryptionAlgorithm.PkzipWeak:
            # the "encryption header" of 12 bytes precedes the file data
            zde._CompressedFileDataSize -= 12

        # tally the trailing descriptor
        if (zde._BitField & 0x0008) == 0x0008:
            # sig, CRC, Comp and Uncomp sizes
            if zde._ZipEntry__input_uses_zip_64:
                zde._LengthOfTrailer += 24
            else:
                zde._LengthOfTrailer += 16

        if zde._ZipEntry__comment_length > 0:
            block = [0] * zde._ZipEntry__comment_length
            n = streams.read(s, block, 0, len(block))
            if n != len(block):
                return None

            if (zde._BitField & 0x0800) == 0x0800:
                # UTF-8 is in use
                zde._Comment = SharedUtilities.utf_8_string_from_buffer(block)
            else:
                zde._Comment = SharedUtilities.string_from_buffer(block, expectedEncoding)

        return zde

    @staticmethod
    def read_header(ze: ZipEntry, defaultEncoding: Encoding) -> bool:
        from aspose.foundation.zip.zipentry import ZipEntry

        bytesRead = 0

        # change for workitem 8098
        ze._RelativeOffsetOfLocalHeader = ze._zipfile.relative_offset

        signature = SharedUtilities.read_signature(ze.archive_stream)
        bytesRead += 4

        # Return false if this is not a local file header signature.
        if ZipEntry.is_not_valid_sig(signature):
            # Getting "not a ZipEntry signature" is not always wrong or an error.
            # Anything else is a surprise.

            ze.archive_stream.seek(-4, os.SEEK_CUR)  # unread the signature
            if (ZipEntry.is_not_valid_zip_dir_entry_sig(signature)
                    and signature != EndOfCentralDirectorySignature):
                raise BadReadException(
                    "  ZipEntry::ReadHeader(): Bad signature (0x"
                    + format(signature & 0xFFFFFFFF, "08X")
                    + ") at position  0x"
                    + format(ze.archive_stream.tell(), "08X")
                )
            return False

        block = [0] * 26
        n = streams.read(ze.archive_stream, block, 0, len(block))
        if n != len(block):
            return False
        bytesRead += n

        i = 0
        ze._VersionNeeded = _s16(_le(block, i, 2))
        i += 2
        ze._BitField = _s16(_le(block, i, 2))
        i += 2
        ze._CompressionMethod = _s16(_le(block, i, 2))
        i += 2
        ze._TimeBlob = _s32(_le(block, i, 4))
        i += 4
        # transform the time data into something usable (a DateTime)
        ze._LastModified = SharedUtilities.packed_to_date_time(ze._TimeBlob)
        ze._ZipEntry__timestamp |= ZipEntryTimestamp.DOS

        # NB: if ze._BitField & 0x0008 is not set, then the Compressed, uncompressed and
        # CRC values are not true values; the true values will follow the entry data.
        ze._Crc32 = _s32(_le(block, i, 4))
        i += 4
        ze._CompressedSize = _u32(_le(block, i, 4))
        i += 4
        ze._UncompressedSize = _u32(_le(block, i, 4))
        i += 4

        if _u32(ze._CompressedSize) == 0xFFFFFFFF or _u32(ze._UncompressedSize) == 0xFFFFFFFF:
            ze._ZipEntry__input_uses_zip_64 = True

        filenameLength = _s16(_le(block, i, 2))
        i += 2
        extraFieldLength = _s16(_le(block, i, 2))
        i += 2

        block = [0] * filenameLength
        n = streams.read(ze.archive_stream, block, 0, len(block))
        bytesRead += n

        # if the UTF8 bit is set for this entry, override the encoding the application requested.
        ze._ZipEntry__actual_encoding = (
            Encoding.UTF8 if (ze._BitField & 0x0800) == 0x0800 else defaultEncoding
        )

        # need to use this form of GetString() for .NET CF
        ze._ZipEntry__file_name_in_archive = ze._ZipEntry__actual_encoding.get_string(block, 0, len(block))

        # when creating an entry by reading, the LocalFileName is the same as the FileNameInArchive
        ze._LocalFileName = ze._ZipEntry__file_name_in_archive

        # workitem 6898
        if ze._LocalFileName.endswith("/"):
            ze.mark_as_directory()

        bytesRead += ze.process_extra_field(extraFieldLength)

        ze._LengthOfTrailer = 0

        # workitem 6607 - don't read for directories
        # actually get the compressed size and CRC if necessary
        if (not ze._LocalFileName.endswith("/")) and (ze._BitField & 0x0008) == 0x0008:
            # This descriptor exists only if bit 3 of the general
            # purpose bit flag is set (see below).  It is byte aligned
            # and immediately follows the last byte of compressed data,
            # as well as any encryption trailer, as with AES.

            # workitem 8098: ok (restore)
            posn = ze.archive_stream.tell()

            # Here, we're going to loop until we find a ZipEntryDataDescriptorSignature and
            # a consistent data record after that.   To be consistent, the data record must
            # indicate the length of the entry data.
            wantMore = True
            SizeOfDataRead = 0
            tries = 0
            while wantMore:
                tries += 1
                # We call the FindSignature shared routine to find the specified signature
                # in the already-opened zip archive, starting from the current cursor
                # position in that filestream.
                ze._zipfile.on_read_bytes(ze)

                d = SharedUtilities.find_signature(ze.archive_stream, ZipEntryDataDescriptorSignature)
                if d == -1:
                    return False

                # total size of data read (through all loops of this).
                SizeOfDataRead += d

                if ze._ZipEntry__input_uses_zip_64:
                    # read 1x 4-byte (CRC) and 2x 8-bytes (Compressed Size, Uncompressed Size)
                    block = [0] * 20
                    n = streams.read(ze.archive_stream, block, 0, len(block))
                    if n != 20:
                        return False

                    # do not increment bytesRead - it is for entry header only.
                    i = 0
                    ze._Crc32 = _s32(_le(block, i, 4))
                    i += 4
                    ze._CompressedSize = _int64_le(block, i)
                    i += 8
                    ze._UncompressedSize = _int64_le(block, i)

                    ze._LengthOfTrailer += 24  # bytes including sig, CRC, Comp and Uncomp sizes
                else:
                    # read 3x 4-byte fields (CRC, Compressed Size, Uncompressed Size)
                    block = [0] * 12
                    n = streams.read(ze.archive_stream, block, 0, len(block))
                    if n != 12:
                        return False

                    # do not increment bytesRead - it is for entry header only.
                    i = 0
                    ze._Crc32 = _s32(_le(block, i, 4))
                    i += 4
                    ze._CompressedSize = _u32(_le(block, i, 4))
                    i += 4
                    ze._UncompressedSize = _u32(_le(block, i, 4))

                    ze._LengthOfTrailer += 16  # bytes including sig, CRC, Comp and Uncomp sizes

                wantMore = (SizeOfDataRead != ze._CompressedSize)

                if wantMore:
                    # Seek back to un-read the last 12 bytes  - maybe THEY contain
                    # the ZipEntryDataDescriptorSignature.
                    ze.archive_stream.seek(-12, os.SEEK_CUR)

                    # Adjust the size to account for the false signature read in
                    # FindSignature().
                    SizeOfDataRead += 4

            # seek back to previous position, to prepare to read file data
            # workitem 8098: ok (restore)
            ze.archive_stream.seek(posn, os.SEEK_SET)

        ze._CompressedFileDataSize = ze._CompressedSize

        # bit 0 set indicates that some kind of encryption is in use
        if (ze._BitField & 0x01) == 0x01:
            # read in the header data for "weak" encryption
            ze._WeakEncryptionHeader = [0] * 12
            bytesRead += ZipEntry.read_weak_encryption_header(ze._archiveStream, ze._WeakEncryptionHeader)
            # decrease the filedata size by 12 bytes
            ze._CompressedFileDataSize -= 12

        # Remember the size of the blob for this entry.
        # We also have the starting position in the stream for this entry.
        ze._LengthOfHeader = bytesRead
        ze._ZipEntry__total_entry_size = ze._LengthOfHeader + ze._CompressedFileDataSize + ze._LengthOfTrailer

        # We've read in the regular entry header, the extra field, and any encryption
        # header.  The pointer in the file is now at the start of the filedata.

        return True
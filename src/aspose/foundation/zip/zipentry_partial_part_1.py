"""Part 1 of ZipEntry: a mixin that ZipEntry inherits, holding these members."""
from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.zip.enums.encryptionalgorithm import EncryptionAlgorithm
    from aspose.foundation.common.nullableint64 import NullableInt64
    from aspose.foundation.zip.enums.zipentrysource import ZipEntrySource
    from aspose.foundation.common.zipexception import ZipException
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    EncryptionAlgorithm = _lazy_import(globals(), 'EncryptionAlgorithm', 'aspose.foundation.zip.enums.encryptionalgorithm', 'EncryptionAlgorithm')
    NullableInt64 = _lazy_import(globals(), 'NullableInt64', 'aspose.foundation.common.nullableint64', 'NullableInt64')
    ZipEntrySource = _lazy_import(globals(), 'ZipEntrySource', 'aspose.foundation.zip.enums.zipentrysource', 'ZipEntrySource')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')


class ZipEntry_partial_part_1:
    @property
    def compressed_size(self) -> int:
        return self._CompressedSize

    @property
    def compression_method(self) -> int:
        return self._CompressionMethod

    @compression_method.setter
    def compression_method(self, value: int) -> None:
        if value == self._CompressionMethod:
            return  # nothing to do.
        if value != 0x00 and value != 0x08:
            raise InvalidOperationException("Unsupported compression method. Specify 8 or 0.")
        # If the source is a zip archive and there was encryption on the
        # entry, changing the compression method is not supported.
        if self._Source == ZipEntrySource.ZipFile and self._ZipEntry__source_is_encrypted:
            raise InvalidOperationException(
                "Cannot change compression method on encrypted entries read from archives.")
        self._CompressionMethod = value
        self._ZipEntry__force_no_compression = self._CompressionMethod == 0x0
        self._ZipEntry__restream_required_on_save = True

    @property
    def compression_ratio(self) -> float:
        if self.uncompressed_size == 0:
            return 0.0
        return 100 * (1.0 - (1.0 * self.compressed_size) / (1.0 * self.uncompressed_size))

    @property
    def encryption(self) -> EncryptionAlgorithm:
        return self._Encryption

    @encryption.setter
    def encryption(self, value: EncryptionAlgorithm) -> None:
        if value == self._Encryption:
            return
        if value == EncryptionAlgorithm.Unsupported:
            raise InvalidOperationException("You may not set Encryption to that value.")
        # If the source is a zip archive and there was encryption on the
        # entry, this will not work.
        if self._Source == ZipEntrySource.ZipFile and self._ZipEntry__source_is_encrypted:
            raise InvalidOperationException(
                "You cannot change the encryption method on encrypted entries read from archives.")
        self._Encryption = value
        self._ZipEntry__restream_required_on_save = True

    @property
    def file_name(self) -> str:
        return self._ZipEntry__file_name_in_archive

    @file_name.setter
    def file_name(self, value: str) -> None:
        # rename the entry!
        if value is None or len(value) == 0:
            raise ZipException("The FileName must be non empty and non-null.")
        from aspose.foundation.zip.zipentry import ZipEntry
        filename = ZipEntry.name_in_archive(value, None)
        # workitem 8180
        if self._ZipEntry__file_name_in_archive == filename:
            return  # nothing to do
        # workitem 8047 - renaming to a name that already exists
        if filename in self._zipfile.entry_file_names:
            message = "Cannot rename {0} to {1}; an entry by that name already exists in the archive."
            raise ZipException(message.format(self._ZipEntry__file_name_in_archive, filename))
        self._ZipEntry__file_name_in_archive = filename
        self._zipfile.notify_entry_changed()
        self._ZipEntry__metadata_changed = True

    @property
    def force_no_compression(self) -> bool:
        return self._ZipEntry__force_no_compression

    @force_no_compression.setter
    def force_no_compression(self, value: bool) -> None:
        if value == self._ZipEntry__force_no_compression:
            return  # nothing to do.
        self._ZipEntry__force_no_compression = value
        if self._ZipEntry__force_no_compression:
            self.compression_method = 0x0

    @property
    def length_of_crypto_header_bytes(self) -> int:
        if (self._BitField & 0x01) != 0x01:
            return 0
        if self.encryption == EncryptionAlgorithm.PkzipWeak:
            return 12
        raise ZipException("internal error")

    def mark_as_directory(self) -> None:
        self._ZipEntry__is_directory = True
        # workitem 6279
        if not self._ZipEntry__file_name_in_archive.endswith("/"):
            self._ZipEntry__file_name_in_archive += "/"

    @property
    def password(self) -> str:
        # Write-only in C#: no C# code reads it, so the getter returns the stored value.
        return self._Password

    @password.setter
    def password(self, value: str) -> None:
        self._Password = value
        if self._Password is None:
            self._Encryption = EncryptionAlgorithm.None_
        else:
            # A non-null password on an entry read from an archive that was not
            # encrypted: the entry must be re-streamed in order to encrypt it.
            if self._Source == ZipEntrySource.ZipFile and not self._ZipEntry__source_is_encrypted:
                self._ZipEntry__restream_required_on_save = True
            if self.encryption == EncryptionAlgorithm.None_:
                self._Encryption = EncryptionAlgorithm.PkzipWeak

    def prep_source_stream(self) -> None:
        if self._ZipEntry__source_stream is None:
            name = self.file_name
            raise ZipException(
                "The input stream is null for entry '{0}'.".format('' if name is None else name))
        if self._ZipEntry__source_stream_original_position.has_value:
            # this will happen the 2nd cycle through, if the stream is seekable
            self._ZipEntry__source_stream.seek(self._ZipEntry__source_stream_original_position.value)
        elif self._ZipEntry__source_stream.seekable():
            # this will happen the first cycle through, if seekable
            self._ZipEntry__source_stream_original_position = NullableInt64(
                self._ZipEntry__source_stream.tell())
        elif self.encryption == EncryptionAlgorithm.PkzipWeak:
            raise ZipException("It is not possible to use PKZIP encryption on a non-seekable stream")

    def process_extra_field_pkware_strong_encryption(self, Buffer: list[int], j: int) -> int:
        # Skips the Format field and reads the 2-byte AlgID; the algorithm is not supported.
        j += 2
        if not (0 <= j and j + 1 < len(Buffer)):
            raise IndexOutOfRangeException()
        self._ZipEntry__unsupported_algorithm_id = (Buffer[j] + Buffer[j + 1] * 256) & 0xFFFF
        j += 2
        self._Encryption = EncryptionAlgorithm.Unsupported
        # DotNetZip doesn't support this algorithm, but we don't need to throw here:
        # we might just be reading the archive. We'll need to throw if Extract() is called.
        return j

    @property
    def provisional_alternate_encoding(self) -> Encoding:
        return self._ZipEntry__provisional_alternate_encoding

    @provisional_alternate_encoding.setter
    def provisional_alternate_encoding(self, value: Encoding) -> None:
        self._ZipEntry__provisional_alternate_encoding = value

    def to_string(self) -> str:
        name = self.file_name
        return "ZipEntry/{0}".format('' if name is None else name)

    def __str__(self) -> str:
        return self.to_string()

    @property
    def uncompressed_size(self) -> int:
        return self._UncompressedSize

    @property
    def use_unicode_as_necessary(self) -> bool:
        return self._ZipEntry__provisional_alternate_encoding is Encoding.get_encoding("UTF-8")

    @use_unicode_as_necessary.setter
    def use_unicode_as_necessary(self, value: bool) -> None:
        from aspose.foundation.zip.zipfile import ZipFile
        self._ZipEntry__provisional_alternate_encoding = (
            Encoding.get_encoding("UTF-8") if value else ZipFile.DefaultEncoding)
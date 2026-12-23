from __future__ import annotations
import io
import os
import typing
from typing import overload

from aspose.foundation import _fast_paths
from aspose.foundation import _fast_io
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.common.zipexception import ZipException
    from aspose.foundation.zip.badcrcexception import BadCrcException
    from aspose.foundation.zip.badpasswordexception import BadPasswordException
    from aspose.foundation.zip.badreadexception import BadReadException
    from aspose.foundation.zip.badstateexception import BadStateException
    from aspose.foundation.zip.compressionmode import CompressionMode
    from aspose.foundation.zip.crccalculatorstream import CrcCalculatorStream
    from aspose.foundation.zip.cryptomode import CryptoMode
    from aspose.foundation.zip.deflatestream import DeflateStream
    from aspose.foundation.zip.enums.encryptionalgorithm import EncryptionAlgorithm
    from aspose.foundation.zip.enums.extractexistingfileaction import ExtractExistingFileAction
    from aspose.foundation.zip.zipcipherstream import ZipCipherStream
    from aspose.foundation.zip.zipcrypto import ZipCrypto
    from aspose.foundation.zip.enums.zipentrysource import ZipEntrySource
else:
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')
    BadCrcException = _lazy_import(globals(), 'BadCrcException', 'aspose.foundation.zip.badcrcexception', 'BadCrcException')
    BadPasswordException = _lazy_import(globals(), 'BadPasswordException', 'aspose.foundation.zip.badpasswordexception', 'BadPasswordException')
    BadReadException = _lazy_import(globals(), 'BadReadException', 'aspose.foundation.zip.badreadexception', 'BadReadException')
    BadStateException = _lazy_import(globals(), 'BadStateException', 'aspose.foundation.zip.badstateexception', 'BadStateException')
    CompressionMode = _lazy_import(globals(), 'CompressionMode', 'aspose.foundation.zip.compressionmode', 'CompressionMode')
    CrcCalculatorStream = _lazy_import(globals(), 'CrcCalculatorStream', 'aspose.foundation.zip.crccalculatorstream', 'CrcCalculatorStream')
    CryptoMode = _lazy_import(globals(), 'CryptoMode', 'aspose.foundation.zip.cryptomode', 'CryptoMode')
    DeflateStream = _lazy_import(globals(), 'DeflateStream', 'aspose.foundation.zip.deflatestream', 'DeflateStream')
    EncryptionAlgorithm = _lazy_import(globals(), 'EncryptionAlgorithm', 'aspose.foundation.zip.enums.encryptionalgorithm', 'EncryptionAlgorithm')
    ExtractExistingFileAction = _lazy_import(globals(), 'ExtractExistingFileAction', 'aspose.foundation.zip.enums.extractexistingfileaction', 'ExtractExistingFileAction')
    ZipCipherStream = _lazy_import(globals(), 'ZipCipherStream', 'aspose.foundation.zip.zipcipherstream', 'ZipCipherStream')
    ZipCrypto = _lazy_import(globals(), 'ZipCrypto', 'aspose.foundation.zip.zipcrypto', 'ZipCrypto')
    ZipEntrySource = _lazy_import(globals(), 'ZipEntrySource', 'aspose.foundation.zip.enums.zipentrysource', 'ZipEntrySource')


class ZipEntry_partial_part_3:

    @property
    def buffer_size(self) -> int:
        return self._zipfile.buffer_size

    def get_compressed_bytes(self) -> list[int]:
        if _fast_paths.ENABLED:
            result = _fast_io.get_compressed_bytes(self)
            if result is not _fast_paths.DECLINED:
                return result
        return self._get_compressed_bytes_port()

    def _get_compressed_bytes_port(self) -> list[int]:
        input_ = self.archive_stream

        self._zipfile.seek_from_origin(self.file_data_position)

        input2 = input_
        if self.encryption == EncryptionAlgorithm.PkzipWeak:
            input2 = ZipCipherStream(input_, self._zipCrypto, CryptoMode.Decrypt)

        compressed_data = [0] * self._CompressedFileDataSize
        buffer_size = len(compressed_data)
        buffer_offset = 0
        while buffer_size > buffer_offset:
            bytes_read = streams.read(input2, compressed_data, buffer_offset, buffer_size - buffer_offset)

            # Check that the data has been read - necessary to detect corrupted zip files.
            self.check_read(bytes_read)

            buffer_offset += bytes_read

        return compressed_data

    def get_output_file(self, basedir: str, f: str) -> str:
        if self._zipfile.flatten_folders_on_extract:
            return os.path.join(basedir, os.path.basename(f) if '/' in f else f)

        return os.path.join(basedir, f)

    def internal_extract(self, baseDir: str, outstream: typing.IO[bytes], password: str) -> None:
        # workitem 7958
        if self._zipfile is None:
            raise BadStateException("This ZipEntry is an orphan.")

        self._zipfile.reset()
        if self._Source != ZipEntrySource.ZipFile:
            raise BadStateException("You must call ZipFile.Save before calling any Extract method.")

        self.on_before_extract(baseDir)
        self._ZipEntry__io_operation_canceled = False
        target_file = None
        output = None
        file_exists_before_extraction = False
        check_later_for_reset_dir_times = False
        try:
            self.validate_compression()
            self.validate_encryption()

            # When our stream is a FileStream, this means we need to extract entry to a file.
            # Only a stream over a real file (one with a file name) is a FileStream;
            # MemoryStream, io.BytesIO and other in-memory streams are not.
            fs = outstream if (isinstance(outstream, io.IOBase)
                               and isinstance(getattr(outstream, "name", None), str)) else None
            extract_to_file = (fs is not None) and (not self.is_directory)

            if extract_to_file:
                target_file = fs.name
            else:
                ok, target_file = self.validate_output(baseDir, outstream)
                if ok:
                    if self._zipfile.verbose:
                        self._zipfile.status_message_text_writer.write_line(
                            f"extract dir {target_file}...")
                    # if true, then the entry was a directory and has been created.
                    # We need to fire the Extract Event.
                    self.on_after_extract(baseDir)
                    return

            # if no password explicitly specified, use the password on the entry itself,
            # or on the zipfile itself.
            if password is not None:
                p = password
            elif self._Password is not None:
                p = self._Password
            else:
                p = self._zipfile._Password
            if self.uses_encryption:
                if p is None:
                    raise BadPasswordException()
                self.setup_crypto(p)

            # set up the output stream
            if target_file is not None:
                if self._zipfile.verbose:
                    self._zipfile.status_message_text_writer.write_line(
                        f"extract file {target_file}...")
                # ensure the target path exists
                target_dir = os.path.dirname(target_file)
                if not os.path.isdir(target_dir):
                    # we create the directory here, but we do not set the
                    # create/modified/accessed times on it because it is being
                    # created implicitly, not explcitly. There's no entry in the
                    # zip archive for the directory.
                    os.makedirs(target_dir, exist_ok=True)
                else:
                    check_later_for_reset_dir_times = self._zipfile._inExtractAll  # workitem 8264

                if extract_to_file:
                    # FileStream is aleady created and opened, just use it.
                    output = fs
                else:
                    rc = -1

                    # Take care of the behavior when extraction would overwrite an existing file
                    if os.path.isfile(target_file):
                        file_exists_before_extraction = True
                        rc = self.check_extract_existing_file(baseDir, target_file)

                    if rc == 1 or rc == 2:
                        return

                    output = open(target_file, 'xb')
            else:
                if self._zipfile.verbose:
                    self._zipfile.status_message_text_writer.write_line(
                        f"extract entry {self.file_name} to stream...")
                output = outstream

            if self._ZipEntry__io_operation_canceled:
                return

            actual_crc32 = self.extract_one(output)

            if self._ZipEntry__io_operation_canceled:
                return

            if actual_crc32 != self._Crc32:
                raise BadCrcException(
                    "CRC error: the file being extracted appears to be corrupted. "
                    + f"Expected 0x{(self._Crc32 & 0xFFFFFFFF):08X}, "
                    + f"Actual 0x{(actual_crc32 & 0xFFFFFFFF):08X}")

            if (target_file is not None) and (not extract_to_file):
                output.close()
                output = None

                self.set_times(target_file, True)

                # workitem 8264
                # This is sort of a hack.  What I do here is set the time on the parent
                # directory, every time a file is extracted into it.  If there is a
                # directory with 1000 files, then I set the time on the dir, 1000
                # times. This allows the directory to have times that reflect the
                # actual time on the entry in the zip archive.

                # String.Contains is not available on .NET CF 2.0
                if check_later_for_reset_dir_times and ('/' in self.file_name):
                    dirname = os.path.dirname(self.file_name)
                    if self._zipfile[dirname] is None:
                        self.set_times(os.path.dirname(target_file), False)

                # workitem 7071
                # We can only apply attributes if they are relevant to the NTFS OS.
                # Must do this LAST because it may involve a ReadOnly bit, which would prevent
                # us from setting the time, etc.
                # workitem 7926 - version made by OS can be zero (FAT) or 10 (NTFS)
                version_made_by = self._ZipEntry__version_made_by
                if (version_made_by & 0xFF00) == 0x0a00 or (version_made_by & 0xFF00) == 0x0000:
                    attrs = self._ZipEntry__external_file_attrs
                    os.chmod(target_file, 0o444 if (attrs & 0x1) else 0o666)

            self.on_after_extract(baseDir)
        except Exception as ex1:
            self._ZipEntry__io_operation_canceled = True
            if isinstance(ex1, ZipException):
                raise

            # wrap the original exception and throw
            raise ZipException("Cannot extract", ex1)
        finally:
            if self._ZipEntry__io_operation_canceled and (target_file is not None):
                if output is not None:
                    output.close()
                # An exception has occurred.
                # If the file exists, check to see if it existed before we tried extracting.
                # If it did not, or if we were overwriting the file, attempt to remove the target file.
                if os.path.isfile(target_file) and (
                        (not file_exists_before_extraction)
                        or (self.extract_existing_file == ExtractExistingFileAction.OverwriteSilently)):
                    os.remove(target_file)

    def internal_open_reader(self, password: str) -> CrcCalculatorStream:
        self.validate_compression()
        self.validate_encryption()
        self.setup_crypto(password)

        # workitem 7958
        if self._Source != ZipEntrySource.ZipFile:
            raise BadStateException("You must call ZipFile.Save before calling OpenReader.")

        input_ = self.archive_stream

        # change for workitem 8098
        self._zipfile.seek_from_origin(self.file_data_position)

        # get a stream that either decrypts or not.
        input2 = input_
        if self.encryption == EncryptionAlgorithm.PkzipWeak:
            input2 = ZipCipherStream(input_, self._zipCrypto, CryptoMode.Decrypt)

        if self.compression_method == 0x08:
            inner = DeflateStream(input2, CompressionMode.Decompress, True)
        else:
            inner = input2
        return CrcCalculatorStream(inner, self._UncompressedSize)

    @property
    def is_directory(self) -> bool:
        return self._ZipEntry__is_directory

    def on_extract_progress(self, bytesWritten: int, totalBytesToWrite: int) -> None:
        self._ZipEntry__io_operation_canceled = self._zipfile.on_extract_block(
            self, bytesWritten, totalBytesToWrite)

    @overload
    def open_reader(self) -> CrcCalculatorStream: ...
    @overload
    def open_reader(self, password: str, /) -> CrcCalculatorStream: ...
    def open_reader(self, password: str = ..., /) -> CrcCalculatorStream:
        if password is ...:
            # use the entry password if it is non-null, else use the zipfile password, which is possibly null
            if self._Password is not None:
                entry_password = self._Password
            else:
                entry_password = self._zipfile._Password
            return self.internal_open_reader(entry_password)
        return self.internal_open_reader(password)

    def setup_crypto(self, password: str) -> None:
        if password is None:
            return

        if self.encryption == EncryptionAlgorithm.PkzipWeak:
            # change for workitem 8098
            self._zipfile.seek_from_origin(self.file_data_position - 12)
            self._zipCrypto = ZipCrypto.for_read(password, self)

    @property
    def unsupported_algorithm(self) -> str:
        alg_id = self._ZipEntry__unsupported_algorithm_id
        if alg_id == 0:
            return "--"
        known = {
            0x6601: "DES",
            0x6602: "RC2",
            0x6603: "3DES-168",
            0x6609: "3DES-112",
            0x660E: "PKWare AES128",
            0x660F: "PKWare AES192",
            0x6610: "PKWare AES256",
            0x6702: "RC2",
            0x6720: "Blowfish",
            0x6721: "Twofish",
            0x6801: "RC4",
        }
        if alg_id in known:
            return known[alg_id]
        return f"Unknown (0x{(alg_id & 0xFFFFFFFF):04X})"

    @property
    def unsupported_compression_method(self) -> str:
        meth = self._CompressionMethod
        known = {
            0: "Store",
            1: "Shrink",
            8: "DEFLATE",
            9: "Deflate64",
            14: "LZMA",
            19: "LZ77",
            98: "PPMd",
        }
        if meth in known:
            return known[meth]
        return f"Unknown (0x{(meth & 0xFFFFFFFF):04X})"

    @property
    def uses_encryption(self) -> bool:
        return self.encryption != EncryptionAlgorithm.None_

    def validate_compression(self) -> None:
        cm = self.compression_method
        if (cm != 0) and (cm != 0x08):  # deflate
            raise ZipException(
                f"Entry {self.file_name} uses an unsupported compression method "
                f"(0x{(cm & 0xFFFFFFFF):02X}, {self.unsupported_compression_method})")

    def validate_encryption(self) -> None:
        enc = self.encryption
        if enc != EncryptionAlgorithm.PkzipWeak and enc != EncryptionAlgorithm.None_:
            # workitem 7968
            if self._ZipEntry__unsupported_algorithm_id != 0:
                raise ZipException(
                    f"Cannot extract: Entry {self.file_name} is encrypted with an algorithm "
                    f"not supported by DotNetZip: {self.unsupported_algorithm}")
            else:
                raise ZipException(
                    f"Cannot extract: Entry {self.file_name} uses an unsupported encryption "
                    f"algorithm ({(int(enc) & 0xFFFFFFFF):02X})")

    def validate_output(self, basedir: str, outstream: typing.IO[bytes]) -> tuple[bool, str]:
        if basedir is not None:
            # Sometimes the name on the entry starts with a slash.
            # Rather than unpack to the root of the volume, we're going to
            # drop the slash and unpack to the specified base directory.
            f = self.file_name
            if f.startswith("/"):
                f = self.file_name[1:]

            output_file = self.get_output_file(basedir, f)

            # check if it is a directory
            if self.is_directory or self.file_name.endswith("/"):
                if not os.path.isdir(output_file):
                    os.makedirs(output_file, exist_ok=True)

                    self.set_times(output_file, False)
                else:
                    # the dir exists, maybe we want to overwrite times.
                    if self.extract_existing_file == ExtractExistingFileAction.OverwriteSilently:
                        self.set_times(output_file, False)
                return True, output_file  # true == all done, caller will return
            return False, output_file  # false == work to do by caller.
        elif outstream is not None:
            if self.is_directory or self.file_name.endswith("/"):
                # extract a directory to streamwriter?  nothing to do!
                return True, None  # true == all done!  caller can return
            return False, None

        raise ZipException("Cannot extract.", ArgumentException("Invalid input.", "outstream"))

    def check_read(self, nbytes: int) -> None:
        if nbytes == 0:
            raise BadReadException(
                f"bad read of entry {self.file_name} from compressed archive.")

    def extract_one(self, output: typing.IO[bytes]) -> int:
        input_ = self.archive_stream

        # change for workitem 8098
        self._zipfile.seek_from_origin(self.file_data_position)

        # to validate the CRC.
        buf = [0] * self.buffer_size

        # The extraction process varies depending on how the entry was stored.
        # It could have been encrypted, and it coould have been compressed, or both, or
        # neither. So we need to check both the encryption flag and the compression flag,
        # and take the proper action in all cases.
        is_deflated = (self.compression_method == 0x08)
        if is_deflated:
            left_to_read = self.uncompressed_size
        else:
            left_to_read = self._CompressedFileDataSize

        # Get a stream that either decrypts or not.
        if self.encryption == EncryptionAlgorithm.PkzipWeak:
            input2 = ZipCipherStream(input_, self._zipCrypto, CryptoMode.Decrypt)
        else:
            # why do I need a CrcCalculatorStream?  couldn't I just assign input1 ?
            input2 = input_

        # Using the above, now we get a stream that either decompresses or not.
        if is_deflated:
            input3 = DeflateStream(input2, CompressionMode.Decompress, True)
        else:
            input3 = input2

        bytes_written = 0
        # As we read, we maybe decrypt, and then we maybe decompress. Then we write.
        with CrcCalculatorStream(input3) as s1:
            while left_to_read > 0:
                # Casting LeftToRead down to an int is ok here in the else clause,
                # because that only happens when it is less than bytes.Length,
                # which is much less than MAX_INT.
                length = len(buf) if left_to_read > len(buf) else int(left_to_read)
                n = s1.read(buf, 0, length)

                # must check data read - essential for detecting corrupt zip files
                self.check_read(n)

                streams.write(output, buf, 0, n)
                left_to_read -= n
                bytes_written += n

                # fire the progress event, check for cancels
                self.on_extract_progress(bytes_written, self.uncompressed_size)
                if self._ZipEntry__io_operation_canceled:
                    break

            crc_result = s1.crc

        return crc_result
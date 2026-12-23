from __future__ import annotations
from aspose.foundation.zip.zipfile_partial_part_1 import ZipFile_partial_part_1
from aspose.foundation.zip.zipfile_partial_part_2 import ZipFile_partial_part_2
from aspose.foundation.zip.zipfile_partial_part_3 import ZipFile_partial_part_3
from aspose.foundation.zip.zipfile_partial_part_4 import ZipFile_partial_part_4
from aspose.foundation.zip.zipfile_partial_part_5 import ZipFile_partial_part_5

import os
import threading
import typing
from typing import Any, Callable, overload

from dotnet.encoding import Encoding
from dotnet.exceptions import Exception, IOException
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from aspose.foundation.zip.enums import zipconstants
    from aspose.foundation.zip.badreadexception import BadReadException
    from aspose.foundation.zip.compressionlevel import CompressionLevel
    from aspose.foundation.zip.compressionstrategy import CompressionStrategy
    from dotnet.encoding import File
    from dotnet.encoding import TextWriter
    from dotnet.encoding import streams
    from aspose.foundation.zip.enums.encryptionalgorithm import EncryptionAlgorithm
    from aspose.foundation.zip.enums.extractexistingfileaction import ExtractExistingFileAction
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.zip.readprogresseventargs import ReadProgressEventArgs
    from aspose.foundation.zip.rereadapprovalcallback import ReReadApprovalCallback
    from aspose.foundation.zip.sharedutilities import SharedUtilities
    from aspose.foundation.zip.wantcompressioncallback import WantCompressionCallback
    from aspose.foundation.common.zip64option import Zip64Option
    from aspose.foundation.zip.zipentry import ZipEntry
    from aspose.foundation.common.zipexception import ZipException
    from aspose.foundation.zip.enums.ziperroraction import ZipErrorAction
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    zipconstants = _lazy_import(globals(), 'zipconstants', 'aspose.foundation.zip.enums', 'zipconstants')
    BadReadException = _lazy_import(globals(), 'BadReadException', 'aspose.foundation.zip.badreadexception', 'BadReadException')
    CompressionLevel = _lazy_import(globals(), 'CompressionLevel', 'aspose.foundation.zip.compressionlevel', 'CompressionLevel')
    CompressionStrategy = _lazy_import(globals(), 'CompressionStrategy', 'aspose.foundation.zip.compressionstrategy', 'CompressionStrategy')
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    TextWriter = _lazy_import(globals(), 'TextWriter', 'dotnet.encoding', 'TextWriter')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    EncryptionAlgorithm = _lazy_import(globals(), 'EncryptionAlgorithm', 'aspose.foundation.zip.enums.encryptionalgorithm', 'EncryptionAlgorithm')
    ExtractExistingFileAction = _lazy_import(globals(), 'ExtractExistingFileAction', 'aspose.foundation.zip.enums.extractexistingfileaction', 'ExtractExistingFileAction')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    ReadProgressEventArgs = _lazy_import(globals(), 'ReadProgressEventArgs', 'aspose.foundation.zip.readprogresseventargs', 'ReadProgressEventArgs')
    SharedUtilities = _lazy_import(globals(), 'SharedUtilities', 'aspose.foundation.zip.sharedutilities', 'SharedUtilities')
    Zip64Option = _lazy_import(globals(), 'Zip64Option', 'aspose.foundation.common.zip64option', 'Zip64Option')
    ZipEntry = _lazy_import(globals(), 'ZipEntry', 'aspose.foundation.zip.zipentry', 'ZipEntry')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')
    ZipErrorAction = _lazy_import(globals(), 'ZipErrorAction', 'aspose.foundation.zip.enums.ziperroraction', 'ZipErrorAction')


class ZipFile(ZipFile_partial_part_1, ZipFile_partial_part_2, ZipFile_partial_part_3, ZipFile_partial_part_4, ZipFile_partial_part_5):
    DefaultEncoding: Encoding = Encoding.get_encoding("IBM437")

    @overload
    def __init__(self, fileName: str, /) -> None: ...
    @overload
    def __init__(self, fileName: str, encoding: Encoding, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, encoding: Encoding, /) -> None: ...
    @overload
    def __init__(self, fileName: str, statusMessageWriter: TextWriter, /) -> None: ...
    @overload
    def __init__(self, fileName: str, statusMessageWriter: TextWriter, encoding: Encoding, /) -> None: ...
    def __init__(self, fileName: str | Encoding = ..., encoding: Encoding | TextWriter = ..., encoding_3: Encoding = ..., /) -> None:
        self.__full_scan: bool = False
        self.__codec_buffer_size: int = 0
        self.__flatten_folders_on_extract: bool = False
        self.__compression_level: CompressionLevel = CompressionLevel(0)
        self.__extract_existing_file: ExtractExistingFileAction = ExtractExistingFileAction(0)
        self.__zip_error_action: ZipErrorAction = ZipErrorAction(0)
        self.__will_read_twice_on_inflation: ReReadApprovalCallback = None
        self.__want_compression: WantCompressionCallback = None
        self.__status_message_text_writer: TextWriter = None
        self.__case_sensitive_retrieval: bool = False
        self.__readstream: typing.IO[bytes] = None
        self.__writestream: typing.IO[bytes] = None
        self.__disposed: bool = False
        self.__entries: list[ZipEntry] = []
        self.__force_no_compression: bool = False
        self.__name: str = None
        self.__comment: str = None
        self._Password: str = None
        self.__emit_ntfs_times: bool = True
        self.__emit_unix_times: bool = False
        self.__strategy: CompressionStrategy = CompressionStrategy.Default
        self.__origin_position: int = 0
        self.__file_already_exists: bool = False
        self.__temporary_file_name: str = None
        self.__contents_changed: bool = False
        self.__has_been_saved: bool = False
        self.__temp_file_folder: str = None
        self.__read_stream_is_ours: bool = True
        self.__LOCK: threading.RLock = threading.RLock()
        self.__save_operation_canceled: bool = False
        self.__extract_operation_canceled: bool = False
        self.__encryption: EncryptionAlgorithm = EncryptionAlgorithm(0)
        self.__just_saved: bool = False
        self.__need_zip_64_central_directory: bool = False
        self.__loc_end_of_cds: int = -1
        self.__output_uses_zip_64: NullableBool = NullableBool.NotDefined
        self._inExtractAll: bool = False
        self.__provisional_alternate_encoding: Encoding = Encoding.get_encoding("IBM437")
        self.__buffer_size: int = 8192
        self._zip64: Zip64Option = Zip64Option.Default
        self.save_progress: list[Callable[[Any, Any], None]] = []
        self.read_progress: list[Callable[[Any, Any], None]] = []
        self.__length_of_read_stream: int = -99
        self.extract_progress: list[Callable[[Any, Any], None]] = []
        self.add_progress: list[Callable[[Any, Any], None]] = []
        self.zip_error: list[Callable[[Any, Any], None]] = []

        if fileName is ...:
            self.init_instance(None, None)
            return
        if isinstance(fileName, Encoding):
            self.init_instance(None, None)
            self.provisional_alternate_encoding = fileName
            return
        if isinstance(encoding, TextWriter):
            status_writer = encoding
            alt_encoding = encoding_3
        else:
            status_writer = None
            alt_encoding = encoding
        name_text = '' if fileName is None else fileName
        try:
            self.init_instance(fileName, status_writer)
            if alt_encoding is not ...:
                self.provisional_alternate_encoding = alt_encoding
        except Exception as e1:
            raise ZipException(name_text + " is not a valid zip file", e1)

    @property
    def archive_name_for_event(self) -> str:
        return self.__name if self.__name is not None else "(stream)"

    @staticmethod
    def blocks_are_equal(a: list[int], b: list[int]) -> bool:
        if len(a) != len(b):
            return False
        for i in range(len(a)):
            if a[i] != b[i]:
                return False
        return True

    @property
    def comment(self) -> str:
        return self.__comment

    @comment.setter
    def comment(self, value: str) -> None:
        self.__comment = value
        self.__contents_changed = True

    @property
    def compression_level(self) -> CompressionLevel:
        return self.__compression_level

    @compression_level.setter
    def compression_level(self, value: CompressionLevel) -> None:
        self.__compression_level = value

    @property
    def full_scan(self) -> bool:
        return self.__full_scan

    @full_scan.setter
    def full_scan(self, value: bool) -> None:
        self.__full_scan = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    def on_read_completed(self) -> None:
        if self.read_progress:
            with self.__LOCK:
                e = ReadProgressEventArgs.completed(self.archive_name_for_event)
                for h in list(self.read_progress):
                    h(self, e)

    def on_read_entry(self, before: bool, entry: ZipEntry) -> None:
        if self.read_progress:
            with self.__LOCK:
                count = len(self.__entries)
                if before:
                    e = ReadProgressEventArgs.before(self.archive_name_for_event, count)
                else:
                    e = ReadProgressEventArgs.after(self.archive_name_for_event, entry, count)
                for h in list(self.read_progress):
                    h(self, e)

    def on_read_started(self) -> None:
        if self.read_progress:
            with self.__LOCK:
                e = ReadProgressEventArgs.started(self.archive_name_for_event)
                for h in list(self.read_progress):
                    h(self, e)

    @property
    def provisional_alternate_encoding(self) -> Encoding:
        return self.__provisional_alternate_encoding

    @provisional_alternate_encoding.setter
    def provisional_alternate_encoding(self, value: Encoding) -> None:
        self.__provisional_alternate_encoding = value

    @staticmethod
    def read_central_directory(zf: ZipFile) -> None:
        while True:
            de = ZipEntry.read_dir_entry(zf)
            if de is None:
                break
            de.reset_dir_entry()
            zf.on_read_entry(True, None)

            if zf.verbose:
                file_name_text = '' if de.file_name is None else de.file_name
                zf.status_message_text_writer.write_line("entry " + file_name_text)

            zf.__entries.append(de)

        # workitem 8299
        if zf.__loc_end_of_cds > 0:
            zf.seek_from_origin(zf.__loc_end_of_cds)
        ZipFile.read_central_directory_footer(zf)

        if zf.verbose and zf.comment is not None and len(zf.comment) > 0:
            zf.status_message_text_writer.write_line("Zip file Comment: " + zf.comment)

        # We keep the read stream open after reading.

        if zf.verbose:
            count = len(zf.__entries)
            zf.status_message_text_writer.write_line("read in " + str(count) + " entries.")

        zf.on_read_completed()

    @staticmethod
    def read_central_directory_footer(zf: ZipFile) -> None:
        s = zf.read_stream
        signature = SharedUtilities.read_signature(s)

        if signature == zipconstants.Zip64EndOfCentralDirectoryRecordSignature:
            # We have a ZIP64 EOCD
            block = [0] * (8 + 44)
            streamutil.read(s, block, 0, len(block))

            data_size = int.from_bytes(bytes(block[0:8]), "little", signed=True)

            if data_size < 44:
                raise ZipException("Bad DataSize in the ZIP64 Central Directory.")

            block = [0] * (data_size - 44)
            streamutil.read(s, block, 0, len(block))
            # discard the result

            signature = SharedUtilities.read_signature(s)
            if signature != zipconstants.Zip64EndOfCentralDirectoryLocatorSignature:
                raise ZipException("Inconsistent metadata in the ZIP64 Central Directory.")

            block = [0] * 16
            streamutil.read(s, block, 0, len(block))
            # discard the result

            signature = SharedUtilities.read_signature(s)

        # Throw if this is not a signature for "end of central directory record"
        # This is a sanity check.
        if signature != zipconstants.EndOfCentralDirectorySignature:
            s.seek(-4, os.SEEK_CUR)
            position = s.tell()
            raise BadReadException(
                "  ZipFile::Read(): Bad signature (" + format(signature & 0xFFFFFFFF, '08X')
                + ") at position 0x" + format(position, '08X'))

        # read a bunch of metadata for supporting multi-disk archives, which this library does not do.
        block = [0] * 16
        streamutil.read(zf.read_stream, block, 0, len(block))  # discard result

        # read the comment here
        ZipFile.read_zip_file_comment(zf)

    @staticmethod
    def read_into_instance(zf: ZipFile) -> None:
        s = zf.read_stream
        try:
            if not s.seekable():
                ZipFile.read_into_instance_orig(zf)
                return

            zf.on_read_started()

            # change for workitem 8098
            zf.__origin_position = s.tell()

            # Try reading the central directory, rather than scanning the file.

            datum = ZipFile.verify_beginning_of_zip_file(s)

            if datum == zipconstants.EndOfCentralDirectorySignature:
                return

            # start at the end of the file...
            # seek backwards a bit, then look for the EoCD signature.
            n_tries = 0
            success = False

            # The size of the end-of-central-directory-footer plus 2 bytes is 18.
            # This implies an archive comment length of 0.  We'll add a margin of
            # safety and start "in front" of that, when looking for the
            # EndOfCentralDirectorySignature
            posn = streams.length(s) - 64
            max_seekback = max(streams.length(s) - 0x4000, 10)
            while True:
                s.seek(posn, os.SEEK_SET)
                bytes_read = SharedUtilities.find_signature(s, zipconstants.EndOfCentralDirectorySignature)
                if bytes_read != -1:
                    success = True
                else:
                    n_tries += 1
                    # increasingly larger
                    posn -= (32 * (n_tries + 1) * n_tries)
                    if posn < 0:
                        posn = 0  # BOF
                if success or posn <= max_seekback:
                    break

            if success:
                # workitem 8299
                zf.__loc_end_of_cds = s.tell() - 4
                block = [0] * 16
                streamutil.read(zf.read_stream, block, 0, len(block))

                i = 12
                raw = block[i] + block[i + 1] * 256 + block[i + 2] * 256 * 256 + block[i + 3] * 256 * 256 * 256
                offset32 = raw & 0xFFFFFFFF
                if offset32 == 0xFFFFFFFF:
                    ZipFile.zip_64_seek_to_central_directory(zf)
                else:
                    zf.seek_from_origin(offset32)

                ZipFile.read_central_directory(zf)
            else:
                # Could not find the central directory.
                # Fallback to the old method.
                # workitem 8098: ok
                s.seek(zf.__origin_position, os.SEEK_SET)
                ZipFile.read_into_instance_orig(zf)
        except BaseException:
            if zf.__read_stream_is_ours and zf.__readstream is not None:
                zf.__readstream.close()
                zf.__readstream = None
            raise

        # the instance has been read in
        zf.__contents_changed = False

    @staticmethod
    def read_into_instance_orig(zf: ZipFile) -> None:
        zf.on_read_started()
        zf.__entries = []
        if zf.verbose:
            if zf.name is None:
                zf.status_message_text_writer.write_line("Reading zip from stream...")
            else:
                zf.status_message_text_writer.write_line("Reading zip " + zf.name + "...")

        # work item 6647:  PK00 (packed to removable disk)
        first_entry = True
        while True:
            e = ZipEntry.read(zf, first_entry)
            if e is None:
                break
            if zf.verbose:
                e_name_text = '' if e.file_name is None else e.file_name
                zf.status_message_text_writer.write_line("  " + e_name_text)

            zf.__entries.append(e)
            first_entry = False

        while True:
            de = ZipEntry.read_dir_entry(zf)
            if de is None:
                break
            # Housekeeping: Since ZipFile exposes ZipEntry elements in the enumerator,
            # we need to copy the comment that we grab from the ZipDirEntry
            # into the ZipEntry, so the application can access the comment.
            # Also since ZipEntry is used to Write zip files, we need to copy the
            # file attributes to the ZipEntry as appropriate.
            for e1 in zf.__entries:
                if e1.file_name == de.file_name:
                    e1._Comment = de.comment
                    if de.attributes_indicate_directory:
                        e1.mark_as_directory()
                    break

        # workitem 8299
        if zf.__loc_end_of_cds > 0:
            zf.seek_from_origin(zf.__loc_end_of_cds)

        ZipFile.read_central_directory_footer(zf)

        if zf.verbose and zf.comment is not None and len(zf.comment) > 0:
            zf.status_message_text_writer.write_line("Zip file Comment: " + zf.comment)

        zf.on_read_completed()

    @property
    def read_stream(self) -> typing.IO[bytes]:
        if self.__readstream is None:
            if self.__name is not None:
                try:
                    self.__readstream = File.open_read(self.__name)
                    self.__read_stream_is_ours = True
                except IOException as ioe:
                    raise ZipException("Error opening the file", ioe)
        return self.__readstream

    @staticmethod
    def read_zip_file_comment(zf: ZipFile) -> None:
        # read the comment here
        block = [0] * 2
        streamutil.read(zf.read_stream, block, 0, len(block))

        raw_length = block[0] + block[1] * 256
        comment_length = ((raw_length + 0x8000) & 0xFFFF) - 0x8000
        if comment_length > 0:
            block = [0] * comment_length
            streamutil.read(zf.read_stream, block, 0, len(block))

            # workitem 6513 - only use UTF8 as necessary
            # test reflexivity
            s1 = ZipFile.DefaultEncoding.get_string(block, 0, len(block))
            b2 = ZipFile.DefaultEncoding.get_bytes(s1)
            if ZipFile.blocks_are_equal(block, b2):
                zf.comment = s1
            else:
                # need alternate (non IBM437) encoding
                # workitem 6415
                # use UTF8 if the caller hasn't already set a non-default encoding
                provisional = zf.__provisional_alternate_encoding
                e = Encoding.UTF8 if provisional.code_page == 437 else provisional
                zf.comment = e.get_string(block, 0, len(block))

    def seek_from_origin(self, position: int) -> None:
        self.read_stream.seek(position + self.__origin_position, os.SEEK_SET)

    @property
    def status_message_text_writer(self) -> TextWriter:
        return self.__status_message_text_writer

    @status_message_text_writer.setter
    def status_message_text_writer(self, value: TextWriter) -> None:
        self.__status_message_text_writer = value

    @property
    def verbose(self) -> bool:
        return self.__status_message_text_writer is not None

    @staticmethod
    def verify_beginning_of_zip_file(s: typing.IO[bytes]) -> int:
        datum = SharedUtilities.read_int(s) & 0xFFFFFFFF
        return datum

    @staticmethod
    def zip_64_seek_to_central_directory(zf: ZipFile) -> None:
        s = zf.read_stream

        block = [0] * 16

        # seek back to find the ZIP64 EoCD
        s.seek(-40, os.SEEK_CUR)

        # Read first 16 bytes with proper read handling
        streamutil.read(s, block, 0, 16)

        offset64 = int.from_bytes(bytes(block[8:16]), "little", signed=True)
        zf.seek_from_origin(offset64)

        datum = SharedUtilities.read_int(s) & 0xFFFFFFFF
        if datum != zipconstants.Zip64EndOfCentralDirectoryRecordSignature:
            position = s.tell()
            raise BadReadException(
                "  ZipFile::Read(): Bad signature (0x" + format(datum, '08X')
                + ") looking for ZIP64 EoCD Record at position 0x" + format(position, '08X'))

        # Read 8 bytes with proper read handling
        streamutil.read(s, block, 0, 8)
        size = int.from_bytes(bytes(block[0:8]), "little", signed=True)

        block = [0] * size

        # Read Size bytes with proper read handling
        streamutil.read(s, block, 0, len(block))

        offset64 = int.from_bytes(bytes(block[36:44]), "little", signed=True)
        zf.seek_from_origin(offset64)

    def init_instance(self, zipFileName: str, statusMessageWriter: TextWriter) -> None:
        # create a new zipfile
        self.__name = zipFileName
        self.__status_message_text_writer = statusMessageWriter
        self.__contents_changed = True
        self.compression_level = CompressionLevel.Default
        # workitem 7685
        self.__entries = []
        if zipFileName is not None and os.path.isfile(zipFileName):
            if self.full_scan:
                ZipFile.read_into_instance_orig(self)
            else:
                ZipFile.read_into_instance(self)
            self.__file_already_exists = True

        return

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()

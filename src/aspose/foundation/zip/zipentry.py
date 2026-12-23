from __future__ import annotations
import datetime
import os
import re
import typing

from dotnet.encoding import Encoding
from aspose.foundation.zip.zipentry_partial_part_1 import ZipEntry_partial_part_1
from aspose.foundation.zip.zipentry_partial_part_2 import ZipEntry_partial_part_2
from aspose.foundation.zip.zipentry_partial_part_3 import ZipEntry_partial_part_3
from aspose.foundation.zip.zipentry_partial_part_4 import ZipEntry_partial_part_4
from aspose.foundation.zip.zipentry_partial_part_5 import ZipEntry_partial_part_5
from aspose.foundation.zip.zipentry_partial_part_6 import ZipEntry_partial_part_6
from aspose.foundation.zip.zipentry_partial_part_7 import ZipEntry_partial_part_7
from aspose.foundation.zip.zipentry_partial_part_8 import ZipEntry_partial_part_8
from aspose.foundation.zip.zipentry_partial_part_9 import ZipEntry_partial_part_9
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.enums.encryptionalgorithm import EncryptionAlgorithm
    from aspose.foundation.zip.enums.extractexistingfileaction import ExtractExistingFileAction
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.common.nullableint64 import NullableInt64
    from aspose.foundation.zip.rereadapprovalcallback import ReReadApprovalCallback
    from aspose.foundation.zip.sharedutilities import SharedUtilities
    from aspose.foundation.zip.wantcompressioncallback import WantCompressionCallback
    from aspose.foundation.zip.zipcrypto import ZipCrypto
    from aspose.foundation.zip.enums.zipentrysource import ZipEntrySource
    from aspose.foundation.zip.enums.zipentrytimestamp import ZipEntryTimestamp
    from aspose.foundation.zip.enums.ziperroraction import ZipErrorAction
else:
    EncryptionAlgorithm = _lazy_import(globals(), 'EncryptionAlgorithm', 'aspose.foundation.zip.enums.encryptionalgorithm', 'EncryptionAlgorithm')
    ExtractExistingFileAction = _lazy_import(globals(), 'ExtractExistingFileAction', 'aspose.foundation.zip.enums.extractexistingfileaction', 'ExtractExistingFileAction')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    NullableInt64 = _lazy_import(globals(), 'NullableInt64', 'aspose.foundation.common.nullableint64', 'NullableInt64')
    SharedUtilities = _lazy_import(globals(), 'SharedUtilities', 'aspose.foundation.zip.sharedutilities', 'SharedUtilities')
    ZipEntrySource = _lazy_import(globals(), 'ZipEntrySource', 'aspose.foundation.zip.enums.zipentrysource', 'ZipEntrySource')
    ZipEntryTimestamp = _lazy_import(globals(), 'ZipEntryTimestamp', 'aspose.foundation.zip.enums.zipentrytimestamp', 'ZipEntryTimestamp')
    ZipErrorAction = _lazy_import(globals(), 'ZipErrorAction', 'aspose.foundation.zip.enums.ziperroraction', 'ZipErrorAction')


class ZipEntry(ZipEntry_partial_part_1, ZipEntry_partial_part_2, ZipEntry_partial_part_3, ZipEntry_partial_part_4, ZipEntry_partial_part_5, ZipEntry_partial_part_6, ZipEntry_partial_part_7, ZipEntry_partial_part_8, ZipEntry_partial_part_9):
    __trim_volume_from_fully_qualified_paths: bool = True
    __ibm_437: Encoding = Encoding.get_encoding("IBM437")
    __unix_epoch: datetime.datetime = datetime.datetime(1970, 1, 1, 0, 0, 0)
    __incompressible_regex: re.Pattern[str] = re.compile(r"(?i)^(.+)\.(mp3|png|docx|xlsx|pptx|jpg|zip)$")

    def __init__(self) -> None:
        self.__extract_existing_file: ExtractExistingFileAction = ExtractExistingFileAction(0)
        self.__zip_error_action: ZipErrorAction = ZipErrorAction(0)
        self.__will_read_twice_on_inflation: ReReadApprovalCallback = None
        self.__want_compression: WantCompressionCallback = None
        self._zipCrypto: ZipCrypto = None
        self._LastModified: datetime.datetime = datetime.datetime.min
        self.__mtime: datetime.datetime = datetime.datetime.min
        self.__atime: datetime.datetime = datetime.datetime.min
        self.__ctime: datetime.datetime = datetime.datetime.min
        self.__ntfs_times_are_set: bool = False
        self.__emit_ntfs_times: bool = True
        self.__emit_unix_times: bool = False
        self.__force_no_compression: bool = False
        self._LocalFileName: str = None
        self.__file_name_in_archive: str = None
        self._VersionNeeded: int = 0
        self._BitField: int = 0
        self._CompressionMethod: int = 0
        self._Comment: str = None
        self.__is_directory: bool = False
        self.__comment_bytes: list[int] = None
        self._CompressedSize: int = 0
        self._CompressedFileDataSize: int = 0
        self._UncompressedSize: int = 0
        self._TimeBlob: int = 0
        self.__crc_calculated: bool = False
        self._Crc32: int = 0
        self._Extra: list[int] = None
        self.__metadata_changed: bool = False
        self.__restream_required_on_save: bool = False
        self.__source_is_encrypted: bool = False
        self.__skipped_during_save: bool = False
        self.__provisional_alternate_encoding: Encoding = Encoding.get_encoding("IBM437")
        self.__actual_encoding: Encoding = None
        self._zipfile: "ZipFile" = None
        self.__FileDataPosition: int = -1
        self.__entry_header: list[int] = None
        self._RelativeOffsetOfLocalHeader: int = 0
        self.__total_entry_size: int = 0
        self._LengthOfHeader: int = 0
        self._LengthOfTrailer: int = 0
        self.__input_uses_zip_64: bool = False
        self.__unsupported_algorithm_id: int = 0
        self._Password: str = None
        self._Source: ZipEntrySource = ZipEntrySource.None_
        self._Encryption: EncryptionAlgorithm = EncryptionAlgorithm.None_
        self._WeakEncryptionHeader: list[int] = None
        self._archiveStream: typing.IO[bytes] = None
        self.__source_stream: typing.IO[bytes] = None
        self.__source_stream_original_position: NullableInt64 = NullableInt64()
        self.__source_was_jit_provided: bool = False
        self.__io_operation_canceled: bool = False
        self.__presume_zip_64: bool = False
        self.__entry_requires_zip_64: NullableBool = NullableBool(0)
        self.__output_uses_zip_64: NullableBool = NullableBool(0)
        self.__is_text: bool = False
        self.__timestamp: ZipEntryTimestamp = ZipEntryTimestamp(0)
        self.__version_made_by: int = 0
        self.__internal_file_attrs: int = 0
        self.__external_file_attrs: int = 0
        self.__filename_length: int = 0
        self.__extra_field_length: int = 0
        self.__comment_length: int = 0
        self.__read_extra_depth: int = 0

    @property
    def accessed_time(self) -> datetime.datetime:
        return self.__atime

    @property
    def attributes_indicate_directory(self) -> bool:
        return self.__internal_file_attrs == 0 and (self.__external_file_attrs & 0x0010) == 0x0010

    @property
    def bit_field(self) -> int:
        return self._BitField

    @property
    def comment(self) -> str:
        return self._Comment

    @comment.setter
    def comment(self, value: str) -> None:
        self._Comment = value
        self.__metadata_changed = True

    @property
    def crc(self) -> int:
        return self._Crc32

    @property
    def creation_time(self) -> datetime.datetime:
        return self.__ctime

    @property
    def extract_existing_file(self) -> ExtractExistingFileAction:
        return self.__extract_existing_file

    @extract_existing_file.setter
    def extract_existing_file(self, value: ExtractExistingFileAction) -> None:
        self.__extract_existing_file = value

    @property
    def included_in_most_recent_save(self) -> bool:
        return not self.__skipped_during_save

    @property
    def input_stream_was_jit_provided(self) -> bool:
        return self.__source_was_jit_provided

    @property
    def last_modified(self) -> datetime.datetime:
        try:
            return self._LastModified.replace(tzinfo=datetime.timezone.utc).astimezone().replace(tzinfo=None)
        except (OverflowError, ValueError):
            return self._LastModified

    @last_modified.setter
    def last_modified(self, value: datetime.datetime) -> None:
        self._LastModified = value.astimezone(datetime.timezone.utc).replace(tzinfo=None)
        self.__mtime = self._LastModified
        self.__metadata_changed = True

    @property
    def modified_time(self) -> datetime.datetime:
        return self.__mtime

    @property
    def output_used_zip_64(self) -> NullableBool:
        return self.__output_uses_zip_64

    @property
    def requires_zip_64(self) -> NullableBool:
        return self.__entry_requires_zip_64

    @property
    def source(self) -> ZipEntrySource:
        return self._Source

    @property
    def timestamp(self) -> ZipEntryTimestamp:
        return self.__timestamp

    @property
    def version_needed(self) -> int:
        return self._VersionNeeded

    @property
    def want_compression(self) -> WantCompressionCallback:
        return self.__want_compression

    @want_compression.setter
    def want_compression(self, value: WantCompressionCallback) -> None:
        self.__want_compression = value

    @property
    def will_read_twice_on_inflation(self) -> ReReadApprovalCallback:
        return self.__will_read_twice_on_inflation

    @will_read_twice_on_inflation.setter
    def will_read_twice_on_inflation(self, value: ReReadApprovalCallback) -> None:
        self.__will_read_twice_on_inflation = value

    @property
    def zip_error_action(self) -> ZipErrorAction:
        return self.__zip_error_action

    @zip_error_action.setter
    def zip_error_action(self, value: ZipErrorAction) -> None:
        self.__zip_error_action = value

    def set_times(self, fileOrDirectory: str, isFile: bool) -> None:
        if self.__ntfs_times_are_set:
            access_time = self.__atime.replace(tzinfo=datetime.timezone.utc).timestamp()
            write_time = self.__mtime.replace(tzinfo=datetime.timezone.utc).timestamp()
            # The creation time cannot be set on Linux; the file or directory may be gone if the extract was cancelled.
            if isFile:
                if os.path.isfile(fileOrDirectory):
                    os.utime(fileOrDirectory, (access_time, write_time))
            elif os.path.isdir(fileOrDirectory):
                os.utime(fileOrDirectory, (access_time, write_time))
        else:
            # workitem 6191
            adjusted_last_modified = SharedUtilities.adjust_time_dot_net_to_win_32(self.last_modified)
            os.utime(fileOrDirectory, (os.stat(fileOrDirectory).st_atime, adjusted_last_modified.timestamp()))
from __future__ import annotations

import os
import typing
from typing import Iterator, TYPE_CHECKING, overload

from aspose.foundation.zip.enums.zipconstants import EndOfCentralDirectorySignature, Zip64EndOfCentralDirectoryLocatorSignature, Zip64EndOfCentralDirectoryRecordSignature
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import FileNotFoundException
    from aspose.foundation.zip.saveprogresseventargs import SaveProgressEventArgs
    from aspose.foundation.zip.sharedutilities import SharedUtilities
    from aspose.foundation.common.zip64option import Zip64Option
    from aspose.foundation.common.zipexception import ZipException
else:
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    FileNotFoundException = _lazy_import(globals(), 'FileNotFoundException', 'dotnet.exceptions', 'FileNotFoundException')
    SaveProgressEventArgs = _lazy_import(globals(), 'SaveProgressEventArgs', 'aspose.foundation.zip.saveprogresseventargs', 'SaveProgressEventArgs')
    SharedUtilities = _lazy_import(globals(), 'SharedUtilities', 'aspose.foundation.zip.sharedutilities', 'SharedUtilities')
    Zip64Option = _lazy_import(globals(), 'Zip64Option', 'aspose.foundation.common.zip64option', 'Zip64Option')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')

if TYPE_CHECKING:
    from aspose.foundation.zip.zipentry import ZipEntry
    from aspose.foundation.zip.zipprogresseventtype import ZipProgressEventType


def _int16(value: int) -> int:
    return ((value + 2 ** 15) & 0xFFFF) - 2 ** 15


def _le_bytes(value: int, count: int) -> list:
    return [(value >> (8 * k)) & 0xFF for k in range(count)]


class ZipFile_partial_part_1:
    @overload
    def add_item(self, fileOrDirectoryName: str, /) -> ZipEntry: ...
    @overload
    def add_item(self, fileOrDirectoryName: str, directoryPathInArchive: str, /) -> ZipEntry: ...
    def add_item(self, fileOrDirectoryName: str, directoryPathInArchive: str = ..., /) -> ZipEntry:
        if directoryPathInArchive is ...:
            directoryPathInArchive = None
        if os.path.isfile(fileOrDirectoryName):
            return self.add_file(fileOrDirectoryName, directoryPathInArchive)
        if os.path.isdir(fileOrDirectoryName):
            return self.add_directory(fileOrDirectoryName, directoryPathInArchive)
        raise FileNotFoundException(
            "That file or directory ({0}) does not exist!".format(fileOrDirectoryName))

    def cleanup_after_save_operation(self) -> None:
        if self._ZipFile__temporary_file_name is not None and self._ZipFile__name is not None:
            if self._ZipFile__writestream is not None:
                try:
                    self._ZipFile__writestream.close()
                except BaseException:
                    pass
                try:
                    self._ZipFile__writestream.close()
                except BaseException:
                    pass
            self._ZipFile__writestream = None
            self.remove_temp_file()
            self._ZipFile__temporary_file_name = None

    def count_entries(self) -> int:
        count = 0
        for entry in self._ZipFile__entries:
            if entry.included_in_most_recent_save:
                count += 1
        return count

    @overload
    def dispose(self) -> None: ...
    @overload
    def dispose(self, disposeManagedResources: bool, /) -> None: ...
    def dispose(self, disposeManagedResources: bool = ..., /) -> None:
        if disposeManagedResources is ...:
            disposeManagedResources = True
        if not self._ZipFile__disposed:
            if disposeManagedResources:
                if self._ZipFile__read_stream_is_ours:
                    if self._ZipFile__readstream is not None:
                        self._ZipFile__readstream.close()
                        self._ZipFile__readstream = None
                if self._ZipFile__temporary_file_name is not None and self._ZipFile__name is not None:
                    if self._ZipFile__writestream is not None:
                        self._ZipFile__writestream.close()
                        self._ZipFile__writestream = None
            self._ZipFile__disposed = True

    def get_enumerator(self) -> Iterator[ZipEntry]:
        return iter(self._ZipFile__entries)

    def get_new_enum(self) -> Iterator:
        return iter(self._ZipFile__entries)

    def initialize(self, fileName: str) -> None:
        try:
            self.init_instance(fileName, None)
        except BaseException as e1:
            raise ZipException(
                "{0} is not a valid zip file".format(fileName), e1) from None

    def on_save_completed(self) -> None:
        if self.save_progress:
            with self._ZipFile__LOCK:
                e = SaveProgressEventArgs.completed(self.archive_name_for_event)
                for h in list(self.save_progress):
                    h(self, e)

    def on_save_entry(self, current: int, entry: ZipEntry, before: bool) -> None:
        if self.save_progress:
            with self._ZipFile__LOCK:
                e = SaveProgressEventArgs(
                    self.archive_name_for_event, before, len(self._ZipFile__entries), current, entry)
                for h in list(self.save_progress):
                    h(self, e)
                if e.cancel:
                    self._ZipFile__save_operation_canceled = True

    def on_save_event(self, eventFlavor: ZipProgressEventType) -> None:
        if self.save_progress:
            with self._ZipFile__LOCK:
                e = SaveProgressEventArgs(self.archive_name_for_event, eventFlavor)
                for h in list(self.save_progress):
                    h(self, e)
                if e.cancel:
                    self._ZipFile__save_operation_canceled = True

    def on_save_started(self) -> None:
        if self.save_progress:
            with self._ZipFile__LOCK:
                e = SaveProgressEventArgs.started(self.archive_name_for_event)
                for h in list(self.save_progress):
                    h(self, e)

    def remove_temp_file(self) -> None:
        try:
            if self._ZipFile__temporary_file_name is not None and \
                    os.path.isfile(self._ZipFile__temporary_file_name):
                os.remove(self._ZipFile__temporary_file_name)
        except BaseException as ex1:
            if self.verbose:
                message = getattr(ex1, "message", None) or str(ex1)
                self.status_message_text_writer.write_line(
                    "ZipFile::Save: could not delete temp file: {0}.".format(message))

    @property
    def temp_file_folder(self) -> str:
        return self._ZipFile__temp_file_folder

    @temp_file_folder.setter
    def temp_file_folder(self, value: str) -> None:
        self._ZipFile__temp_file_folder = value
        if value is None:
            return
        if not os.path.isdir(value):
            raise FileNotFoundException(
                "That directory ({0}) does not exist.".format(value))

    @property
    def use_zip_64_when_saving(self) -> Zip64Option:
        return self._zip64

    @use_zip_64_when_saving.setter
    def use_zip_64_when_saving(self, value: Zip64Option) -> None:
        self._zip64 = value

    def write_central_directory_footer(self, s: typing.IO[bytes], StartOfCentralDirectory: int, EndOfCentralDirectory: int) -> None:
        j = 0
        buffer_length = 24
        block = None
        comment_length = 0
        if self.comment is not None and len(self.comment) != 0:
            block = self.provisional_alternate_encoding.get_bytes(self.comment)
            comment_length = _int16(len(block))
        buffer_length += comment_length
        buf = [0] * buffer_length
        i = 0

        def put(value: int) -> None:
            nonlocal i
            buf[i] = value & 0xFF
            i += 1

        # signature
        buf[i:i + 4] = _le_bytes(EndOfCentralDirectorySignature, 4)
        i += 4

        # number of this disk
        put(0)
        put(0)

        # number of the disk with the start of the central directory
        put(0)
        put(0)

        count = self.count_entries()
        if count >= 0xFFFF or self._zip64 == Zip64Option.Always:
            for j in range(4):
                put(0xFF)
        else:
            put(count)
            put(count >> 8)
            put(count)
            put(count >> 8)

        size_of_central_directory = EndOfCentralDirectory - StartOfCentralDirectory

        if size_of_central_directory >= 0xFFFFFFFF or StartOfCentralDirectory >= 0xFFFFFFFF:
            for j in range(8):
                put(0xFF)
        else:
            for k in range(4):
                put(size_of_central_directory >> (8 * k))
            for k in range(4):
                put(StartOfCentralDirectory >> (8 * k))

        if self.comment is None or len(self.comment) == 0:
            put(0)
            put(0)
        else:
            if comment_length + i + 2 > len(buf):
                comment_length = _int16(len(buf) - i - 2)
            put(comment_length)
            put(comment_length >> 8)

            if comment_length != 0:
                j = 0
                while j < comment_length and i + j < len(buf):
                    buf[i + j] = block[j]
                    j += 1
                i += j

        streams.write(s, buf, 0, i)

    def write_central_directory_structure(self, s: typing.IO[bytes]) -> None:
        from aspose.foundation.zip.countingstream import CountingStream

        output = s if isinstance(s, CountingStream) else None
        start = output.bytes_written if output is not None else s.tell()

        for e in self._ZipFile__entries:
            if e.included_in_most_recent_save:
                e.write_central_directory_entry(s)

        finish = output.bytes_written if output is not None else s.tell()

        size_of_central_directory = finish - start

        self._ZipFile__need_zip_64_central_directory = (
            self._zip64 == Zip64Option.Always
            or self.count_entries() >= 0xFFFF
            or size_of_central_directory > 0xFFFFFFFF
            or start > 0xFFFFFFFF
        )

        if self._ZipFile__need_zip_64_central_directory:
            if self._zip64 == Zip64Option.Never:
                raise ZipException(
                    "The archive requires a ZIP64 Central Directory. Consider setting the Zip64Mode save option.")
            self.write_zip_64_end_of_central_directory(s, start, finish)

        self.write_central_directory_footer(s, start, finish)

    @property
    def write_stream(self) -> typing.IO[bytes]:
        if self._ZipFile__writestream is None:
            if self._ZipFile__name is not None:
                if self.temp_file_folder == ".":
                    self._ZipFile__temporary_file_name = SharedUtilities.get_temp_filename()
                elif self.temp_file_folder is not None:
                    self._ZipFile__temporary_file_name = os.path.join(
                        self.temp_file_folder, SharedUtilities.get_temp_filename())
                else:
                    d = os.path.dirname(self._ZipFile__name)
                    self._ZipFile__temporary_file_name = os.path.join(
                        d, SharedUtilities.get_temp_filename())
                self._ZipFile__writestream = open(self._ZipFile__temporary_file_name, "xb")
        return self._ZipFile__writestream

    @write_stream.setter
    def write_stream(self, value: typing.IO[bytes]) -> None:
        if value is not None:
            raise ZipException(
                "Whoa!",
                ArgumentException("Cannot set the stream to a non-null value.", "value"))
        self._ZipFile__writestream = None

    def write_zip_64_end_of_central_directory(self, s: typing.IO[bytes], StartOfCentralDirectory: int, EndOfCentralDirectory: int) -> None:
        out = []

        # signature
        out.extend(_le_bytes(Zip64EndOfCentralDirectoryRecordSignature, 4))

        # size of the zip64 end-of-central-directory record
        data_size = 44
        out.extend(_le_bytes(data_size, 8))

        # VersionMadeBy is 45
        out.extend([45, 0])

        # VersionNeededToExtract is 45
        out.extend([45, 0])

        # number of the disk, and the disk with the start of the central dir
        out.extend([0] * 8)

        number_of_entries = self.count_entries()
        out.extend(_le_bytes(number_of_entries, 8))
        out.extend(_le_bytes(number_of_entries, 8))

        size_of_central_directory = EndOfCentralDirectory - StartOfCentralDirectory
        out.extend(_le_bytes(size_of_central_directory, 8))
        out.extend(_le_bytes(StartOfCentralDirectory, 8))

        # the locator
        out.extend(_le_bytes(Zip64EndOfCentralDirectoryLocatorSignature, 4))

        # number of the disk with the zip64 eocd
        out.extend([0, 0, 0, 0])

        # relative offset of the zip64 eocd
        out.extend(_le_bytes(EndOfCentralDirectory, 8))

        # total number of disks
        out.extend([1, 0, 0, 0])

        streams.write(s, out, 0, len(out))
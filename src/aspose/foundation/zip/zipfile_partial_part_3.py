from __future__ import annotations

import os
from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.addprogresseventargs import AddProgressEventArgs
    from dotnet.globalization import DateTimeFormatting
    from aspose.foundation.zip.enums.extractexistingfileaction import ExtractExistingFileAction
    from aspose.foundation.zip.extractprogresseventargs import ExtractProgressEventArgs
    from aspose.foundation.zip.readprogresseventargs import ReadProgressEventArgs
    from aspose.foundation.zip.saveprogresseventargs import SaveProgressEventArgs
    from aspose.foundation.zip.ziperroreventargs import ZipErrorEventArgs
else:
    AddProgressEventArgs = _lazy_import(globals(), 'AddProgressEventArgs', 'aspose.foundation.zip.addprogresseventargs', 'AddProgressEventArgs')
    DateTimeFormatting = _lazy_import(globals(), 'DateTimeFormatting', 'dotnet.globalization', 'DateTimeFormatting')
    ExtractProgressEventArgs = _lazy_import(globals(), 'ExtractProgressEventArgs', 'aspose.foundation.zip.extractprogresseventargs', 'ExtractProgressEventArgs')
    ReadProgressEventArgs = _lazy_import(globals(), 'ReadProgressEventArgs', 'aspose.foundation.zip.readprogresseventargs', 'ReadProgressEventArgs')
    SaveProgressEventArgs = _lazy_import(globals(), 'SaveProgressEventArgs', 'aspose.foundation.zip.saveprogresseventargs', 'SaveProgressEventArgs')
    ZipErrorEventArgs = _lazy_import(globals(), 'ZipErrorEventArgs', 'aspose.foundation.zip.ziperroreventargs', 'ZipErrorEventArgs')

if TYPE_CHECKING:
    from dotnet.exceptions import Exception
    from aspose.foundation.zip.zipentry import ZipEntry


def _mismatch_note(file_name, what, left, right, width, mask):
    name = '' if file_name is None else str(file_name)
    return "%s: mismatch in %s  (0x%s != 0x%s)" % (
        name,
        what,
        format(left & mask, "0%dX" % width),
        format(right & mask, "0%dX" % width),
    )


class ZipFile_partial_part_3:

    def after_add_entry(self, entry: ZipEntry) -> None:
        if self.add_progress:
            with self._ZipFile__LOCK:
                e = AddProgressEventArgs.after_entry(
                    self.archive_name_for_event, entry, len(self._ZipFile__entries))
                for h in list(self.add_progress):
                    h(self, e)

    @overload
    @staticmethod
    def check_zip(zipFileName: str, /) -> bool: ...

    @overload
    @staticmethod
    def check_zip(zipFileName: str, fixIfNecessary: bool, /) -> tuple[bool, list[str]]: ...

    @staticmethod
    def check_zip(zipFileName: str, fixIfNecessary: bool = ..., messages: list[str] = ..., /) -> bool:
        from aspose.foundation.zip.zipfile import ZipFile

        want_tuple = fixIfNecessary is not ...
        if fixIfNecessary is ...:
            fixIfNecessary = False
        notes: list[str] = []
        zip1 = None
        zip2 = None
        is_ok = True
        try:
            zip1 = ZipFile()
            zip1.full_scan = True
            zip1.initialize(zipFileName)

            zip2 = ZipFile.read(zipFileName)

            for e1 in zip1:
                for e2 in zip2:
                    if e1.file_name == e2.file_name:
                        if e1._RelativeOffsetOfLocalHeader != e2._RelativeOffsetOfLocalHeader:
                            is_ok = False
                            notes.append(_mismatch_note(
                                e1.file_name, "RelativeOffsetOfLocalHeader",
                                e1._RelativeOffsetOfLocalHeader, e2._RelativeOffsetOfLocalHeader,
                                16, 0xFFFFFFFFFFFFFFFF))
                        if e1._CompressedSize != e2._CompressedSize:
                            is_ok = False
                            notes.append(_mismatch_note(
                                e1.file_name, "CompressedSize",
                                e1._CompressedSize, e2._CompressedSize,
                                16, 0xFFFFFFFFFFFFFFFF))
                        if e1._UncompressedSize != e2._UncompressedSize:
                            is_ok = False
                            notes.append(_mismatch_note(
                                e1.file_name, "UncompressedSize",
                                e1._UncompressedSize, e2._UncompressedSize,
                                16, 0xFFFFFFFFFFFFFFFF))
                        if e1.compression_method != e2.compression_method:
                            is_ok = False
                            notes.append(_mismatch_note(
                                e1.file_name, "CompressionMethod",
                                e1.compression_method, e2.compression_method,
                                4, 0xFFFFFFFF))
                        if e1.crc != e2.crc:
                            is_ok = False
                            notes.append(_mismatch_note(
                                e1.file_name, "Crc32",
                                e1.crc, e2.crc,
                                4, 0xFFFFFFFF))

                        # found a match, so stop the inside loop
                        break

            zip2.dispose()
            zip2 = None

            if not is_ok and fixIfNecessary:
                new_file_name = os.path.splitext(os.path.basename(zipFileName))[0]
                new_file_name = f"{new_file_name}_fixed.zip"
                zip1.save(new_file_name)
        finally:
            if zip1 is not None:
                zip1.dispose()
            if zip2 is not None:
                zip2.dispose()

        # messages = notes; may or may not be empty
        if want_tuple:
            return is_ok, notes
        return is_ok

    @overload
    def extract_all(self, path: str, /) -> None: ...

    @overload
    def extract_all(self, path: str, extractExistingFile: ExtractExistingFileAction, /) -> None: ...

    def extract_all(self, path: str, extractExistingFile: ExtractExistingFileAction = ..., /) -> None:
        if extractExistingFile is not ...:
            self.extract_existing_file = extractExistingFile
        self.internal_extract_all(path, True)

    @property
    def extract_existing_file(self) -> ExtractExistingFileAction:
        return self._ZipFile__extract_existing_file

    @extract_existing_file.setter
    def extract_existing_file(self, value: ExtractExistingFileAction) -> None:
        self._ZipFile__extract_existing_file = value

    def finalize(self) -> None:
        # call Dispose with false.  Since we're in the
        # destructor call, the managed resources will be
        # disposed of anyways.
        self.dispose(False)

    @staticmethod
    def fix_zip_directory(zipFileName: str) -> None:
        from aspose.foundation.zip.zipfile import ZipFile

        with ZipFile() as zip_file:
            zip_file.full_scan = True
            zip_file.initialize(zipFileName)
            zip_file.save(zipFileName)

    @property
    def length_of_read_stream(self) -> int:
        if self._ZipFile__length_of_read_stream == -99:
            if self._ZipFile__read_stream_is_ours:
                self._ZipFile__length_of_read_stream = os.path.getsize(self._ZipFile__name)
            else:
                self._ZipFile__length_of_read_stream = -1
        return self._ZipFile__length_of_read_stream

    def on_add_completed(self) -> None:
        if self.add_progress:
            with self._ZipFile__LOCK:
                e = AddProgressEventArgs.completed(self.archive_name_for_event)
                for h in list(self.add_progress):
                    h(self, e)

    def on_add_started(self) -> None:
        if self.add_progress:
            with self._ZipFile__LOCK:
                e = AddProgressEventArgs.started(self.archive_name_for_event)
                for h in list(self.add_progress):
                    h(self, e)

    def on_extract_all_completed(self, path: str) -> None:
        if self.extract_progress:
            with self._ZipFile__LOCK:
                e = ExtractProgressEventArgs.extract_all_completed(self.archive_name_for_event, path)
                for h in list(self.extract_progress):
                    h(self, e)

    def on_extract_all_started(self, path: str) -> None:
        if self.extract_progress:
            with self._ZipFile__LOCK:
                e = ExtractProgressEventArgs.extract_all_started(self.archive_name_for_event, path)
                for h in list(self.extract_progress):
                    h(self, e)

    def on_extract_block(self, entry: ZipEntry, bytesWritten: int, totalBytesToWrite: int) -> bool:
        if self.extract_progress:
            with self._ZipFile__LOCK:
                e = ExtractProgressEventArgs.byte_update(
                    self.archive_name_for_event, entry, bytesWritten, totalBytesToWrite)
                for h in list(self.extract_progress):
                    h(self, e)
                if e.cancel:
                    self._ZipFile__extract_operation_canceled = True
        return self._ZipFile__extract_operation_canceled

    def on_extract_entry(self, current: int, before: bool, currentEntry: ZipEntry, path: str) -> None:
        if self.extract_progress:
            with self._ZipFile__LOCK:
                e = ExtractProgressEventArgs(
                    self.archive_name_for_event, before, len(self._ZipFile__entries),
                    current, currentEntry, path)
                for h in list(self.extract_progress):
                    h(self, e)
                if e.cancel:
                    self._ZipFile__extract_operation_canceled = True

    def on_extract_existing(self, entry: ZipEntry, path: str) -> bool:
        if self.extract_progress:
            with self._ZipFile__LOCK:
                e = ExtractProgressEventArgs.extract_existing(self.archive_name_for_event, entry, path)
                for h in list(self.extract_progress):
                    h(self, e)
                if e.cancel:
                    self._ZipFile__extract_operation_canceled = True
        return self._ZipFile__extract_operation_canceled

    def on_read_bytes(self, entry: ZipEntry) -> None:
        if self.read_progress:
            with self._ZipFile__LOCK:
                e = ReadProgressEventArgs.byte_update(
                    self.archive_name_for_event,
                    entry,
                    self.read_stream.tell(),
                    self.length_of_read_stream)
                for h in list(self.read_progress):
                    h(self, e)

    def on_save_block(self, entry: ZipEntry, bytesXferred: int, totalBytesToXfer: int) -> bool:
        if self.save_progress:
            with self._ZipFile__LOCK:
                e = SaveProgressEventArgs.byte_update(
                    self.archive_name_for_event, entry, bytesXferred, totalBytesToXfer)
                for h in list(self.save_progress):
                    h(self, e)
                if e.cancel:
                    self._ZipFile__save_operation_canceled = True
        return self._ZipFile__save_operation_canceled

    def on_single_entry_extract(self, entry: ZipEntry, path: str, before: bool) -> bool:
        if self.extract_progress:
            with self._ZipFile__LOCK:
                if before:
                    e = ExtractProgressEventArgs.before_extract_entry(
                        self.archive_name_for_event, entry, path)
                else:
                    e = ExtractProgressEventArgs.after_extract_entry(
                        self.archive_name_for_event, entry, path)
                for h in list(self.extract_progress):
                    h(self, e)
                if e.cancel:
                    self._ZipFile__extract_operation_canceled = True
        return self._ZipFile__extract_operation_canceled

    def on_zip_error_saving(self, entry: ZipEntry, exc: Exception) -> bool:
        if self.zip_error:
            with self._ZipFile__LOCK:
                e = ZipErrorEventArgs.saving(self.name, entry, exc)
                for h in list(self.zip_error):
                    h(self, e)
                if e.cancel:
                    self._ZipFile__save_operation_canceled = True
        return self._ZipFile__save_operation_canceled

    @property
    def relative_offset(self) -> int:
        return self.read_stream.tell() - self._ZipFile__origin_position

    def reset(self) -> None:
        from aspose.foundation.zip.zipfile import ZipFile

        if self._ZipFile__just_saved:
            # read in the just-saved zip archive
            x = ZipFile()
            x._ZipFile__name = self._ZipFile__name
            x.provisional_alternate_encoding = self.provisional_alternate_encoding
            ZipFile.read_into_instance(x)
            # copy the contents of the entries.
            # cannot just replace the entries - the app may be holding them
            for e1 in x:
                for e2 in self:
                    if e1.file_name == e2.file_name:
                        e2.copy_meta_data(e1)
            self._ZipFile__just_saved = False

    def to_string(self) -> str:
        name = self.name
        return "ZipFile/" + ('' if name is None else str(name))

    def internal_extract_all(self, path: str, overrideExtractExistingProperty: bool) -> None:
        header = self.verbose
        self._inExtractAll = True
        try:
            self.on_extract_all_started(path)

            n = 0
            for e in self._ZipFile__entries:
                if header:
                    writer = self.status_message_text_writer
                    writer.write_line(
                        f"\n{'Modified':<22} {'Size':<8} {'Ratio':>4}   {'Packed':<8}  Name")
                    writer.write_line("-" * 72)
                    header = False
                if self.verbose:
                    writer = self.status_message_text_writer
                    modified_text = DateTimeFormatting.format(
                        e.last_modified, "yyyy-MM-dd HH:mm:ss", None)
                    ratio_text = format(e.compression_ratio, ".0f")
                    writer.write_line(
                        f"{modified_text:<22} {str(e.uncompressed_size):<8} "
                        f"{ratio_text:>4}%   {str(e.compressed_size):<8} {e.file_name}")
                    if e.comment is not None and len(e.comment) > 0:
                        writer.write_line(f"  Comment: {e.comment}")
                e.password = self._Password  # this may be null
                self.on_extract_entry(n, True, e, path)
                if overrideExtractExistingProperty:
                    e.extract_existing_file = self.extract_existing_file
                e.extract(path)
                n += 1
                self.on_extract_entry(n, False, e, path)
                if self._ZipFile__extract_operation_canceled:
                    break

            # workitem 8264:
            # now, set times on directory entries, again.
            # The problem is, extracting a file changes the times on the parent
            # directory.  So after all files have been extracted, we have to
            # run through the directories again.
            for e in self._ZipFile__entries:
                # check if it is a directory
                if e.is_directory or e.file_name.endswith("/"):
                    if e.file_name.startswith("/"):
                        output_file = os.path.join(path, e.file_name[1:])
                    else:
                        output_file = os.path.join(path, e.file_name)

                    e.set_times(output_file, False)

            self.on_extract_all_completed(path)
        finally:
            self._inExtractAll = False
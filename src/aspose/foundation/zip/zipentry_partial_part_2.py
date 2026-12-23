from __future__ import annotations
import os
import typing

from dotnet.exceptions import IOException
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip import badstateexception
    from aspose.foundation.zip.enums import extractexistingfileaction
    from aspose.foundation.io import streamutil
    from aspose.foundation.common import zipexception
    from dotnet.encoding import streams
else:
    badstateexception = _lazy_import(globals(), 'badstateexception', 'aspose.foundation.zip', 'badstateexception')
    extractexistingfileaction = _lazy_import(globals(), 'extractexistingfileaction', 'aspose.foundation.zip.enums', 'extractexistingfileaction')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    zipexception = _lazy_import(globals(), 'zipexception', 'aspose.foundation.common', 'zipexception')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')


class ZipEntry_partial_part_2:
    @property
    def archive_stream(self) -> typing.IO[bytes]:
        if self._archiveStream is None and self._zipfile is not None:
            self._zipfile.reset()
            self._archiveStream = self._zipfile.read_stream
        return self._archiveStream

    def check_extract_existing_file(self, baseDir: str, TargetFile: str) -> int:
        loop = 0
        target = '' if TargetFile is None else TargetFile
        # returns: 0 == extract, 1 = don't, 2 = cancel
        while True:
            action = self.extract_existing_file
            if action == extractexistingfileaction.ExtractExistingFileAction.OverwriteSilently:
                if self._zipfile.verbose:
                    self._zipfile.status_message_text_writer.write_line(
                        f"the file {target} exists; deleting it...")
                self.really_delete(TargetFile)
                return 0
            elif action == extractexistingfileaction.ExtractExistingFileAction.DoNotOverwrite:
                if self._zipfile.verbose:
                    name = '' if self.file_name is None else self.file_name
                    self._zipfile.status_message_text_writer.write_line(
                        f"the file {name} exists; not extracting entry...")
                self.on_after_extract(baseDir)
                return 1
            elif action == extractexistingfileaction.ExtractExistingFileAction.InvokeExtractProgressEvent:
                if loop > 0:
                    raise zipexception.ZipException(f"The file {target} already exists.")
                self.on_extract_existing(baseDir)
                if self._ZipEntry__io_operation_canceled:
                    return 2
                # loop around
            else:
                # Throw, and the C# default, both throw
                raise zipexception.ZipException(f"The file {target} already exists.")
            loop += 1

    @property
    def file_data_position(self) -> int:
        if self._ZipEntry__FileDataPosition == -1:
            self.set_fdp_loh()
        return self._ZipEntry__FileDataPosition

    @property
    def length_of_header(self) -> int:
        if self._LengthOfHeader == 0:
            self.set_fdp_loh()
        return self._LengthOfHeader

    def on_after_extract(self, path: str) -> None:
        # When in the context of a ZipFile.ExtractAll, the events are generated from
        # the ZipFile method, not from within the ZipEntry instance.
        # Therefore we suppress the events originating from the ZipEntry method.
        if not self._zipfile._inExtractAll:
            self._zipfile.on_single_entry_extract(self, path, False)

    def on_before_extract(self, path: str) -> None:
        if not self._zipfile._inExtractAll:
            self._ZipEntry__io_operation_canceled = self._zipfile.on_single_entry_extract(
                self, path, True)

    def on_extract_existing(self, path: str) -> None:
        self._ZipEntry__io_operation_canceled = self._zipfile.on_extract_existing(self, path)

    @staticmethod
    def really_delete(fileName: str) -> None:
        # workitem 7881
        # reset ReadOnly bit if necessary
        if not os.access(fileName, os.W_OK):
            os.chmod(fileName, 0o666)

        os.remove(fileName)

    def reset_dir_entry(self) -> None:
        # __FileDataPosition is the position of the file data for an entry.
        # It is _RelativeOffsetOfLocalHeader + size of local header.

        # We cannot know the __FileDataPosition until we read the local
        # header.

        # You might think the local header is the same length as the record
        # in the central directory, but that's not necessarily the case.

        # Set to -1, to indicate we need to read this later.
        self._ZipEntry__FileDataPosition = -1

        # set _LengthOfHeader to 0, to indicate we need to read later.
        self._LengthOfHeader = 0

    def set_fdp_loh(self) -> None:
        # The value for FileDataPosition has not yet been set.
        # Therefore, seek to the local header, and figure the start of file data.
        # workitem 8098: ok (restore)
        orig_position = self.archive_stream.tell()
        try:
            # change for workitem 8098
            self._zipfile.seek_from_origin(self._RelativeOffsetOfLocalHeader)
        except IOException as exc1:
            file_name = '' if self.file_name is None else self.file_name
            offset = self._RelativeOffsetOfLocalHeader & 0xFFFFFFFFFFFFFFFF
            length = streams.length(self.archive_stream) & 0xFFFFFFFFFFFFFFFF
            description = (f"Exception seeking  entry({file_name}) "
                           f"offset(0x{offset:08X}) len(0x{length:08X})")
            raise badstateexception.BadStateException(description, exc1)

        block = [0] * 30

        streamutil.read(self.archive_stream, block, 0, len(block))

        # At this point we could verify the contents read from the local header
        # with the contents read from the central header.  We could, but don't need to.
        # So we won't.

        filename_length = ((block[26] + block[27] * 256 + 0x8000) & 0xFFFF) - 0x8000
        extra_field_length = ((block[28] + block[29] * 256 + 0x8000) & 0xFFFF) - 0x8000

        self.archive_stream.seek(filename_length + extra_field_length, os.SEEK_CUR)
        self._LengthOfHeader = (30 + extra_field_length + filename_length
                                + self.length_of_crypto_header_bytes)

        # workitem 8098: ok (arithmetic)
        self._ZipEntry__FileDataPosition = self._RelativeOffsetOfLocalHeader + self._LengthOfHeader

        # restore file position:
        # workitem 8098: ok (restore)
        self.archive_stream.seek(orig_position, os.SEEK_SET)
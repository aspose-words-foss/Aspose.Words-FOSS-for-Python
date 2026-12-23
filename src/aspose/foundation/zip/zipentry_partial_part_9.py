from __future__ import annotations
import os
import typing

from dotnet.exceptions import Exception
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from aspose.foundation.zip.badstateexception import BadStateException
    from aspose.foundation.zip.countingstream import CountingStream
    from aspose.foundation.zip.crccalculatorstream import CrcCalculatorStream
    from dotnet.encoding import streams
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.common.zip64option import Zip64Option
    from aspose.foundation.zip.enums.ziperroraction import ZipErrorAction
    from aspose.foundation.zip.enums.zipentrysource import ZipEntrySource
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    BadStateException = _lazy_import(globals(), 'BadStateException', 'aspose.foundation.zip.badstateexception', 'BadStateException')
    CountingStream = _lazy_import(globals(), 'CountingStream', 'aspose.foundation.zip.countingstream', 'CountingStream')
    CrcCalculatorStream = _lazy_import(globals(), 'CrcCalculatorStream', 'aspose.foundation.zip.crccalculatorstream', 'CrcCalculatorStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    Zip64Option = _lazy_import(globals(), 'Zip64Option', 'aspose.foundation.common.zip64option', 'Zip64Option')
    ZipErrorAction = _lazy_import(globals(), 'ZipErrorAction', 'aspose.foundation.zip.enums.ziperroraction', 'ZipErrorAction')
    ZipEntrySource = _lazy_import(globals(), 'ZipEntrySource', 'aspose.foundation.zip.enums.zipentrysource', 'ZipEntrySource')


class ZipEntry_partial_part_9:
    def copy_through_one_entry(self, outstream: typing.IO[bytes]) -> None:
        # Just read the entry from the existing input zipfile and write to the output.
        if self.length_of_header == 0:
            raise BadStateException("Bad header length.")

        input1 = CrcCalculatorStream(self.archive_stream)

        # is it necessary to re-stream metadata for this entry?
        need_recompute = (
            self._ZipEntry__metadata_changed
            or (self._ZipEntry__input_uses_zip_64
                and self._zipfile.use_zip_64_when_saving == Zip64Option.Never)
            or (not self._ZipEntry__input_uses_zip_64
                and self._zipfile.use_zip_64_when_saving == Zip64Option.Always)
        )
        if need_recompute:
            self.copy_through_with_recompute(outstream, input1)
        else:
            self.copy_through_with_no_change(outstream, input1)

        # zip64 housekeeping
        self._ZipEntry__entry_requires_zip_64 = (
            NullableBool.True_
            if (self._CompressedSize >= 0xFFFFFFFF
                or self._UncompressedSize >= 0xFFFFFFFF
                or self._RelativeOffsetOfLocalHeader >= 0xFFFFFFFF)
            else NullableBool.False_
        )
        self._ZipEntry__output_uses_zip_64 = (
            NullableBool.True_
            if (self._zipfile._zip64 == Zip64Option.Always
                or self._ZipEntry__entry_requires_zip_64 == NullableBool.True_)
            else NullableBool.False_
        )

    def copy_through_with_no_change(self, outstream: typing.IO[bytes], input1: CrcCalculatorStream) -> None:
        bytes_ = [0] * self.buffer_size
        self._zipfile.seek_from_origin(self._RelativeOffsetOfLocalHeader)
        if self._ZipEntry__total_entry_size == 0:
            self._ZipEntry__total_entry_size = (
                self._LengthOfHeader + self._CompressedFileDataSize + self._LengthOfTrailer
            )
        counter = outstream if isinstance(outstream, CountingStream) else None
        self._RelativeOffsetOfLocalHeader = (
            counter.bytes_written if counter is not None else outstream.tell()
        )
        remaining = self._ZipEntry__total_entry_size
        while remaining > 0:
            chunk = len(bytes_) if remaining > len(bytes_) else int(remaining)
            n = input1.read(bytes_, 0, chunk)
            streams.write(outstream, bytes_, 0, n)
            remaining -= n
            self.on_write_block(input1.total_bytes_slurped, self._ZipEntry__total_entry_size)
            if self._ZipEntry__io_operation_canceled:
                break

    def copy_through_with_recompute(self, outstream: typing.IO[bytes], input1: CrcCalculatorStream) -> None:
        bytes_ = [0] * self.buffer_size
        input_ = self.archive_stream
        orig_relative_offset_of_header = self._RelativeOffsetOfLocalHeader
        orig_length_of_header = self.length_of_header
        self.write_header(outstream, 0)
        if not self.file_name.endswith("/"):
            pos = orig_relative_offset_of_header + orig_length_of_header
            pos -= self.length_of_crypto_header_bytes
            self._LengthOfHeader += self.length_of_crypto_header_bytes
            self._zipfile.seek_from_origin(pos)
            remaining = self._CompressedSize
            while remaining > 0:
                chunk = len(bytes_) if remaining > len(bytes_) else int(remaining)
                n = input1.read(bytes_, 0, chunk)
                streams.write(outstream, bytes_, 0, n)
                remaining -= n
                self.on_write_block(input1.total_bytes_slurped, self._CompressedSize)
                if self._ZipEntry__io_operation_canceled:
                    break
            if (self._BitField & 0x0008) == 0x0008:
                size = 16
                if self._ZipEntry__input_uses_zip_64:
                    size += 8
                descriptor = [0] * size
                streamutil.read(input_, descriptor, 0, size)
                if (self._ZipEntry__input_uses_zip_64
                        and self._zipfile.use_zip_64_when_saving == Zip64Option.Never):
                    streams.write(outstream, descriptor, 0, 8)
                    if self._CompressedSize > 0xFFFFFFFF:
                        raise InvalidOperationException("ZIP64 is required")
                    streams.write(outstream, descriptor, 8, 4)
                    if self._UncompressedSize > 0xFFFFFFFF:
                        raise InvalidOperationException("ZIP64 is required")
                    streams.write(outstream, descriptor, 16, 4)
                    self._LengthOfTrailer -= 8
                elif (not self._ZipEntry__input_uses_zip_64
                        and self._zipfile.use_zip_64_when_saving == Zip64Option.Always):
                    pad = [0] * 4
                    streams.write(outstream, descriptor, 0, 8)
                    streams.write(outstream, descriptor, 8, 4)
                    streams.write(outstream, pad, 0, 4)
                    streams.write(outstream, descriptor, 12, 4)
                    streams.write(outstream, pad, 0, 4)
                    self._LengthOfTrailer += 8
                else:
                    streams.write(outstream, descriptor, 0, size)
        self._ZipEntry__total_entry_size = (
            self._LengthOfHeader + self._CompressedFileDataSize + self._LengthOfTrailer
        )

    def on_write_block(self, bytesXferred: int, totalBytesToXfer: int) -> None:
        self._ZipEntry__io_operation_canceled = self._zipfile.on_save_block(
            self, bytesXferred, totalBytesToXfer)

    def on_zip_error_while_saving(self, e: Exception) -> None:
        self._ZipEntry__io_operation_canceled = self._zipfile.on_zip_error_saving(self, e)

    def write(self, s: typing.IO[bytes]) -> None:
        done = False
        while not done:
            if (self._Source == ZipEntrySource.ZipFile
                    and not self._ZipEntry__restream_required_on_save):
                self.copy_through_one_entry(s)
                return
            try:
                if self.is_directory:
                    self.write_header(s, 1)
                    self._ZipEntry__entry_requires_zip_64 = (
                        NullableBool.True_
                        if self._RelativeOffsetOfLocalHeader >= 0xFFFFFFFF
                        else NullableBool.False_
                    )
                    self._ZipEntry__output_uses_zip_64 = (
                        NullableBool.True_
                        if (self._zipfile._zip64 == Zip64Option.Always
                            or self._ZipEntry__entry_requires_zip_64 == NullableBool.True_)
                        else NullableBool.False_
                    )
                    return
                read_again = True
                n_cycles = 0
                while read_again:
                    n_cycles += 1
                    self.write_header(s, n_cycles)
                    self.emit_one(s)
                    if n_cycles > 1:
                        read_again = False
                    elif not s.seekable():
                        read_again = False
                    else:
                        read_again = self.want_read_again()
                    if read_again:
                        s.seek(self._RelativeOffsetOfLocalHeader, os.SEEK_SET)
                        streams.set_length(s, s.tell())
                        s1 = s if isinstance(s, CountingStream) else None
                        if s1 is not None:
                            s1.adjust(self._ZipEntry__total_entry_size)
                self._ZipEntry__skipped_during_save = False
                done = True
            except Exception as exc1:
                orig = self.zip_error_action
                loop = 0
                while True:
                    if self.zip_error_action == ZipErrorAction.Throw:
                        raise
                    if (self.zip_error_action == ZipErrorAction.Skip
                            or self.zip_error_action == ZipErrorAction.Retry):
                        if not s.seekable():
                            raise
                        p1 = s.tell()
                        s.seek(self._RelativeOffsetOfLocalHeader, os.SEEK_SET)
                        p2 = s.tell()
                        streams.set_length(s, s.tell())
                        s1 = s if isinstance(s, CountingStream) else None
                        if s1 is not None:
                            s1.adjust(p1 - p2)
                        if self.zip_error_action == ZipErrorAction.Skip:
                            writer = self._zipfile.status_message_text_writer
                            if writer is not None:
                                writer.write_line(
                                    "Skipping file {0} (exception: {1})".format(
                                        "" if self.local_file_name is None else str(self.local_file_name),
                                        exc1.to_string()))
                            self._ZipEntry__skipped_during_save = True
                            done = True
                        else:
                            self.zip_error_action = orig
                        break
                    if loop > 0:
                        raise
                    if self.zip_error_action == ZipErrorAction.InvokeErrorEvent:
                        self.on_zip_error_while_saving(exc1)
                        if self._ZipEntry__io_operation_canceled:
                            done = True
                            break
                    loop += 1

    def emit_one(self, outstream: typing.IO[bytes]) -> None:
        self.write_security_metadata(outstream)
        self.write_file_data(outstream)
        self._ZipEntry__total_entry_size = (
            self._LengthOfHeader + self._CompressedFileDataSize + self._LengthOfTrailer
        )
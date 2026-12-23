from __future__ import annotations

import io
import os
import typing
from typing import Any, Callable, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import TextWriter
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.zip.badstateexception import BadStateException
    from aspose.foundation.zip.countingstream import CountingStream
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.common.zip64option import Zip64Option
    from aspose.foundation.common.zipexception import ZipException
    from aspose.foundation.zip.zipprogresseventtype import ZipProgressEventType
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    TextWriter = _lazy_import(globals(), 'TextWriter', 'dotnet.encoding', 'TextWriter')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    BadStateException = _lazy_import(globals(), 'BadStateException', 'aspose.foundation.zip.badstateexception', 'BadStateException')
    CountingStream = _lazy_import(globals(), 'CountingStream', 'aspose.foundation.zip.countingstream', 'CountingStream')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    Zip64Option = _lazy_import(globals(), 'Zip64Option', 'aspose.foundation.common.zip64option', 'Zip64Option')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')
    ZipProgressEventType = _lazy_import(globals(), 'ZipProgressEventType', 'aspose.foundation.zip.zipprogresseventtype', 'ZipProgressEventType')


class ZipFile_partial_part_2:
    @overload
    @staticmethod
    def is_zip_file(fileName: str, /) -> bool: ...
    @overload
    @staticmethod
    def is_zip_file(fileName: str, testExtract: bool, /) -> bool: ...
    @overload
    @staticmethod
    def is_zip_file(stream: typing.IO[bytes], testExtract: bool, /) -> bool: ...
    @staticmethod
    def is_zip_file(fileName: str | typing.IO[bytes], testExtract: bool = ..., /) -> bool:
        if testExtract is ...:
            return ZipFile_partial_part_2.is_zip_file(fileName, False)
        if isinstance(fileName, str):
            result = False
            try:
                if not os.path.isfile(fileName):
                    return False
                with open(fileName, "rb") as s:
                    result = ZipFile_partial_part_2.is_zip_file(s, testExtract)
            except Exception:
                pass
            return result
        from aspose.foundation.zip.zipfile import ZipFile
        result = False
        try:
            if not fileName.readable():
                return False
            bit_bucket = io.BytesIO()
            with ZipFile.read(fileName, None, Encoding.get_encoding("IBM437")) as zip1:
                if testExtract:
                    for e in zip1:
                        if not e.is_directory:
                            e.extract(bit_bucket)
            result = True
        except Exception:
            pass
        return result

    @property
    def output_used_zip_64(self) -> NullableBool:
        return self._ZipFile__output_uses_zip_64

    @overload
    @staticmethod
    def read(fileName: str, /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(fileName: str, readProgress: Callable[[Any, Any], None], /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(fileName: str, statusMessageWriter: TextWriter, /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(fileName: str, statusMessageWriter: TextWriter, readProgress: Callable[[Any, Any], None], /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(fileName: str, encoding: Encoding, /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(fileName: str, encoding: Encoding, readProgress: Callable[[Any, Any], None], /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(fileName: str, statusMessageWriter: TextWriter, encoding: Encoding, /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(fileName: str, statusMessageWriter: TextWriter, encoding: Encoding, readProgress: Callable[[Any, Any], None], /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(zipStream: typing.IO[bytes], /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(zipStream: typing.IO[bytes], readProgress: Callable[[Any, Any], None], /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(zipStream: typing.IO[bytes], statusMessageWriter: TextWriter, /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(zipStream: typing.IO[bytes], statusMessageWriter: TextWriter, readProgress: Callable[[Any, Any], None], /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(zipStream: typing.IO[bytes], encoding: Encoding, /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(zipStream: typing.IO[bytes], encoding: Encoding, readProgress: Callable[[Any, Any], None], /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(zipStream: typing.IO[bytes], statusMessageWriter: TextWriter, encoding: Encoding, /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(zipStream: typing.IO[bytes], statusMessageWriter: TextWriter, encoding: Encoding, readProgress: Callable[[Any, Any], None], /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(buffer: list[int], /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(buffer: list[int], statusMessageWriter: TextWriter, /) -> ZipFile: ...
    @overload
    @staticmethod
    def read(buffer: list[int], statusMessageWriter: TextWriter, encoding: Encoding, /) -> ZipFile: ...
    @staticmethod
    def read(fileName: str | typing.IO[bytes] | list[int], readProgress: Callable[[Any, Any], None] | TextWriter | Encoding = ..., encoding: Callable[[Any, Any], None] | Encoding = ..., readProgress_4: Callable[[Any, Any], None] = ..., /) -> ZipFile:
        from aspose.foundation.zip.zipfile import ZipFile
        status = None
        provisional = ZipFile.DefaultEncoding
        progress = None
        for extra in (readProgress, encoding, readProgress_4):
            if extra is ... or extra is None:
                continue
            if isinstance(extra, TextWriter):
                status = extra
            elif isinstance(extra, Encoding):
                provisional = extra
            else:
                progress = extra
        if isinstance(fileName, str):
            zf = ZipFile()
            zf._ZipFile__provisional_alternate_encoding = provisional
            zf._ZipFile__status_message_text_writer = status
            zf._ZipFile__name = fileName
            if progress is not None:
                zf.read_progress.append(progress)
            if zf.verbose:
                zf._ZipFile__status_message_text_writer.write_line("reading from " + fileName + "...")
            try:
                ZipFile.read_into_instance(zf)
                zf._ZipFile__file_already_exists = True
            except Exception as e1:
                raise ZipException(fileName + " could not be read", e1) from e1
            return zf
        if isinstance(fileName, list):
            zf = ZipFile()
            zf._ZipFile__status_message_text_writer = status
            zf._ZipFile__provisional_alternate_encoding = provisional
            zf._ZipFile__readstream = MemoryStream(fileName)
            zf._ZipFile__read_stream_is_ours = True
            if zf.verbose:
                zf._ZipFile__status_message_text_writer.write_line("reading from byte[]...")
            ZipFile.read_into_instance(zf)
            return zf
        if fileName is None:
            raise ZipException("Cannot read.", ArgumentException("The stream must be non-null", "zipStream"))
        zf = ZipFile()
        zf._ZipFile__provisional_alternate_encoding = provisional
        if progress is not None:
            zf.read_progress.append(progress)
        zf._ZipFile__status_message_text_writer = status
        zf._ZipFile__readstream = fileName
        zf._ZipFile__read_stream_is_ours = False
        if zf.verbose:
            zf._ZipFile__status_message_text_writer.write_line("reading from stream...")
        ZipFile.read_into_instance(zf)
        return zf

    @overload
    def save(self) -> None: ...
    @overload
    def save(self, fileName: str, /) -> None: ...
    @overload
    def save(self, outputStream: typing.IO[bytes], /) -> None: ...
    def save(self, fileName: str | typing.IO[bytes] = ..., /) -> None:
        if fileName is not ...:
            if isinstance(fileName, str):
                if self._ZipFile__name is None:
                    self._ZipFile__writestream = None
                self._ZipFile__name = fileName
                if os.path.isdir(self._ZipFile__name):
                    raise ZipException("Bad Directory", ArgumentException("That name specifies an existing directory. Please specify a filename.", "fileName"))
                self._ZipFile__contents_changed = True
                self._ZipFile__file_already_exists = os.path.isfile(self._ZipFile__name)
            else:
                if not fileName.writable():
                    raise ArgumentException("The outputStream must be a writable stream.")
                self._ZipFile__name = None
                self._ZipFile__writestream = CountingStream(fileName)
                self._ZipFile__contents_changed = True
                self._ZipFile__file_already_exists = False
            self.save()
            return
        try:
            this_save_used_zip_64 = False
            self._ZipFile__save_operation_canceled = False
            self.on_save_started()

            if self.write_stream is None:
                raise BadStateException("You haven't specified where to save the zip.")

            if self._ZipFile__name is not None and self._ZipFile__name.endswith(".exe"):
                raise BadStateException("You specified an EXE for a plain zip file.")

            # check if modified, before saving.
            if not self._ZipFile__contents_changed:
                return

            if self.verbose:
                self.status_message_text_writer.write_line("saving....")

            # validate the number of entries
            if len(self._ZipFile__entries) >= 0xFFFF and self._zip64 == Zip64Option.Never:
                raise ZipException("The number of entries is 65535 or greater. Consider setting the Zip64Mode save option.")

            # write an entry in the zip for each file
            n = 0
            for e in self._ZipFile__entries:
                self.on_save_entry(n, e, True)
                e.write(self.write_stream)
                if self._ZipFile__save_operation_canceled:
                    break
                e._zipfile = self
                n += 1
                self.on_save_entry(n, e, False)
                if self._ZipFile__save_operation_canceled:
                    break

                if e.included_in_most_recent_save:
                    this_save_used_zip_64 = this_save_used_zip_64 or (e.output_used_zip_64 == NullableBool.True_)

            if self._ZipFile__save_operation_canceled:
                return

            self.write_central_directory_structure(self.write_stream)

            self.on_save_event(ZipProgressEventType.Saving_AfterSaveTempArchive)

            self._ZipFile__has_been_saved = True
            self._ZipFile__contents_changed = False

            this_save_used_zip_64 = this_save_used_zip_64 or self._ZipFile__need_zip_64_central_directory
            self._ZipFile__output_uses_zip_64 = NullableBool.True_ if this_save_used_zip_64 else NullableBool.False_

            # do the rename as necessary
            if self._ZipFile__temporary_file_name is not None and self._ZipFile__name is not None:
                # _temporaryFileName may remain null if we are writing to a stream.
                # only close the stream if there is a file behind it.
                self.write_stream.close()
                self._ZipFile__writestream = None

                if self._ZipFile__save_operation_canceled:
                    return

                if self._ZipFile__file_already_exists and self._ZipFile__readstream is not None:
                    # This means we opened and read a zip file.
                    # If we are now saving to the same file, we need to close the
                    # orig file, first.
                    self._ZipFile__readstream.close()
                    self._ZipFile__readstream = None

                if self._ZipFile__file_already_exists:
                    # Delete + Move pair, as in the original.
                    if os.path.exists(self._ZipFile__name):
                        os.remove(self._ZipFile__name)
                    self.on_save_event(ZipProgressEventType.Saving_BeforeRenameTempArchive)
                    os.rename(self._ZipFile__temporary_file_name, self._ZipFile__name)
                    self.on_save_event(ZipProgressEventType.Saving_AfterRenameTempArchive)
                else:
                    os.rename(self._ZipFile__temporary_file_name, self._ZipFile__name)

                self._ZipFile__file_already_exists = True

            self.on_save_completed()
            self._ZipFile__just_saved = True
        finally:
            # workitem 5043
            self.cleanup_after_save_operation()

        return

    @property
    def use_unicode_as_necessary(self) -> bool:
        return self._ZipFile__provisional_alternate_encoding is Encoding.get_encoding("UTF-8")

    @use_unicode_as_necessary.setter
    def use_unicode_as_necessary(self, value: bool) -> None:
        from aspose.foundation.zip.zipfile import ZipFile
        self._ZipFile__provisional_alternate_encoding = Encoding.get_encoding("UTF-8") if value else ZipFile.DefaultEncoding
from __future__ import annotations

import os
import typing
from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import StreamWriter
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import FileNotFoundException
    from dotnet.exceptions import InvalidOperationException
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    StreamWriter = _lazy_import(globals(), 'StreamWriter', 'dotnet.encoding', 'StreamWriter')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    FileNotFoundException = _lazy_import(globals(), 'FileNotFoundException', 'dotnet.exceptions', 'FileNotFoundException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

if TYPE_CHECKING:
    from aspose.foundation.zip.enums.addorupdateaction import AddOrUpdateAction
    from aspose.foundation.zip.enums.encryptionalgorithm import EncryptionAlgorithm
    from aspose.foundation.zip.rereadapprovalcallback import ReReadApprovalCallback
    from aspose.foundation.zip.wantcompressioncallback import WantCompressionCallback
    from aspose.foundation.zip.zipentry import ZipEntry
    from aspose.foundation.zip.enums.ziperroraction import ZipErrorAction


class ZipFile_partial_part_4:
    @overload
    def add_directory(self, directoryName: str, /) -> ZipEntry: ...
    @overload
    def add_directory(self, directoryName: str, directoryPathInArchive: str, /) -> ZipEntry: ...
    def add_directory(self, directoryName: str, directoryPathInArchive: str = ..., /) -> ZipEntry:
        from aspose.foundation.zip.enums.addorupdateaction import AddOrUpdateAction

        if directoryPathInArchive is ...:
            directoryPathInArchive = None
        return self.add_or_update_directory_impl(directoryName, directoryPathInArchive, AddOrUpdateAction.AddOnly)

    def add_directory_by_name(self, directoryNameInArchive: str) -> ZipEntry:
        from aspose.foundation.zip.zipentry import ZipEntry
        from aspose.foundation.zip.enums.zipentrysource import ZipEntrySource

        # add the directory itself.
        base_dir = ZipEntry.create(directoryNameInArchive, directoryNameInArchive)
        base_dir.mark_as_directory()
        base_dir._Source = ZipEntrySource.Stream
        base_dir._zipfile = self
        self.insure_unique_entry(base_dir)
        self._ZipFile__entries.append(base_dir)
        self.after_add_entry(base_dir)
        self._ZipFile__contents_changed = True
        return base_dir

    @overload
    def add_entry(self, fileName: str, directoryPathInArchive: str, content: str, /) -> ZipEntry: ...
    @overload
    def add_entry(self, fileName: str, directoryPathInArchive: str, content: str, encoding: Encoding, /) -> ZipEntry: ...
    @overload
    def add_entry(self, fileName: str, directoryPathInArchive: str, stream: typing.IO[bytes], /) -> ZipEntry: ...
    @overload
    def add_entry(self, fileName: str, directoryPathInArchive: str, byteContent: list[int], /) -> ZipEntry: ...
    def add_entry(self, fileName: str, directoryPathInArchive: str, content: str | typing.IO[bytes] | list[int], encoding: Encoding = ..., /) -> ZipEntry:
        from aspose.foundation.zip.zipentry import ZipEntry

        if isinstance(content, str):
            if encoding is ...:
                encoding = Encoding.default
            ms = MemoryStream()
            sw = StreamWriter(ms, encoding)
            sw.write(content)
            sw.flush()
            # reset to allow reading later
            ms.seek(0, os.SEEK_SET)
            return self.add_entry(fileName, directoryPathInArchive, ms)

        if content is None or isinstance(content, (list, bytes, bytearray, memoryview)):
            if content is None:
                raise ArgumentException("bad argument", "byteContent")
            ms = MemoryStream(content)
            return self.add_entry(fileName, directoryPathInArchive, ms)

        stream = content
        n = ZipEntry.name_in_archive(fileName, directoryPathInArchive)
        ze = ZipEntry.create(fileName, n, True, stream)
        ze.force_no_compression = self.force_no_compression
        ze.extract_existing_file = self.extract_existing_file
        ze.zip_error_action = self.zip_error_action
        ze.will_read_twice_on_inflation = self.will_read_twice_on_inflation
        ze.want_compression = self.want_compression
        ze.provisional_alternate_encoding = self.provisional_alternate_encoding
        ze._zipfile = self
        ze.encryption = self.encryption
        ze.password = self._Password
        ze.emit_times_in_windows_format_when_saving = self._ZipFile__emit_ntfs_times
        ze.emit_times_in_unix_format_when_saving = self._ZipFile__emit_unix_times
        if self.verbose:
            self.status_message_text_writer.write_line(f"adding {fileName}...")
        self.insure_unique_entry(ze)
        self._ZipFile__entries.append(ze)
        self.after_add_entry(ze)
        self._ZipFile__contents_changed = True
        return ze

    @overload
    def add_file(self, fileName: str, /) -> ZipEntry: ...
    @overload
    def add_file(self, fileName: str, directoryPathInArchive: str, /) -> ZipEntry: ...
    def add_file(self, fileName: str, directoryPathInArchive: str = ..., /) -> ZipEntry:
        from aspose.foundation.zip.zipentry import ZipEntry

        if directoryPathInArchive is ...:
            directoryPathInArchive = None
        name_in_archive = ZipEntry.name_in_archive(fileName, directoryPathInArchive)
        ze = ZipEntry.create(fileName, name_in_archive)
        ze.force_no_compression = self.force_no_compression
        ze.extract_existing_file = self.extract_existing_file
        ze.zip_error_action = self.zip_error_action
        ze.will_read_twice_on_inflation = self.will_read_twice_on_inflation
        ze.want_compression = self.want_compression
        ze.provisional_alternate_encoding = self.provisional_alternate_encoding
        ze._zipfile = self
        ze.encryption = self.encryption
        ze.password = self._Password
        ze.emit_times_in_windows_format_when_saving = self._ZipFile__emit_ntfs_times
        ze.emit_times_in_unix_format_when_saving = self._ZipFile__emit_unix_times
        if self.verbose:
            self.status_message_text_writer.write_line(f"adding {fileName}...")
        self.insure_unique_entry(ze)
        self._ZipFile__entries.append(ze)
        self.after_add_entry(ze)
        self._ZipFile__contents_changed = True
        return ze

    @overload
    def add_or_update_directory_impl(self, directoryName: str, rootDirectoryPathInArchive: str, action: AddOrUpdateAction, /) -> ZipEntry: ...
    @overload
    def add_or_update_directory_impl(self, directoryName: str, rootDirectoryPathInArchive: str, action: AddOrUpdateAction, level: int, /) -> ZipEntry: ...
    def add_or_update_directory_impl(self, directoryName: str, rootDirectoryPathInArchive: str, action: AddOrUpdateAction, level: int = ..., /) -> ZipEntry:
        from aspose.foundation.zip.enums.addorupdateaction import AddOrUpdateAction
        from aspose.foundation.zip.zipentry import ZipEntry

        if level is ...:
            if rootDirectoryPathInArchive is None:
                rootDirectoryPathInArchive = ""
            level = 0

        if self.verbose:
            self.status_message_text_writer.write_line(
                f"{'adding' if action == AddOrUpdateAction.AddOnly else 'Adding or updating'} {directoryName}..."
            )

        if level == 0:
            self.on_add_started()

        dir_for_entries = rootDirectoryPathInArchive
        base_dir = None

        if level > 0:
            f = len(directoryName)
            for _ in range(level):
                # LastIndexOfAny(chars, f - 1, f - 1) searches indices f - 1 down to 1
                idx = -1
                for k in range(f - 1, 0, -1):
                    if directoryName[k] in "/\\":
                        idx = k
                        break
                f = idx
            dir_for_entries = directoryName[f + 1:]
            dir_for_entries = os.path.join(rootDirectoryPathInArchive, dir_for_entries)

        # if not top level, or if the root is non-empty, then explicitly add the directory
        if level > 0 or rootDirectoryPathInArchive != "":
            base_dir = ZipEntry.create(directoryName, dir_for_entries)
            base_dir.provisional_alternate_encoding = self.provisional_alternate_encoding  # workitem 6410
            base_dir.mark_as_directory()
            base_dir._zipfile = self

            # check for uniqueness:
            e = self[base_dir.file_name]
            if e is None:
                self._ZipFile__entries.append(base_dir)
                self._ZipFile__contents_changed = True
            dir_for_entries = base_dir.file_name

        filenames = [
            os.path.join(directoryName, n)
            for n in os.listdir(directoryName)
            if os.path.isfile(os.path.join(directoryName, n))
        ]

        # add the files:
        for filename in filenames:
            if action == AddOrUpdateAction.AddOnly:
                self.add_file(filename, dir_for_entries)
            else:
                self.update_file(filename, dir_for_entries)

        # add the subdirectories:
        dirnames = [
            os.path.join(directoryName, n)
            for n in os.listdir(directoryName)
            if os.path.isdir(os.path.join(directoryName, n))
        ]
        for sub in dirnames:
            self.add_or_update_directory_impl(sub, rootDirectoryPathInArchive, action, level + 1)

        if level == 0:
            self.on_add_completed()

        return base_dir

    @property
    def emit_times_in_unix_format_when_saving(self) -> bool:
        return self._ZipFile__emit_unix_times

    @emit_times_in_unix_format_when_saving.setter
    def emit_times_in_unix_format_when_saving(self, value: bool) -> None:
        self._ZipFile__emit_unix_times = value

    @property
    def emit_times_in_windows_format_when_saving(self) -> bool:
        return self._ZipFile__emit_ntfs_times

    @emit_times_in_windows_format_when_saving.setter
    def emit_times_in_windows_format_when_saving(self, value: bool) -> None:
        self._ZipFile__emit_ntfs_times = value

    @property
    def encryption(self) -> EncryptionAlgorithm:
        return self._ZipFile__encryption

    @encryption.setter
    def encryption(self, value: EncryptionAlgorithm) -> None:
        from aspose.foundation.zip.enums.encryptionalgorithm import EncryptionAlgorithm

        if value == EncryptionAlgorithm.Unsupported:
            raise InvalidOperationException("You may not set Encryption to that value.")
        self._ZipFile__encryption = value

    @property
    def force_no_compression(self) -> bool:
        return self._ZipFile__force_no_compression

    @force_no_compression.setter
    def force_no_compression(self, value: bool) -> None:
        self._ZipFile__force_no_compression = value

    def insure_unique_entry(self, ze1: ZipEntry) -> None:
        from aspose.foundation.zip.sharedutilities import SharedUtilities

        for ze2 in self._ZipFile__entries:
            if SharedUtilities.trim_volume_and_swap_slashes(ze1.file_name) == ze2.file_name:
                raise ArgumentException(f"The entry '{ze1.file_name}' already exists in the zip archive.")

    @overload
    def update_directory(self, directoryName: str, /) -> ZipEntry: ...
    @overload
    def update_directory(self, directoryName: str, directoryPathInArchive: str, /) -> ZipEntry: ...
    def update_directory(self, directoryName: str, directoryPathInArchive: str = ..., /) -> ZipEntry:
        from aspose.foundation.zip.enums.addorupdateaction import AddOrUpdateAction

        if directoryPathInArchive is ...:
            directoryPathInArchive = None
        return self.add_or_update_directory_impl(directoryName, directoryPathInArchive, AddOrUpdateAction.AddOrUpdate)

    @overload
    def update_entry(self, fileName: str, directoryPathInArchive: str, content: str, /) -> ZipEntry: ...
    @overload
    def update_entry(self, fileName: str, directoryPathInArchive: str, content: str, encoding: Encoding, /) -> ZipEntry: ...
    @overload
    def update_entry(self, fileName: str, directoryPathInArchive: str, stream: typing.IO[bytes], /) -> ZipEntry: ...
    @overload
    def update_entry(self, fileName: str, directoryPathInArchive: str, byteContent: list[int], /) -> ZipEntry: ...
    def update_entry(self, fileName: str, directoryPathInArchive: str, content: str | typing.IO[bytes] | list[int], encoding: Encoding = ..., /) -> ZipEntry:
        from aspose.foundation.zip.zipentry import ZipEntry

        key = ZipEntry.name_in_archive(fileName, directoryPathInArchive)
        if self[key] is not None:
            self.remove_entry(key)

        if encoding is ...:
            return self.add_entry(fileName, directoryPathInArchive, content)
        return self.add_entry(fileName, directoryPathInArchive, content, encoding)

    @overload
    def update_item(self, itemName: str, /) -> None: ...
    @overload
    def update_item(self, itemName: str, directoryPathInArchive: str, /) -> None: ...
    def update_item(self, itemName: str, directoryPathInArchive: str = ..., /) -> None:
        if directoryPathInArchive is ...:
            directoryPathInArchive = None
        if os.path.isfile(itemName):
            self.update_file(itemName, directoryPathInArchive)

        elif os.path.isdir(itemName):
            self.update_directory(itemName, directoryPathInArchive)

        else:
            raise FileNotFoundException(f"That file or directory ({itemName}) does not exist!")

    @property
    def want_compression(self) -> WantCompressionCallback:
        return self._ZipFile__want_compression

    @want_compression.setter
    def want_compression(self, value: WantCompressionCallback) -> None:
        self._ZipFile__want_compression = value

    @property
    def will_read_twice_on_inflation(self) -> ReReadApprovalCallback:
        return self._ZipFile__will_read_twice_on_inflation

    @will_read_twice_on_inflation.setter
    def will_read_twice_on_inflation(self, value: ReReadApprovalCallback) -> None:
        self._ZipFile__will_read_twice_on_inflation = value

    @property
    def zip_error_action(self) -> ZipErrorAction:
        return self._ZipFile__zip_error_action

    @zip_error_action.setter
    def zip_error_action(self, value: ZipErrorAction) -> None:
        self._ZipFile__zip_error_action = value
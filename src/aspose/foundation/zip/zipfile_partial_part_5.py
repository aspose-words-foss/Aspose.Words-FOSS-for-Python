from __future__ import annotations

import os
from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.compressionstrategy import CompressionStrategy
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.foundation.zip.enums.encryptionalgorithm import EncryptionAlgorithm
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.zip.sharedutilities import SharedUtilities
    from aspose.foundation.base.stringutil import equals_ignore_case
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    EncryptionAlgorithm = _lazy_import(globals(), 'EncryptionAlgorithm', 'aspose.foundation.zip.enums.encryptionalgorithm', 'EncryptionAlgorithm')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    SharedUtilities = _lazy_import(globals(), 'SharedUtilities', 'aspose.foundation.zip.sharedutilities', 'SharedUtilities')
    equals_ignore_case = _lazy_import(globals(), 'equals_ignore_case', 'aspose.foundation.base.stringutil', 'equals_ignore_case')

if TYPE_CHECKING:
    from aspose.foundation.zip.zipentry import ZipEntry


class ZipFile_partial_part_5:
    @overload
    def add_files(self, fileNames: list[str], /) -> None: ...
    @overload
    def add_files(self, fileNames: list[str], directoryPathInArchive: str, /) -> None: ...
    @overload
    def add_files(self, fileNames: list[str], preserveDirHierarchy: bool, directoryPathInArchive: str, /) -> None: ...
    def add_files(self, fileNames: list[str], directoryPathInArchive: str | bool = ..., directoryPathInArchive_3: str = ..., /) -> None:
        if isinstance(directoryPathInArchive, bool):
            preserve_dir_hierarchy = directoryPathInArchive
            directory_path_in_archive = directoryPathInArchive_3
        else:
            preserve_dir_hierarchy = False
            directory_path_in_archive = directoryPathInArchive
        if directory_path_in_archive is ...:
            directory_path_in_archive = None
        self.on_add_started()
        if preserve_dir_hierarchy:
            for f in fileNames:
                if directory_path_in_archive is not None:
                    dir_name = os.path.dirname(f)
                    if dir_name == "":
                        combined = directory_path_in_archive
                    else:
                        combined = os.path.join(directory_path_in_archive, dir_name)
                    s = SharedUtilities.normalize_path(combined)
                    self.add_file(f, s)
                else:
                    self.add_file(f, None)
        else:
            for f in fileNames:
                self.add_file(f, directory_path_in_archive)
        self.on_add_completed()

    @property
    def buffer_size(self) -> int:
        return self._ZipFile__buffer_size

    @buffer_size.setter
    def buffer_size(self, value: int) -> None:
        self._ZipFile__buffer_size = value

    @property
    def case_sensitive_retrieval(self) -> bool:
        return self._ZipFile__case_sensitive_retrieval

    @case_sensitive_retrieval.setter
    def case_sensitive_retrieval(self, value: bool) -> None:
        self._ZipFile__case_sensitive_retrieval = value

    @property
    def codec_buffer_size(self) -> int:
        return self._ZipFile__codec_buffer_size

    @codec_buffer_size.setter
    def codec_buffer_size(self, value: int) -> None:
        self._ZipFile__codec_buffer_size = value

    @property
    def count(self) -> int:
        return len(self._ZipFile__entries)

    @property
    def entries(self) -> list[ZipEntry]:
        return self._ZipFile__entries

    @property
    def entry_file_names(self) -> list[str]:
        foo: list[str] = []
        for e in self._ZipFile__entries:
            foo.append(e.file_name)
        return foo

    @property
    def flatten_folders_on_extract(self) -> bool:
        return self._ZipFile__flatten_folders_on_extract

    @flatten_folders_on_extract.setter
    def flatten_folders_on_extract(self, value: bool) -> None:
        self._ZipFile__flatten_folders_on_extract = value

    @staticmethod
    def library_version() -> tuple[int, int, int, int]:
        # The assembly version of the port's library build.
        return (1, 0, 0, 0)

    def notify_entry_changed(self) -> None:
        self._ZipFile__contents_changed = True

    @property
    def password(self) -> str:
        return self._Password

    @password.setter
    def password(self, value: str) -> None:
        self._Password = value
        if self._Password is None:
            self.encryption = EncryptionAlgorithm.None_
        elif self.encryption == EncryptionAlgorithm.None_:
            self.encryption = EncryptionAlgorithm.PkzipWeak

    @overload
    def remove_entry(self, entry: ZipEntry, /) -> None: ...
    @overload
    def remove_entry(self, fileName: str, /) -> None: ...
    def remove_entry(self, entry: ZipEntry | str, /) -> None:
        from aspose.foundation.zip.zipentry import ZipEntry as _ZipEntry

        if isinstance(entry, str):
            modified_name = _ZipEntry.name_in_archive(entry, None)
            e = self[modified_name]
            if e is None:
                raise ArgumentException("The entry you specified was not found in the zip archive.")
            self.remove_entry(e)
            return

        index = -1
        for i, item in enumerate(self._ZipFile__entries):
            if item is entry:
                index = i
                break
        if index < 0:
            raise ArgumentException("The entry you specified does not exist in the zip archive.")

        del self._ZipFile__entries[index]
        self._ZipFile__contents_changed = True

    @property
    def requires_zip_64(self) -> NullableBool:
        if len(self._ZipFile__entries) > 65534:
            return NullableBool.True_

        # If the archive has not been saved or its contents have changed,
        # it is not known whether ZIP64 is required.
        if not self._ZipFile__has_been_saved or self._ZipFile__contents_changed:
            return NullableBool.NotDefined

        # Whether ZIP64 is required is knowable.
        for e in self._ZipFile__entries:
            if e.requires_zip_64 == NullableBool.True_:
                return NullableBool.True_

        return NullableBool.False_

    @property
    def strategy(self) -> CompressionStrategy:
        return self._ZipFile__strategy

    @strategy.setter
    def strategy(self, value: CompressionStrategy) -> None:
        self._ZipFile__strategy = value

    @overload
    def update_file(self, fileName: str, /) -> ZipEntry: ...
    @overload
    def update_file(self, fileName: str, directoryPathInArchive: str, /) -> ZipEntry: ...
    def update_file(self, fileName: str, directoryPathInArchive: str = ..., /) -> ZipEntry:
        from aspose.foundation.zip.zipentry import ZipEntry as _ZipEntry

        if directoryPathInArchive is ...:
            directoryPathInArchive = None
        # ideally this would all be transactional!
        key = _ZipEntry.name_in_archive(fileName, directoryPathInArchive)
        if self[key] is not None:
            self.remove_entry(key)
        return self.add_file(fileName, directoryPathInArchive)

    @overload
    def update_files(self, fileNames: list[str], /) -> None: ...
    @overload
    def update_files(self, fileNames: list[str], directoryPathInArchive: str, /) -> None: ...
    def update_files(self, fileNames: list[str], directoryPathInArchive: str = ..., /) -> None:
        if directoryPathInArchive is ...:
            directoryPathInArchive = None
        self.on_add_started()
        for f in fileNames:
            self.update_file(f, directoryPathInArchive)
        self.on_add_completed()

    def __getitem__(self, ix: int | str) -> ZipEntry:
        if isinstance(ix, int):
            if not (0 <= ix < len(self._ZipFile__entries)):
                raise ArgumentOutOfRangeException("index")
            return self._ZipFile__entries[ix]

        fileName = ix
        for e in self._ZipFile__entries:
            if self.case_sensitive_retrieval:
                # check for the file match with a case-sensitive comparison.
                if e.file_name == fileName:
                    return e
                # also check for equivalence
                if fileName.replace("\\", "/") == e.file_name:
                    return e
                if e.file_name.replace("\\", "/") == fileName:
                    return e

                # check for a difference only in trailing slash
                if e.file_name.endswith("/"):
                    file_name_no_slash = e.file_name.strip("/")
                    if file_name_no_slash == fileName:
                        return e
                    # also check for equivalence
                    if fileName.replace("\\", "/") == file_name_no_slash:
                        return e
                    if file_name_no_slash.replace("\\", "/") == fileName:
                        return e

            else:
                # check for the file match in a case-insensitive manner.
                if equals_ignore_case(e.file_name, fileName):
                    return e
                # also check for equivalence
                if equals_ignore_case(fileName.replace("\\", "/"), e.file_name):
                    return e
                if equals_ignore_case(e.file_name.replace("\\", "/"), fileName):
                    return e

                # check for a difference only in trailing slash
                if e.file_name.endswith("/"):
                    file_name_no_slash = e.file_name.strip("/")

                    if equals_ignore_case(file_name_no_slash, fileName):
                        return e
                    # also check for equivalence
                    if equals_ignore_case(fileName.replace("\\", "/"), file_name_no_slash):
                        return e
                    if equals_ignore_case(file_name_no_slash.replace("\\", "/"), fileName):
                        return e

        return None
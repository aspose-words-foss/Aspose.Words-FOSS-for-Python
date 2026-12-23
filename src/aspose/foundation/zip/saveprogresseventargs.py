from __future__ import annotations
from typing import overload

from aspose.foundation.zip.zipprogresseventargs import ZipProgressEventArgs
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.zipprogresseventtype import ZipProgressEventType
else:
    ZipProgressEventType = _lazy_import(globals(), 'ZipProgressEventType', 'aspose.foundation.zip.zipprogresseventtype', 'ZipProgressEventType')


class SaveProgressEventArgs(ZipProgressEventArgs):
    @overload
    def __init__(self, archiveName: str, before: bool, entriesTotal: int, entriesSaved: int, entry: 'ZipEntry', /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, archiveName: str, flavor: ZipProgressEventType, /) -> None: ...
    def __init__(self, archiveName: str = ..., before: bool | ZipProgressEventType = ..., entriesTotal: int = ..., entriesSaved: int = ..., entry: 'ZipEntry' = ..., /) -> None:
        # no arguments: base(); a flavor: base(archiveName, flavor); else the five-argument form
        self.__entries_saved: int = 0
        if before is ...:
            super().__init__()
        elif isinstance(before, ZipProgressEventType):
            super().__init__(archiveName, before)
        else:
            super().__init__(archiveName, ZipProgressEventType.Saving_BeforeWriteEntry if before else ZipProgressEventType.Saving_AfterWriteEntry)
            self.entries_total = entriesTotal
            self.current_entry = entry
            self.__entries_saved = entriesSaved

    @staticmethod
    def byte_update(archiveName: str, entry: 'ZipEntry', bytesXferred: int, totalBytes: int) -> 'SaveProgressEventArgs':
        x = SaveProgressEventArgs(archiveName, ZipProgressEventType.Saving_EntryBytesRead)
        x.archive_name = archiveName
        x.current_entry = entry
        x.bytes_transferred = bytesXferred
        x.total_bytes_to_transfer = totalBytes
        return x

    @staticmethod
    def completed(archiveName: str) -> 'SaveProgressEventArgs':
        x = SaveProgressEventArgs(archiveName, ZipProgressEventType.Saving_Completed)
        return x

    @property
    def entries_saved(self) -> int:
        return self.__entries_saved

    @staticmethod
    def started(archiveName: str) -> 'SaveProgressEventArgs':
        x = SaveProgressEventArgs(archiveName, ZipProgressEventType.Saving_Started)
        return x
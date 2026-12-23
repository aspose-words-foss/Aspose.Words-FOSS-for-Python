from __future__ import annotations
from typing import overload

from aspose.foundation.zip.zipprogresseventargs import ZipProgressEventArgs
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.zipprogresseventtype import ZipProgressEventType
else:
    ZipProgressEventType = _lazy_import(globals(), 'ZipProgressEventType', 'aspose.foundation.zip.zipprogresseventtype', 'ZipProgressEventType')


class ReadProgressEventArgs(ZipProgressEventArgs):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, archiveName: str, flavor: ZipProgressEventType, /) -> None: ...
    def __init__(self, archiveName: str = ..., flavor: ZipProgressEventType = ..., /) -> None:
        super().__init__(archiveName, flavor)

    @staticmethod
    def after(archiveName: str, entry: 'ZipEntry', entriesTotal: int) -> 'ReadProgressEventArgs':
        x = ReadProgressEventArgs(archiveName, ZipProgressEventType.Reading_AfterReadEntry)
        x.entries_total = entriesTotal
        x.current_entry = entry
        return x

    @staticmethod
    def before(archiveName: str, entriesTotal: int) -> 'ReadProgressEventArgs':
        x = ReadProgressEventArgs(archiveName, ZipProgressEventType.Reading_BeforeReadEntry)
        x.entries_total = entriesTotal
        return x

    @staticmethod
    def byte_update(archiveName: str, entry: 'ZipEntry', bytesXferred: int, totalBytes: int) -> 'ReadProgressEventArgs':
        x = ReadProgressEventArgs(archiveName, ZipProgressEventType.Reading_ArchiveBytesRead)
        x.current_entry = entry
        x.bytes_transferred = bytesXferred
        x.total_bytes_to_transfer = totalBytes
        return x

    @staticmethod
    def completed(archiveName: str) -> 'ReadProgressEventArgs':
        x = ReadProgressEventArgs(archiveName, ZipProgressEventType.Reading_Completed)
        return x

    @staticmethod
    def started(archiveName: str) -> 'ReadProgressEventArgs':
        x = ReadProgressEventArgs(archiveName, ZipProgressEventType.Reading_Started)
        return x
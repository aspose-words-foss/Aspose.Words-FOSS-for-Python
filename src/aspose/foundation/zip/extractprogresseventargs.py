from __future__ import annotations
from typing import overload

from aspose.foundation.zip.zipprogresseventargs import ZipProgressEventArgs
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.zipprogresseventtype import ZipProgressEventType
else:
    ZipProgressEventType = _lazy_import(globals(), 'ZipProgressEventType', 'aspose.foundation.zip.zipprogresseventtype', 'ZipProgressEventType')


class ExtractProgressEventArgs(ZipProgressEventArgs):
    @overload
    def __init__(self, archiveName: str, before: bool, entriesTotal: int, entriesExtracted: int, entry: 'ZipEntry', extractLocation: str, /) -> None: ...
    @overload
    def __init__(self, archiveName: str, flavor: ZipProgressEventType, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, archiveName: str = ..., before: 'bool | ZipProgressEventType' = ..., entriesTotal: int = ..., entriesExtracted: int = ..., entry: 'ZipEntry' = ..., extractLocation: str = ..., /) -> None:
        self.__entries_extracted: int = 0
        self.__target: str = None
        if isinstance(before, ZipProgressEventType):
            super().__init__(archiveName, before)
        elif before is ...:
            super().__init__()
        else:
            flavor = (ZipProgressEventType.Extracting_BeforeExtractEntry if before
                      else ZipProgressEventType.Extracting_AfterExtractEntry)
            super().__init__(archiveName, flavor)
            self.entries_total = entriesTotal
            self.current_entry = entry
            self.__entries_extracted = entriesExtracted
            self.__target = extractLocation

    @staticmethod
    def after_extract_entry(archiveName: str, entry: 'ZipEntry', extractLocation: str) -> 'ExtractProgressEventArgs':
        x = ExtractProgressEventArgs(archiveName, ZipProgressEventType.Extracting_AfterExtractEntry)
        x.current_entry = entry
        x.__target = extractLocation
        return x

    @staticmethod
    def before_extract_entry(archiveName: str, entry: 'ZipEntry', extractLocation: str) -> 'ExtractProgressEventArgs':
        x = ExtractProgressEventArgs(archiveName, ZipProgressEventType.Extracting_BeforeExtractEntry)
        x.current_entry = entry
        x.__target = extractLocation
        return x

    @staticmethod
    def byte_update(archiveName: str, entry: 'ZipEntry', bytesWritten: int, totalBytes: int) -> 'ExtractProgressEventArgs':
        x = ExtractProgressEventArgs(archiveName, ZipProgressEventType.Extracting_EntryBytesWritten)
        x.archive_name = archiveName
        x.current_entry = entry
        x.bytes_transferred = bytesWritten
        x.total_bytes_to_transfer = totalBytes
        return x

    @property
    def entries_extracted(self) -> int:
        return self.__entries_extracted

    @staticmethod
    def extract_all_completed(archiveName: str, extractLocation: str) -> 'ExtractProgressEventArgs':
        x = ExtractProgressEventArgs(archiveName, ZipProgressEventType.Extracting_AfterExtractAll)
        x.__target = extractLocation
        return x

    @staticmethod
    def extract_all_started(archiveName: str, extractLocation: str) -> 'ExtractProgressEventArgs':
        x = ExtractProgressEventArgs(archiveName, ZipProgressEventType.Extracting_BeforeExtractAll)
        x.__target = extractLocation
        return x

    @staticmethod
    def extract_existing(archiveName: str, entry: 'ZipEntry', extractLocation: str) -> 'ExtractProgressEventArgs':
        x = ExtractProgressEventArgs(archiveName, ZipProgressEventType.Extracting_ExtractEntryWouldOverwrite)
        x.current_entry = entry
        x.__target = extractLocation
        return x

    @property
    def extract_location(self) -> str:
        return self.__target
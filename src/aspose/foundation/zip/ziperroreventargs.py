from __future__ import annotations
from aspose.foundation.zip.zipprogresseventargs import ZipProgressEventArgs
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.zipentry import ZipEntry
    from aspose.foundation.zip.zipprogresseventtype import ZipProgressEventType
else:
    ZipProgressEventType = _lazy_import(globals(), 'ZipProgressEventType', 'aspose.foundation.zip.zipprogresseventtype', 'ZipProgressEventType')


class ZipErrorEventArgs(ZipProgressEventArgs):
    def __init__(self) -> None:
        super().__init__()
        self.__exc: Exception = None

    @property
    def exception(self) -> Exception:
        return self.__exc

    @property
    def file_name(self) -> str:
        return self.current_entry.local_file_name

    @staticmethod
    def saving(archiveName: str, entry: ZipEntry, exception: Exception) -> 'ZipErrorEventArgs':
        x = ZipErrorEventArgs()
        x.event_type = ZipProgressEventType.Error_Saving
        x.archive_name = archiveName
        x.current_entry = entry
        x.__exc = exception
        return x
from __future__ import annotations
from typing import overload

from aspose.foundation.zip.zipprogresseventargs import ZipProgressEventArgs
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.zipprogresseventtype import ZipProgressEventType
else:
    ZipProgressEventType = _lazy_import(globals(), 'ZipProgressEventType', 'aspose.foundation.zip.zipprogresseventtype', 'ZipProgressEventType')


class AddProgressEventArgs(ZipProgressEventArgs):
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, archiveName: str, flavor: ZipProgressEventType, /) -> None: ...

    def __init__(self, archiveName: str = ..., flavor: ZipProgressEventType = ..., /) -> None:
        if archiveName is ... and flavor is ...:
            super().__init__()
        else:
            super().__init__(archiveName, flavor)

    @staticmethod
    def after_entry(archiveName: str, entry: 'ZipEntry', entriesTotal: int) -> 'AddProgressEventArgs':
        x = AddProgressEventArgs(archiveName, ZipProgressEventType.Adding_AfterAddEntry)
        x.entries_total = entriesTotal
        x.current_entry = entry
        return x

    @staticmethod
    def completed(archiveName: str) -> 'AddProgressEventArgs':
        x = AddProgressEventArgs(archiveName, ZipProgressEventType.Adding_Completed)
        return x

    @staticmethod
    def started(archiveName: str) -> 'AddProgressEventArgs':
        x = AddProgressEventArgs(archiveName, ZipProgressEventType.Adding_Started)
        return x
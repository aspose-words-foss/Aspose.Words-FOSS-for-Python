from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.zipprogresseventtype import ZipProgressEventType
else:
    ZipProgressEventType = _lazy_import(globals(), 'ZipProgressEventType', 'aspose.foundation.zip.zipprogresseventtype', 'ZipProgressEventType')


class ZipProgressEventArgs:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, archiveName: str, flavor: ZipProgressEventType, /) -> None: ...
    def __init__(self, archiveName: str = ..., flavor: ZipProgressEventType = ..., /) -> None:
        self.__entries_total: int = 0
        self.__cancel: bool = False
        self.__latest_entry: "ZipEntry" = None
        self.__flavor: ZipProgressEventType = ZipProgressEventType(0)
        self.__archive_name: str = None
        self.__bytes_transferred: int = 0
        self.__total_bytes_to_transfer: int = 0
        if archiveName is not ...:
            self.__archive_name = archiveName
        if flavor is not ...:
            self.__flavor = flavor

    @property
    def archive_name(self) -> str:
        return self.__archive_name

    @archive_name.setter
    def archive_name(self, value: str) -> None:
        self.__archive_name = value

    @property
    def bytes_transferred(self) -> int:
        return self.__bytes_transferred

    @bytes_transferred.setter
    def bytes_transferred(self, value: int) -> None:
        self.__bytes_transferred = value

    @property
    def cancel(self) -> bool:
        return self.__cancel

    @cancel.setter
    def cancel(self, value: bool) -> None:
        self.__cancel = self.__cancel or value

    @property
    def current_entry(self) -> "ZipEntry":
        return self.__latest_entry

    @current_entry.setter
    def current_entry(self, value: "ZipEntry") -> None:
        self.__latest_entry = value

    @property
    def entries_total(self) -> int:
        return self.__entries_total

    @entries_total.setter
    def entries_total(self, value: int) -> None:
        self.__entries_total = value

    @property
    def event_type(self) -> ZipProgressEventType:
        return self.__flavor

    @event_type.setter
    def event_type(self, value: ZipProgressEventType) -> None:
        self.__flavor = value

    @property
    def total_bytes_to_transfer(self) -> int:
        return self.__total_bytes_to_transfer

    @total_bytes_to_transfer.setter
    def total_bytes_to_transfer(self, value: int) -> None:
        self.__total_bytes_to_transfer = value
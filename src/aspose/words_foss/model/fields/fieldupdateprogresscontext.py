from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldupdatingprogressargs import FieldUpdatingProgressArgs
    from aspose.words_foss.model.fields.ifieldupdatingprogresscallback import IFieldUpdatingProgressCallback
else:
    FieldUpdatingProgressArgs = _lazy_import(globals(), 'FieldUpdatingProgressArgs', 'aspose.words_foss.model.fields.fieldupdatingprogressargs', 'FieldUpdatingProgressArgs')


class FieldUpdateProgressContext:
    def __init__(self, callback: IFieldUpdatingProgressCallback, owner: object) -> None:
        self.__total: int = 0
        self.__updated: int = 0
        self.__has_changes: bool = False
        self.__owner: object = owner
        self.__callback: IFieldUpdatingProgressCallback = callback

    def notify_core(self, completed: bool) -> None:
        if self.__callback is None:
            return
        self.__callback.notify(FieldUpdatingProgressArgs(self.__total, self.__updated, completed))

    def notify_internal(self) -> None:
        if not self.__has_changes:
            return
        self.__has_changes = False
        self.notify_core(False)

    def on_field_to_be_updated(self) -> None:
        self.__total += 1
        self.__has_changes = True

    def on_field_updated(self) -> None:
        self.__updated += 1
        self.__has_changes = True

    def on_update_completed(self) -> None:
        self.notify_core(True)

    @property
    def owner(self) -> object:
        return self.__owner
from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fields.linksandreferences.ifieldautotextcode import IFieldAutoTextCode
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldautotextupdater import FieldAutoTextUpdater
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
else:
    FieldAutoTextUpdater = _lazy_import(globals(), 'FieldAutoTextUpdater', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldautotextupdater', 'FieldAutoTextUpdater')


class FieldAutoText(Field, IFieldAutoTextCode):
    __entry_name_argument_index: int = 0

    @property
    def entry_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__entry_name_argument_index)

    @entry_name.setter
    def entry_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__entry_name_argument_index, value)

    def update_core(self) -> FieldUpdateAction:
        return FieldAutoTextUpdater.update(self)
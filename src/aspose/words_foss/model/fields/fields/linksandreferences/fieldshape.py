from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldquoteupdater import FieldQuoteUpdater
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
else:
    FieldQuoteUpdater = _lazy_import(globals(), 'FieldQuoteUpdater', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldquoteupdater', 'FieldQuoteUpdater')


class FieldShape(Field):
    __text_argument_index: int = 0

    @property
    def text(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__text_argument_index)

    @text.setter
    def text(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__text_argument_index, value)

    def update_core(self) -> FieldUpdateAction:
        updater = FieldQuoteUpdater(self)
        return updater.update()
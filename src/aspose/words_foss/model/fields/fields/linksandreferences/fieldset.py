from __future__ import annotations

from aspose.words_foss.model.fields.field import Field
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionsetbookmarkvalue import FieldUpdateActionSetBookmarkValue
else:
    FieldUpdateActionSetBookmarkValue = _lazy_import(globals(), 'FieldUpdateActionSetBookmarkValue', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionsetbookmarkvalue', 'FieldUpdateActionSetBookmarkValue')


class FieldSet(Field):
    __bookmark_name_argument_index: int = 0
    __bookmark_text_argument_index: int = 1

    @property
    def bookmark_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__bookmark_name_argument_index)

    @bookmark_name.setter
    def bookmark_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__bookmark_name_argument_index, value)

    @property
    def bookmark_text(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__bookmark_text_argument_index)

    @bookmark_text.setter
    def bookmark_text(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__bookmark_text_argument_index, value)

    @property
    def bookmark_text_argument(self) -> FieldArgument:
        return self.field_code_cache.get_argument(self.__bookmark_text_argument_index)

    def update_core(self) -> FieldUpdateAction:
        return FieldUpdateActionSetBookmarkValue(self, self.bookmark_name, self.bookmark_text_argument)
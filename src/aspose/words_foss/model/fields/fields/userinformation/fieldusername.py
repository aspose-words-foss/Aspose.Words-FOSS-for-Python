from __future__ import annotations

from aspose.words_foss.model.fields.field import Field
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')


class FieldUserName(Field):
    __user_name_argument_index: int = 0
    __max_result_length: int = 55

    def update_core(self) -> FieldUpdateAction:
        if self.field_code_cache.has_argument(FieldUserName.__user_name_argument_index):
            result = self.user_name
        else:
            result = self.fetch_document().field_options.effective_user.name

        result = stringutil.truncate(result, FieldUserName.__max_result_length)

        return FieldUpdateActionApplyResult(self, result)

    @property
    def user_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldUserName.__user_name_argument_index)

    @user_name.setter
    def user_name(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldUserName.__user_name_argument_index, value)
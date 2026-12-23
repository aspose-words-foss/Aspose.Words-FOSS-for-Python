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


class FieldUserAddress(Field):
    __user_address_argument_index: int = 0
    __max_result_length: int = 255

    def update_core(self) -> FieldUpdateAction:
        if self.field_code_cache.has_argument(FieldUserAddress.__user_address_argument_index):
            result = self.user_address
        else:
            result = self.fetch_document().field_options.effective_user.address

        result = stringutil.truncate(result, FieldUserAddress.__max_result_length)

        return FieldUpdateActionApplyResult(self, result)

    @property
    def user_address(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldUserAddress.__user_address_argument_index)

    @user_address.setter
    def user_address(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldUserAddress.__user_address_argument_index, value)
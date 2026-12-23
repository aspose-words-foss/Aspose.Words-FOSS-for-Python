from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.linksandreferences import fielduserpromptingutil
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
else:
    fielduserpromptingutil = _lazy_import(globals(), 'fielduserpromptingutil', 'aspose.words_foss.model.fields.fields.linksandreferences', 'fielduserpromptingutil')


class FieldFillIn(Field, IFieldCodeTokenInfoProvider):
    @property
    def default_response(self) -> str:
        return fielduserpromptingutil.get_default_response(self)

    @default_response.setter
    def default_response(self, value: str) -> None:
        fielduserpromptingutil.set_default_response(self, value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        return fielduserpromptingutil.get_switch_type(switchName)

    @property
    def prompt_once_on_mail_merge(self) -> bool:
        return fielduserpromptingutil.get_prompt_once_on_mail_merge(self)

    @prompt_once_on_mail_merge.setter
    def prompt_once_on_mail_merge(self, value: bool) -> None:
        fielduserpromptingutil.set_prompt_once_on_mail_merge(self, value)

    @property
    def prompt_text(self) -> str:
        return fielduserpromptingutil.get_prompt_text(self)

    @prompt_text.setter
    def prompt_text(self, value: str) -> None:
        fielduserpromptingutil.set_prompt_text(self, value)

    def update_core(self) -> FieldUpdateAction:
        return fielduserpromptingutil.get_field_update_action(self)
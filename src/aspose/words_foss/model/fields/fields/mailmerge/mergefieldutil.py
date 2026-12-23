from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
else:
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')


def process_unused_field(field: Field, staticText: str) -> FieldUpdateAction:
    return FieldUpdateActionApplyResult(field, staticText)


def update_rule_field(field: Field, staticText: str) -> FieldUpdateAction:

    value = field.updater.data_providers.get_value(field)
    if value is None:
        return process_unused_field(field, staticText)

    if value.is_error:
        # I'm not sure if this is correct inserting an error message here, but it seems like
        # we have no another option.
        return FieldUpdateActionInsertErrorMessage(field, value.value_string)

    return None
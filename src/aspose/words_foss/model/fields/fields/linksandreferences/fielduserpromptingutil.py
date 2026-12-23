from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing import FieldUpdateActionDoNothing
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionsetbookmarkvalue import FieldUpdateActionSetBookmarkValue
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionDoNothing = _lazy_import(globals(), 'FieldUpdateActionDoNothing', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing', 'FieldUpdateActionDoNothing')
    FieldUpdateActionSetBookmarkValue = _lazy_import(globals(), 'FieldUpdateActionSetBookmarkValue', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionsetbookmarkvalue', 'FieldUpdateActionSetBookmarkValue')

__prompt_once_on_mail_merge_switch: str = "\\o"
__default_response_switch: str = "\\d"


def create_wrong_field_type_exception() -> InvalidOperationException:
    return InvalidOperationException("Wrong field type for this operation.")


def get_default_response(field: Field) -> str:
    return field.field_code_cache.get_switch_argument_as_string(__default_response_switch)


@overload
def get_field_update_action(field: Field, /) -> FieldUpdateAction: ...
@overload
def get_field_update_action(field: Field, response: str, /) -> FieldUpdateAction: ...
def get_field_update_action(field: Field, response: str = ..., /) -> FieldUpdateAction:
    if response is ...:
        document = field.fetch_document()
        respondent = document.field_options.user_prompt_respondent
        if respondent is None:
            # If respondent is not specified, do not update the field for the backward compatibility.
            return FieldUpdateActionDoNothing(field)

        # Prompt the user to respond.
        response = respondent.respond(get_prompt_text(field), get_default_response(field))
        return get_field_update_action(field, response)

    # MS Word does not update the field in case when user skips the prompt
    # (i.e. presses "Cancel" button in prompt window).
    if response is None:
        return FieldUpdateActionDoNothing(field)

    if field.type_ == FieldType.FieldAsk:
        return FieldUpdateActionSetBookmarkValue(field, field.bookmark_name, response)
    elif field.type_ == FieldType.FieldFillIn:
        return FieldUpdateActionApplyResult(field, response)
    else:
        raise create_wrong_field_type_exception()


def get_prompt_once_on_mail_merge(field: Field) -> bool:
    return field.field_code_cache.has_switch(__prompt_once_on_mail_merge_switch)


def get_prompt_text(field: Field) -> str:
    return field.field_code_cache.get_argument_as_string(get_prompt_text_argument_index(field))


def get_prompt_text_argument_index(field: Field) -> int:
    if field.type_ == FieldType.FieldAsk:
        return 1
    elif field.type_ == FieldType.FieldFillIn:
        return 0
    else:
        raise create_wrong_field_type_exception()


def get_switch_type(switchName: str) -> FieldSwitchType:
    if switchName == __prompt_once_on_mail_merge_switch:
        return FieldSwitchType.Flag
    elif switchName == __default_response_switch:
        return FieldSwitchType.HasArgument
    else:
        return FieldSwitchType.Unknown


def set_default_response(field: Field, value: str) -> None:
    field.field_code_cache.set_switch(__default_response_switch, value)


def set_prompt_once_on_mail_merge(field: Field, value: bool) -> None:
    field.field_code_cache.set_switch(__prompt_once_on_mail_merge_switch, value)


def set_prompt_text(field: Field, text: str) -> None:
    field.field_code_cache.set_argument(get_prompt_text_argument_index(field), text)
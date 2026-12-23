from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext
    from aspose.words_foss.model.fields.formfields.textformfieldtype import TextFormFieldType
else:
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FieldUpdateContext = _lazy_import(globals(), 'FieldUpdateContext', 'aspose.words_foss.model.fields.update.fieldupdatecontext', 'FieldUpdateContext')
    TextFormFieldType = _lazy_import(globals(), 'TextFormFieldType', 'aspose.words_foss.model.fields.formfields.textformfieldtype', 'TextFormFieldType')


def disable_auto_update(context: FieldUpdateContext) -> None:
    context.is_auto_updatable_before_save = NullableBool.False_
    for child in context:
        disable_auto_update(child)


def enable_auto_update(context: FieldUpdateContext) -> None:
    context.is_auto_updatable_before_save = NullableBool.True_
    if context.has_parent_context:
        enable_auto_update(context.parent_context)


def enable_if_fields_auto_update(context: FieldUpdateContext) -> None:
    if context.field.type_ != FieldType.FieldIf:
        return

    # MS Word updates some nested IF fields (even if without auto-updatable child fields) in topmost IF field.
    # There are two kinds of nested IF fields:
    # - without own children fields in true and false result arguments (lets call them as "simple")
    # - with own children fields in true or false result arguments (lets call them as "complex")
    # MS Words stops to update nested IF fields at first "complex" field if it has any "simple" leading siblings.
    is_simple_child_found = False
    for child in context:
        if child.field.type_ != FieldType.FieldIf:
            continue

        is_simple_child = is_simple_if_field(child)
        if is_simple_child_found and not is_simple_child:
            break

        if is_simple_child:
            is_simple_child_found = True

        child.is_auto_updatable_before_save = NullableBool.True_


def ensure_update_before_save_state(context: FieldUpdateContext) -> None:

    if context.is_auto_updatable_before_save != NullableBool.NotDefined:
        return

    # 0. Marks field and all its descendants as not auto-updatable.
    disable_auto_update(context)

    # 1. Marks certain field types (like REF) as auto-updatable as well as all theirs ancestors.
    auto_updated_fields = extract_auto_updated_fields(context)
    if len(auto_updated_fields) == 0:
        return

    for field in auto_updated_fields:
        enable_auto_update(field)

    # 2. Marks some nested IF fields in topmost IF field.
    enable_if_fields_auto_update(context)


def extract_auto_updated_fields(context: FieldUpdateContext) -> list[FieldUpdateContext]:
    result: list[FieldUpdateContext] = []
    for child in context:
        result.extend(extract_auto_updated_fields(child))

        if is_field_updated_before_save(child.field):
            result.append(child)

    return result


@overload
def is_field_updated_before_save(context: FieldUpdateContext, /) -> bool: ...
@overload
def is_field_updated_before_save(field: Field, /) -> bool: ...
def is_field_updated_before_save(context: FieldUpdateContext | Field, /) -> bool:
    if not isinstance(context, FieldUpdateContext):
        field = context
        if field.is_in_header_footer:
            return is_updated_before_save_in_header(field.type_)
        return is_updated_before_save_in_body(field)

    if is_field_updated_before_save(context.field):
        return True

    # For now considers only fields in main story.
    if context.field.is_in_header_footer:
        return False

    ensure_update_before_save_state(context.topmost_parent_context_or_self)

    return context.is_auto_updatable_before_save == NullableBool.True_


def is_simple_if_field(context: FieldUpdateContext) -> bool:

    field_if = context.field
    true_result_argument = field_if.true_result_argument
    false_result_argument = field_if.false_result_argument

    for child in context:
        if child.is_auto_updatable_before_save == NullableBool.True_:
            continue

        if child.parent_argument is true_result_argument:
            return False

        if child.parent_argument is false_result_argument:
            return False

    return True


@overload
def is_updated_before_save_in_body(field: Field, /) -> bool: ...
@overload
def is_updated_before_save_in_body(textInputType: TextFormFieldType, /) -> bool: ...
def is_updated_before_save_in_body(field: Field | TextFormFieldType, /) -> bool:
    if isinstance(field, TextFormFieldType):
        return field in (TextFormFieldType.CurrentDate, TextFormFieldType.CurrentTime)

    field_type = field.type_
    if field_type in (
        FieldType.FieldAsk,
        FieldType.FieldBarcode,
        FieldType.FieldData,
        FieldType.FieldDate,
        FieldType.FieldDDEAuto,
        FieldType.FieldDisplayBarcode,
        FieldType.FieldMergeBarcode,
        FieldType.FieldEquation,
        FieldType.FieldSaveDate,
        FieldType.FieldSection,
        FieldType.FieldSet,
        FieldType.FieldTime,
        FieldType.FieldNoteRef,
        FieldType.FieldNumPages,
        FieldType.FieldPage,
        FieldType.FieldPageRef,
        FieldType.FieldPrintDate,
        FieldType.FieldRef,
        FieldType.FieldSectionPages,
        FieldType.FieldSequence,
        FieldType.FieldStyleRef,
    ):
        return True

    if field_type == FieldType.FieldFormTextInput:
        form_field = field.start.form_field
        if form_field is None:
            return False

        return is_updated_before_save_in_body(form_field.text_input_type)

    return False


def is_updated_before_save_in_header(fieldType: FieldType) -> bool:
    return fieldType in (
        FieldType.FieldAsk,
        FieldType.FieldBarcode,
        FieldType.FieldData,
        FieldType.FieldDate,
        FieldType.FieldDDEAuto,
        FieldType.FieldDisplayBarcode,
        FieldType.FieldMergeBarcode,
        FieldType.FieldEquation,
        FieldType.FieldFormTextInput,
        FieldType.FieldFormula,
        FieldType.FieldNoteRef,
        FieldType.FieldNumPages,
        FieldType.FieldPage,
        FieldType.FieldPageRef,
        FieldType.FieldSaveDate,
        FieldType.FieldSection,
        FieldType.FieldSectionPages,
        FieldType.FieldSequence,
        FieldType.FieldSet,
        FieldType.FieldStyleRef,
        FieldType.FieldTime,
        FieldType.FieldIf,
        FieldType.FieldAddin,
        FieldType.FieldAuthor,
        FieldType.FieldAutoText,
        FieldType.FieldComments,
        FieldType.FieldCompare,
        FieldType.FieldCreateDate,
        FieldType.FieldDocProperty,
        FieldType.FieldDocVariable,
        FieldType.FieldEditTime,
        FieldType.FieldFileName,
        FieldType.FieldFillIn,
        FieldType.FieldGlossary,
        FieldType.FieldGreetingLine,
        FieldType.FieldInfo,
        FieldType.FieldKeyword,
        FieldType.FieldLastSavedBy,
        FieldType.FieldNumChars,
        FieldType.FieldNumWords,
        FieldType.FieldPrintDate,
        FieldType.FieldQuote,
        FieldType.FieldRef,
        FieldType.FieldRevisionNum,
        FieldType.FieldShape,
        FieldType.FieldSubject,
        FieldType.FieldTemplate,
        FieldType.FieldTitle,
        FieldType.FieldUserAddress,
        FieldType.FieldUserInitials,
        FieldType.FieldUserName,
    )
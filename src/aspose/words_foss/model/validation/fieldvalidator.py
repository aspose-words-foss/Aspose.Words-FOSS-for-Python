from __future__ import annotations
from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.document.saveformat import SaveFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.collections import stackextension
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldreplacer import FieldReplacer
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.fields.other.fieldunknown import FieldUnknown
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    Field = _lazy_import(globals(), 'Field', 'aspose.words_foss.model.fields.field', 'Field')
    FieldBundle = _lazy_import(globals(), 'FieldBundle', 'aspose.words_foss.model.fields.nodes.fieldbundle', 'FieldBundle')
    FieldReplacer = _lazy_import(globals(), 'FieldReplacer', 'aspose.words_foss.model.fields.fieldreplacer', 'FieldReplacer')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class FieldValidator:
    def __init__(self, warningCallback: IWarningCallback, saveFormat: SaveFormat) -> None:
        self.__save_format: SaveFormat = saveFormat
        self.__warning_callback: IWarningCallback = warningCallback
        self.__field_chars: list[FieldChar] = []
        self.__form_field_validation_counter: int = 0

    def determine_field_type(self, bundle: FieldBundle) -> None:
        bundle.determine_field_type()

        if self.__save_format != SaveFormat.Doc:
            return

        if bundle.field_type != FieldType.FieldNone:
            return

        field: FieldUnknown = bundle.get_field()
        if not field.is_bookmark_ref():
            return

        bundle.field_type = FieldType.FieldRefNoKeyword

    def need_replace_with_result(self, fieldChar: FieldChar) -> bool:
        # WORDSNET-21460 Replace "Bibliography" field with it's result.
        # DS: Strange behavior, but the Word replaces problematic field with the result while saving to DOC/WML.
        # It's better to do it in writers and do not change the model. But lets postpone for a while.
        if fieldChar.field_type != FieldType.FieldBibliography:
            return False

        if self.__save_format == SaveFormat.Doc or self.__save_format == SaveFormat.WordML:
            return True
        return False

    def pop_field_bundle_safe(self) -> FieldBundle:
        field_end = stackextension.pop_if_instance_of(self.__field_chars, FieldEnd)
        field_separator = stackextension.pop_if_instance_of(self.__field_chars, FieldSeparator)
        field_start = stackextension.pop_if_instance_of(self.__field_chars, FieldStart)

        return FieldBundle(field_start, field_separator, field_end)

    def remove_cross_story_field_nodes(self, bundle: FieldBundle) -> None:
        # WORDSNET-7641 Field starts in header and ends in body which causes Office Validator complains.
        # AM. It seems that field must not go outside header/footer.
        # Because it's just assumption type is limited to FieldType.None as it is in problematic document.
        # andrnosk: WORDSNET-7910 One more problematic document with FieldType.FieldPage.
        # WORDSNET-7913 Lets do this correction for any field type.
        start_story = bundle.start.get_story_ancestor(NodeType.Any)

        # WORDSNET-23439 Document contains field which spreads for two shapes.
        if (start_story.node_type != NodeType.HeaderFooter) and (start_story.node_type != NodeType.Shape):
            return

        end_story = bundle.end.get_story_ancestor(NodeType.Any)
        if start_story is end_story:
            return

        self.warn(WarningType.DataLoss, WarningSource.Validator,
                  warningstrings.FieldValidatorDifferentStoriesField)
        bundle.remove_field_nodes()

    def visit_document_end(self) -> None:
        # One situation when we can have some field chars in the stack is when a field did not have a field end.
        while len(self.__field_chars) > 0:
            bundle = self.pop_field_bundle_safe()

            start = bundle.start
            separator = bundle.separator
            end = bundle.end

            if (start is not None) and (end is None):
                # Field has no end. Mmm what should we do.
                if start.field_type != FieldType.FieldNone:
                    # If field type is valid, there is a possibility we can correct the field.
                    # Let's insert an end node. The most difficult question is where to insert.
                    # Let's insert it at the end of the separator or start node's parent.
                    # Hit by TestDefect12929.
                    has_separator = separator is not None
                    if has_separator:
                        parent = separator.parent_node
                    else:
                        parent = start.first_non_markup_parent_node
                    end = FieldEnd(start.document,
                                   attrcollectionextension.clone(start.run_pr),
                                   start.field_type,
                                   has_separator)
                    parent.append_child(end)
                else:
                    # Field type is none. This is some really bugged field, lets delete the field chars.
                    # Any field code or result will remain as plain text which is okay for us.
                    # Hit by TestDefect5221.
                    self.warn(WarningType.DataLoss, WarningSource.Validator,
                              warningstrings.FieldValidatorFieldNone)
                    bundle.remove_field_nodes()
            elif (start is None) and (end is None):
                # andrnosk: RESILIENCY WORDSNET-5330 Remove standalone FieldSeparators.
                self.warn(WarningType.DataLoss, WarningSource.Validator,
                          warningstrings.FieldValidatorNoStartEnd)
                bundle.remove_field_nodes()

    def visit_field_end(self, fieldEnd: FieldEnd) -> None:
        self.__field_chars.append(fieldEnd)

        bundle = self.pop_field_bundle_safe()

        # This is a simplistic validation that deletes field nodes if the field has no start node.
        # If there was any field code or result text, it just remains in the document as plain text.
        # Hit by TestDefect5221.
        if bundle.start is None:
            self.warn(WarningType.DataLoss, WarningSource.Validator,
                      warningstrings.FieldValidatorNoStart)
            bundle.remove_field_nodes()

        if fieldutil.is_form_field(fieldEnd.field_type):
            self.__form_field_validation_counter -= 1

        if (bundle.start is not None) and (bundle.end is not None):
            # WORDSNET-7346 Update dirty/locked flags for all field parts.
            bundle.update_dirty_locked()

            self.determine_field_type(bundle)

            self.remove_cross_story_field_nodes(bundle)

        # Add more validations here when needed.

    def visit_field_separator(self, fieldSeparator: FieldSeparator) -> None:
        self.__field_chars.append(fieldSeparator)

    def visit_field_start(self, fieldStart: FieldStart) -> None:
        if self.need_replace_with_result(fieldStart):
            bibliography_bundle = FieldBundle.get_field_bundle(fieldStart)
            FieldReplacer.replace_with_result(Field(bibliography_bundle))
            return

        self.__field_chars.append(fieldStart)

        if fieldutil.is_form_field(fieldStart.field_type):
            self.__form_field_validation_counter += 1

    def visit_form_field(self, formField: FormField) -> None:
        if self.__form_field_validation_counter != 0:
            return

        # WORDSNET-8448 mFormFieldValidationCounter is 0, because there was no FieldStart.
        # We should remove formField, like it happens in MSWord.
        self.warn(WarningType.DataLoss, WarningSource.Validator,
                  warningstrings.FieldValidatorRemovedInvalidFormField)
        formField.remove()

    def warn(self, type: WarningType, source: WarningSource, description: str) -> None:
        if self.__warning_callback is not None:
            self.__warning_callback.warning(WarningInfo(type, source, description))
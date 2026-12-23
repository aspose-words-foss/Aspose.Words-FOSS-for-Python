from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.fields.numbering.fieldlistnum import FieldListNum
    from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabel import FieldNumListLabel
    from aspose.words_foss.model.fields.fields.numbering.fieldnumlisttype import FieldNumListType
    from aspose.words_foss.model.fields.fields.numbering.fieldnumutil import FieldNumUtil
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.format.generalformat import GeneralFormat
    from aspose.words_foss.model.lists.listlabelutil import ListLabelUtil
    from aspose.words_foss.model.lists.listnumberstate import ListNumberState
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.text.runpr import RunPr
else:
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FieldNumListLabel = _lazy_import(globals(), 'FieldNumListLabel', 'aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabel', 'FieldNumListLabel')
    FieldNumListType = _lazy_import(globals(), 'FieldNumListType', 'aspose.words_foss.model.fields.fields.numbering.fieldnumlisttype', 'FieldNumListType')
    FieldNumUtil = _lazy_import(globals(), 'FieldNumUtil', 'aspose.words_foss.model.fields.fields.numbering.fieldnumutil', 'FieldNumUtil')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    GeneralFormat = _lazy_import(globals(), 'GeneralFormat', 'aspose.words_foss.model.fields.format.generalformat', 'GeneralFormat')
    ListLabelUtil = _lazy_import(globals(), 'ListLabelUtil', 'aspose.words_foss.model.lists.listlabelutil', 'ListLabelUtil')
    ListNumberState = _lazy_import(globals(), 'ListNumberState', 'aspose.words_foss.model.lists.listnumberstate', 'ListNumberState')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class FieldNumListLabelUpdater_partial_part_2:
    def build_auto_num_list_label(self, listType: FieldNumListType, separator: str, hasTrailingSeparator: bool, fieldFormat: GeneralFormat) -> FieldNumListLabel:
        # Insert an error message as MS Word does in case of AUTONUM encountering outside of a document body.
        if not self._FieldNumListLabelUpdater__paragraph_is_inside_body:
            return self.build_list_label("Main Document Only.")

        list_ = self.get_auto_num_list(listType, separator, hasTrailingSeparator, fieldFormat)
        state = self.get_next_auto_num_list_number_state(list_)

        return self.build_list_label(state)

    @overload
    def build_list_label(self, fieldStart: FieldStart, /) -> FieldNumListLabel: ...

    @overload
    def build_list_label(self, errorMessage: str, /) -> FieldNumListLabel: ...

    @overload
    def build_list_label(state: ListNumberState, /) -> FieldNumListLabel: ...

    def build_list_label(self, fieldStart: FieldStart | str | ListNumberState, /) -> FieldNumListLabel:
        if isinstance(fieldStart, str):
            # Make the error message bold as MS Word does.
            run_pr_overrides = RunPr()
            run_pr_overrides.bold = AttrBoolEx.True_
            if self._FieldNumListLabelUpdater__document.field_options.is_bidi_text_supported_on_update:
                run_pr_overrides.bold_bi = AttrBoolEx.True_

            return FieldNumListLabel(fieldStart, run_pr_overrides)

        if isinstance(fieldStart, ListNumberState):
            text = ListLabelUtil.build_list_label(fieldStart, None)

            run_pr_overrides = None
            list_level = fieldStart.get_list_level()
            if list_level.number_style == NumberStyle.Bullet:
                # Override font names for a bullet symbol.
                # Fortunately MS Word does not support shaped bullets for LISTNUM fields.
                run_pr_overrides = RunPr()
                list_level.run_pr.expand_to_inclusive(run_pr_overrides, *RunPr.FontNameAttributes)

            return FieldNumListLabel(text, run_pr_overrides, fieldStart)

        if fieldStart.field_type in (FieldType.FieldAutoNum, FieldType.FieldAutoNumOutline, FieldType.FieldAutoNumLegal):
            self.process_auto_num_entry()

        field_type = fieldStart.field_type
        if field_type == FieldType.FieldAutoNum:
            field_auto_num = fieldStart.get_field()

            # WORDSNET-9802 Build list label according to field formatting.
            field_format = field_auto_num.format.general_formats[0]
            return self.build_auto_num_list_label(
                FieldNumListType.Number,
                field_auto_num.separator_character_core,
                True,
                field_format,
            )

        if field_type == FieldType.FieldAutoNumOutline:
            return self.build_auto_num_list_label(
                FieldNumListType.Outline,
                FieldNumUtil.DefaultSeparator,
                True,
                GeneralFormat.None_,
            )

        if field_type == FieldType.FieldAutoNumLegal:
            field_auto_num_lgl = fieldStart.get_field()

            # WORDSNET-9802 Build list label according to field formatting.
            field_format = field_auto_num_lgl.format.general_formats[0]
            return self.build_auto_num_list_label(
                FieldNumListType.Legal,
                field_auto_num_lgl.separator_character_core,
                not field_auto_num_lgl.remove_trailing_period,
                field_format,
            )

        if field_type == FieldType.FieldListNum:
            field_list_num = fieldStart.get_field()
            return self.build_list_num_list_label(field_list_num)

        raise InvalidOperationException()

    def build_list_num_list_label(self, field: FieldListNum) -> FieldNumListLabel:
        self.process_paragraph_list_num_gap(field.start)

        list_ = self.get_list_num_list(field.list_name)
        state = self.get_next_list_num_list_number_state(field, list_)

        self.process_paragraph_list_num_entry(field.end, list_)

        return self.build_list_label(state)

    def process_field_start(self, fieldStart: FieldStart) -> None:
        # Do not process deleted fields.
        if fieldStart.is_delete_revision:
            return

        # Nested FIELDNUM entries inside fields such as INCLUDETEXT, IF and SET are not
        # ignored by MS Word; the lock count only ignores nested fields for the ignored types.
        from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabelupdater import FieldNumListLabelUpdater

        if FieldNumListLabelUpdater.is_nested_num_field_ignored(fieldStart.field_type):
            self._FieldNumListLabelUpdater__field_lock_count += 1

        if (self._FieldNumListLabelUpdater__field_lock_count == 1) and FieldNumUtil.is_field_num(fieldStart.field_type):
            self._FieldNumListLabelUpdater__document.set_field_num_list_label(fieldStart, self.build_list_label(fieldStart))
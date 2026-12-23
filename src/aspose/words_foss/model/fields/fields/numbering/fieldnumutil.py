from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.formatting.fontattr import Bidi
from aspose.words_foss.model.fields.ifieldrunprprovider import IFieldRunPrProvider
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabel import FieldNumListLabel
    from aspose.words_foss.model.fields.fieldtexthelper import FieldTextHelper
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.lists.listnumberstate import ListNumberState
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from dotnet.exceptions import InvalidOperationException
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    FieldTextHelper = _lazy_import(globals(), 'FieldTextHelper', 'aspose.words_foss.model.fields.fieldtexthelper', 'FieldTextHelper')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class FieldNumUtil:
    DefaultSeparator: str = '.'

    class FakeResultInfoProvider(IFieldRunPrProvider):
        def __init__(self, listLabel: FieldNumListLabel, fieldNumStart: 'FieldStart', refField: Field, document: Document) -> None:
            self.__list_label: FieldNumListLabel = listLabel
            self.__field_num_start: 'FieldStart' = fieldNumStart
            self.__ref_field: Field = refField
            self.__document: Document = document

        @property
        def document(self) -> Document:
            return self.__document

        @property
        def list_label(self) -> FieldNumListLabel:
            return self.__list_label

        def get_run_pr(self) -> RunPr:
            if FieldNumUtil.is_field_num(self.__ref_field.type_):
                # LISTNUM, AUTONUM, AUTONUMOUT and AUTONUMLGL fields themselves are FWR fields and hence their results
                # are not a part of a document content so we need fully expand font properties for these results' runs.
                run_pr = self.__field_num_start.get_expanded_run_pr(RunPrExpandFlags.Layout)
            else:
                # Clone font properties of the containing field's start.
                run_pr = attrcollectionextension.clone(self.__ref_field.start.run_pr)

                # Add LISTNUM, AUTONUM, AUTONUMOUT or AUTONUMLGL field start's font properties' overrides.
                # This step should be skipped if the containing field is TOC.
                if self.__ref_field.type_ != FieldType.FieldTOC:
                    self.__field_num_start.run_pr.expand_to(run_pr)

            # Add list label font properties' overrides if any.
            if self.__list_label.has_run_pr_overrides:
                self.__list_label.run_pr_overrides.expand_to(run_pr)

            return run_pr

        def is_rtl_embedding(self) -> bool:
            if not self.__document.field_options.is_bidi_text_supported_on_update:
                return False

            ref_type = self.__ref_field.type_
            if ref_type == FieldType.FieldTOC:
                # It seems like MS Word always uses LTR here. To be investigated.
                return False

            if ref_type in (FieldType.FieldRef, FieldType.FieldRefNoKeyword, FieldType.FieldNone):
                # See Field.GetBidiParagraphLevelOverride() for details.
                return bool(
                    self.__field_num_start.run_pr.bidi.resolve_fetch_inherited_run_attr_with_null(
                        self.__field_num_start, Bidi))

            if FieldNumUtil.is_field_num(ref_type):
                return self.__ref_field.start.parent_paragraph.paragraph_format.bidi

            raise InvalidOperationException("Invalid reference field type for the operation.")

    @staticmethod
    def get_fake_result_info_provider(fieldNumStart: 'FieldStart', refField: Field) -> 'FieldNumUtil.FakeResultInfoProvider':

        document = refField.fetch_document()

        list_label = document.get_field_num_list_label(fieldNumStart)
        if list_label is not None and list_label.has_text:
            return FieldNumUtil.FakeResultInfoProvider(list_label, fieldNumStart, refField, document)
        return None

    @overload
    @staticmethod
    def get_fake_result_list(refField: Field, /) -> list[Run]: ...
    @overload
    @staticmethod
    def get_fake_result_list(fieldNumStart: 'FieldStart', refField: Field, /) -> list[Run]: ...
    @staticmethod
    def get_fake_result_list(refField: 'Field | FieldStart', refField_2: Field = ..., /) -> list[Run]:
        if refField_2 is ...:
            ref_field = refField
            field_num_start = ref_field.start
        else:
            field_num_start = refField
            ref_field = refField_2

        info_provider = FieldNumUtil.get_fake_result_info_provider(field_num_start, ref_field)
        if info_provider is None:
            return []

        return FieldTextHelper.get_single_line_text_run_list_bidi_aware(
            info_provider.list_label.text,
            info_provider.document,
            info_provider,
            info_provider.is_rtl_embedding())

    @staticmethod
    def get_fake_result_node_range(refField: Field) -> NodeRange:
        info_provider = FieldNumUtil.get_fake_result_info_provider(refField.start, refField)
        if info_provider is None:
            return None

        return FieldTextHelper.get_single_line_text_run_range_bidi_aware(
            info_provider.list_label.text,
            info_provider.document,
            info_provider,
            info_provider.is_rtl_embedding())

    @staticmethod
    def get_field_list_number_state(refField: Field) -> ListNumberState:
        info_provider = FieldNumUtil.get_fake_result_info_provider(refField.start, refField)
        if info_provider is None:
            return None

        return info_provider.list_label.state

    @staticmethod
    def get_separator_character_core(separatorCharacter: str) -> str:
        if stringutil.has_chars(separatorCharacter):
            return separatorCharacter[0]
        return FieldNumUtil.DefaultSeparator

    @staticmethod
    def is_field_num(fieldType: FieldType) -> bool:
        return fieldType in (
            FieldType.FieldListNum,
            FieldType.FieldAutoNum,
            FieldType.FieldAutoNumOutline,
            FieldType.FieldAutoNumLegal,
        )
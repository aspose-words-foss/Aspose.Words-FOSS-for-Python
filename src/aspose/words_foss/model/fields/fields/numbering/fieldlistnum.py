from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
    from aspose.words_foss.model.revisions.fieldnumberrevision import FieldNumberRevision
    from aspose.words_foss.model.fields.fields.numbering.fieldnumutil import FieldNumUtil
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    FieldExtractor = _lazy_import(globals(), 'FieldExtractor', 'aspose.words_foss.model.fields.fieldextractor', 'FieldExtractor')
    FieldNumberRevision = _lazy_import(globals(), 'FieldNumberRevision', 'aspose.words_foss.model.revisions.fieldnumberrevision', 'FieldNumberRevision')
    FieldNumUtil = _lazy_import(globals(), 'FieldNumUtil', 'aspose.words_foss.model.fields.fields.numbering.fieldnumutil', 'FieldNumUtil')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')


class FieldListNum(Field, IFieldCodeTokenInfoProvider):
    __list_name_argument_index: int = 0
    __list_level_switch: str = "\\l"
    __starting_number_switch: str = "\\s"

    def ensure_field_numbering_revisions(self) -> None:
        if not self.document.is_track_revisions_enabled:
            return

        fields = FieldExtractor.extract_to_collection(self.document, False, FieldType.FieldListNum)
        for index in range(len(fields) - 1, -1, -1):
            field = fields[index]
            if field.end.number_revision is not None:
                del fields[index]

        if len(fields) == 0:
            return

        document = self.fetch_document()

        document.update_list_labels()

        edit_session = document.edit_session

        for field in fields:
            result = field.display_result
            if not result:
                continue

            field.end.number_revision = FieldNumberRevision(
                edit_session.author,
                edit_session.date_time,
                result)

    def get_fake_result(self) -> NodeRange:
        return FieldNumUtil.get_fake_result_node_range(self)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName == self.__list_level_switch or switchName == self.__starting_number_switch:
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def has_list_name(self) -> bool:
        return self.field_code_cache.has_argument(self.__list_name_argument_index)

    @property
    def list_level(self) -> str:
        # int-valued switch, kept as text
        return self.field_code_cache.get_switch_argument_as_string(self.__list_level_switch)

    @list_level.setter
    def list_level(self, value: str) -> None:
        self.field_code_cache.set_switch_as_int_32(self.__list_level_switch, value)

    @property
    def list_level_as_int_32(self) -> int:
        return self.parse_int_switch_value(self.list_level)

    @property
    def list_level_core(self) -> int:
        value = self.list_level_as_int_32

        # Negative means error or absence. Zero means one (i.e. zero for list levels). MS Word behavior.
        if value <= 0:
            return value

        # List levels are 0-based and LISTNUM's ones are 1-based.
        return value - 1

    @property
    def list_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__list_name_argument_index)

    @list_name.setter
    def list_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__list_name_argument_index, value)

    @staticmethod
    def parse_int_switch_value(switchValue: str) -> int:
        value = switchValue
        if not value or not value[0].isdecimal():
            return -1

        # WORDSNET-13387 MS Word allows trailing non-digits symbols, but does not allow leading.
        value = stringutil.trim_end_non_digits(value)

        list_level = formatterpal.try_parse_int(value)
        return list_level if list_level != -2147483648 else -1

    def remove(self) -> Node:
        self.ensure_field_numbering_revisions()

        return super().remove()

    @property
    def starting_number(self) -> str:
        # int-valued switch, kept as text
        return self.field_code_cache.get_switch_argument_as_string(self.__starting_number_switch)

    @starting_number.setter
    def starting_number(self, value: str) -> None:
        self.field_code_cache.set_switch_as_int_32(self.__starting_number_switch, value)

    @property
    def starting_number_as_int_32(self) -> int:
        return self.parse_int_switch_value(self.starting_number)

    @property
    def starting_number_core(self) -> int:
        value = self.starting_number_as_int_32

        # MS Word considers only four first digits of the value.
        while value > 9999:
            # value is positive inside this loop, so // truncates as C# /= does
            value = value // 10

        # Negative means error or absence. Everything else is acceptable.
        return value
from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fields.mailmerge.imergefieldsurrogate import IMergeFieldSurrogate
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldbuttonfakeresultbuilder import FieldButtonFakeResultBuilder
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    FieldButtonFakeResultBuilder = _lazy_import(globals(), 'FieldButtonFakeResultBuilder', 'aspose.words_foss.model.fields.fieldbuttonfakeresultbuilder', 'FieldButtonFakeResultBuilder')


class FieldMacroButton(Field, IMergeFieldSurrogate):
    __macro_name_argument_index: int = 0
    __display_text_argument_index: int = 1

    def can_work_as_merge_field(self) -> bool:
        return False

    @property
    def display_text(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__display_text_argument_index)

    @display_text.setter
    def display_text(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__display_text_argument_index, value)

    def get_fake_result(self) -> NodeRange:
        text = self.field_code_cache.get_argument(self.__display_text_argument_index)
        return FieldButtonFakeResultBuilder.build_field_button_fake_result(text)

    def get_merge_field_name(self) -> str:
        return self.display_text

    def is_merge_value_required(self) -> bool:
        return False

    @property
    def macro_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__macro_name_argument_index)

    @macro_name.setter
    def macro_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__macro_name_argument_index, value)
from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.field import Field
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.collections import KeyValuePair
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.document.variablecollection import VariableCollection
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document


class FieldDocVariable(Field):
    __variable_name_argument_index: int = 0

    @staticmethod
    def is_any_not_empty(variables: VariableCollection) -> bool:
        if variables.count == 0:
            return False

        variable: KeyValuePair
        for variable in variables:
            if variable.value:
                return True

        return False

    def update_core(self) -> FieldUpdateAction:
        if not stringutil.has_chars(self.variable_name):
            return FieldUpdateActionInsertErrorMessage(self, "Error! Document Variable not defined.")

        doc: Document = self.fetch_document()
        result = doc.variables[self.variable_name]

        if not result:
            # WORDSNET-18909 Insert error message if variable is empty or not found
            # and there is any not empty variable.
            if FieldDocVariable.is_any_not_empty(doc.variables):
                return FieldUpdateActionInsertErrorMessage(self, "Error! No document variable supplied.")

            result = ""

        return FieldUpdateActionApplyResult(self, result)

    @property
    def variable_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__variable_name_argument_index)

    @variable_name.setter
    def variable_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__variable_name_argument_index, value)
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.fields.fields.transitional.ifieldinforesultprovider import IFieldInfoResultProvider
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.fieldcode.ifieldcode import IFieldCode


class FieldFileName(Field, IFieldCodeTokenInfoProvider):
    __include_full_path_switch: str = "\\p"

    class FileNameInfoResultProvider(IFieldInfoResultProvider):
        def get_result(self, document: Document, fieldCode: IFieldCode) -> Constant:
            return StringConstant(FieldFileName.get_result_internal(document, fieldCode))

    FieldInfoResultProvider: IFieldInfoResultProvider = FileNameInfoResultProvider()

    @staticmethod
    def get_result_internal(document: Document, fieldCode: IFieldCode) -> str:
        file_name = document.field_options.file_name
        if not stringutil.has_chars(file_name):
            file_name = document.original_file_name
        if not stringutil.has_chars(file_name):
            file_name = document.saved_file_name

        if stringutil.has_chars(file_name) and not fieldCode.has_switch(FieldFileName.__include_full_path_switch):
            file_name = os.path.basename(file_name)

        return file_name

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        return FieldFileName.get_switch_type_internal(switchName)

    @staticmethod
    def get_switch_type_internal(switchName: str) -> FieldSwitchType:
        if switchName == FieldFileName.__include_full_path_switch:
            return FieldSwitchType.Flag
        return FieldSwitchType.Unknown

    @property
    def include_full_path(self) -> bool:
        return self.field_code_cache.has_switch(FieldFileName.__include_full_path_switch)

    @include_full_path.setter
    def include_full_path(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldFileName.__include_full_path_switch, value)

    def update_core(self) -> FieldUpdateAction:
        document = self.fetch_document()

        file_name = FieldFileName.get_result_internal(document, self.field_code_cache)

        return FieldUpdateActionApplyResult(self, file_name)
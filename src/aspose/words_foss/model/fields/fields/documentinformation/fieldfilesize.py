from __future__ import annotations
import os

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.fields.fields.transitional.ifieldinforesultprovider import IFieldInfoResultProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.fieldcode.ifieldcode import IFieldCode
    from aspose.words_foss.model.fields.expressions.constants.int32constant import Int32Constant
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    Int32Constant = _lazy_import(globals(), 'Int32Constant', 'aspose.words_foss.model.fields.expressions.constants.int32constant', 'Int32Constant')


class FieldFileSize(Field, IFieldCodeTokenInfoProvider):
    __is_in_kilobytes_switch: str = "\\k"
    __is_in_megabytes_switch: str = "\\m"

    class FileSizeInfoResultProvider(IFieldInfoResultProvider):
        def get_result(self, document: Document, fieldCode: IFieldCode) -> Constant:
            return FieldFileSize.get_result_internal(document, fieldCode)

    FieldInfoResultProvider: IFieldInfoResultProvider = FileSizeInfoResultProvider()

    @staticmethod
    def get_result_internal(document: Document, fieldCode: IFieldCode) -> Int32Constant:
        file_size = 0

        file_name = document.original_file_name
        if file_name is not None:
            try:
                # FileInfo.Length throws for a missing file and for a directory.
                if os.path.isdir(file_name):
                    raise OSError(file_name)
                file_length = os.stat(file_name).st_size
                # (int) cast of a long keeps the low 32 bits.
                file_size = ((file_length + 2 ** 31) & 0xFFFFFFFF) - 2 ** 31  # I don't think there are that huge Word documents.

                # It seems like Word performs rounding this way.
                if fieldCode.has_switch(FieldFileSize.__is_in_megabytes_switch):
                    file_size = mathutil.double_to_int(float(file_size) / (1000 * 1000))
                elif fieldCode.has_switch(FieldFileSize.__is_in_kilobytes_switch):
                    file_size = mathutil.double_to_int(float(file_size) / 1000)
            except Exception:
                # Swallow the exception.
                pass

        return Int32Constant(file_size)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        return FieldFileSize.get_switch_type_internal(switchName)

    @staticmethod
    def get_switch_type_internal(switchName: str) -> FieldSwitchType:
        if (
            switchName == FieldFileSize.__is_in_kilobytes_switch
            or switchName == FieldFileSize.__is_in_megabytes_switch
        ):
            return FieldSwitchType.Flag
        return FieldSwitchType.Unknown

    @property
    def is_in_kilobytes(self) -> bool:
        return self.field_code_cache.has_switch(FieldFileSize.__is_in_kilobytes_switch)

    @is_in_kilobytes.setter
    def is_in_kilobytes(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldFileSize.__is_in_kilobytes_switch, value)

    @property
    def is_in_megabytes(self) -> bool:
        return self.field_code_cache.has_switch(FieldFileSize.__is_in_megabytes_switch)

    @is_in_megabytes.setter
    def is_in_megabytes(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldFileSize.__is_in_megabytes_switch, value)

    def update_core(self) -> FieldUpdateAction:
        file_size = FieldFileSize.get_result_internal(self.fetch_document(), self.field_code_cache)

        return FieldUpdateActionApplyResult(self, file_size)
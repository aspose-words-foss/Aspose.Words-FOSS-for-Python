from __future__ import annotations
from abc import ABC

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.fields.fields.transitional.ifieldinforesultprovider import IFieldInfoResultProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.fieldcode.ifieldcode import IFieldCode
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
else:
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')


class FieldTemplate(Field, IFieldCodeTokenInfoProvider):
    __include_full_path_switch: str = "\\p"

    class TemplateInfoResultProvider(IFieldInfoResultProvider):
        def get_result(self, document: Document, fieldCode: IFieldCode) -> Constant:
            return StringConstant(FieldTemplate.get_result_internal(document, fieldCode))

    FieldInfoResultProvider: IFieldInfoResultProvider = TemplateInfoResultProvider()

    @staticmethod
    def get_result_internal(document: Document, fieldCode: IFieldCode) -> str:
        default_template = "Normal.dotm"

        template_name = document.attached_template

        if not template_name:
            template_name = document.field_options.template_name

        if not template_name:
            template_name = default_template

        if not fieldCode.has_switch(FieldTemplate.__include_full_path_switch):
            # Path.GetFileName on Linux: everything after the last '/'
            template_name = template_name[template_name.rfind("/") + 1:]

        return template_name

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        return FieldTemplate.get_switch_type_internal(switchName)

    @staticmethod
    def get_switch_type_internal(switchName: str) -> FieldSwitchType:
        if switchName == FieldTemplate.__include_full_path_switch:
            return FieldSwitchType.Flag
        return FieldSwitchType.Unknown

    @property
    def include_full_path(self) -> bool:
        return self.field_code_cache.has_switch(FieldTemplate.__include_full_path_switch)

    @include_full_path.setter
    def include_full_path(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldTemplate.__include_full_path_switch, value)

    def update_core(self) -> FieldUpdateAction:
        document = self.fetch_document()

        template_name = FieldTemplate.get_result_internal(document, self.field_code_cache)

        return FieldUpdateActionApplyResult(self, template_name)
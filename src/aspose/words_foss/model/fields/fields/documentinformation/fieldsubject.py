from __future__ import annotations

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fields.transitional.ifieldinforesultprovider import IFieldInfoResultProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.fieldcode.ifieldcode import IFieldCode
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
else:
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')


class FieldSubject(Field):
    __text_argument_index: int = 0

    class SubjectInfoResultProvider(IFieldInfoResultProvider):
        def get_result(self, document: Document, fieldCode: IFieldCode) -> Constant:
            return StringConstant(FieldSubject.get_result_field_subject(document, fieldCode))

    FieldInfoResultProvider: IFieldInfoResultProvider = SubjectInfoResultProvider()

    @staticmethod
    def get_result_field_subject(document: Document, fieldCode: IFieldCode) -> str:
        properties = document.built_in_document_properties

        text = fieldCode.get_argument_as_string(FieldSubject.__text_argument_index)
        if text is not None:
            properties.subject = text

        return properties.subject

    @property
    def text(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldSubject.__text_argument_index)

    @text.setter
    def text(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldSubject.__text_argument_index, value)

    def update_core(self) -> FieldUpdateAction:
        return FieldUpdateActionApplyResult(
            self,
            FieldSubject.get_result_field_subject(self.fetch_document(), self.field_code_cache),
        )
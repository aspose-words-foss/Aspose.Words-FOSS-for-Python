from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.fields.transitional.ifieldinforesultprovider import IFieldInfoResultProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.fieldcode.ifieldcode import IFieldCode
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
else:
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')


class FieldLastSavedBy(Field):
    class LastSavedByInfoResultProvider(IFieldInfoResultProvider):
        def get_result(self, document: Document, fieldCode: IFieldCode) -> Constant:
            return StringConstant(FieldLastSavedBy.get_result_internal(document))

    FieldInfoResultProvider: IFieldInfoResultProvider = LastSavedByInfoResultProvider()

    @staticmethod
    def get_result_internal(document: Document) -> str:
        return document.built_in_document_properties.last_saved_by

    def update_core(self) -> FieldUpdateAction:
        return FieldUpdateActionApplyResult(
            self, FieldLastSavedBy.get_result_internal(self.fetch_document())
        )
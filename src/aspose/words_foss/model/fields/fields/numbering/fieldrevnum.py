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
    from aspose.words_foss.model.fields.expressions.constants.int32constant import Int32Constant
else:
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    Int32Constant = _lazy_import(globals(), 'Int32Constant', 'aspose.words_foss.model.fields.expressions.constants.int32constant', 'Int32Constant')


class FieldRevNum(Field):
    class RevNumInfoResultProvider(IFieldInfoResultProvider):
        def get_result(self, document: Document, fieldCode: IFieldCode) -> Constant:
            return FieldRevNum.get_result_internal(document)

    FieldInfoResultProvider: IFieldInfoResultProvider = RevNumInfoResultProvider()

    @staticmethod
    def get_result_internal(document: Document) -> Int32Constant:
        return Int32Constant(document.built_in_document_properties.revision_number)

    def update_core(self) -> FieldUpdateAction:
        value = FieldRevNum.get_result_internal(self.fetch_document())
        return FieldUpdateActionApplyResult(self, value)
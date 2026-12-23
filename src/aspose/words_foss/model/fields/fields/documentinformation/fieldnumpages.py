from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fields.transitional.ifieldinforesultprovider import IFieldInfoResultProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.ifieldcode import IFieldCode
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.int32constant import Int32Constant
else:
    Int32Constant = _lazy_import(globals(), 'Int32Constant', 'aspose.words_foss.model.fields.expressions.constants.int32constant', 'Int32Constant')


class FieldNumPages(Field):

    class NumPagesInfoResultProvider(IFieldInfoResultProvider):

        def get_result(self, document: Document, fieldCode: IFieldCode) -> Constant:
            # FOSS
            return Int32Constant(0)

    FieldInfoResultProvider: IFieldInfoResultProvider = NumPagesInfoResultProvider()
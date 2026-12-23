from __future__ import annotations
from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.field import Field
else:
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')


class FieldUpdateActionInsertErrorMessage(FieldUpdateAction):
    def __init__(self, field: Field, message: str) -> None:
        super().__init__(field)
        self.__message: str = message

    def perform(self) -> None:
        with self.field.update_context.remove_old_result_safe():
            builder = DocumentBuilder(self.document)
            builder.move_to(self.field.end)
            builder.bold = True
            builder.write(self.__message)
from __future__ import annotations
from aspose.words_foss.model.fields.fieldbuilder.blocks.ifieldbuildingblock import IFieldBuildingBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.text.runpr import RunPr
else:
    FieldStart = _lazy_import(globals(), 'FieldStart', 'aspose.words_foss.model.fields.nodes.fieldstart', 'FieldStart')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class FieldStartFieldBuildingBlock(IFieldBuildingBlock):
    def __init__(self, fieldType: FieldType) -> None:
        super().__init__()
        self.__field_type: FieldType = fieldType
        self.__field_start = None

    def build_block(self, documentBuilder: DocumentBuilder) -> None:
        self.field_start = FieldStart(documentBuilder.document, RunPr(), self.__field_type)
        documentBuilder.insert_node(self.field_start)

    @property
    def field_start(self) -> FieldStart:
        return self.__field_start

    @field_start.setter
    def field_start(self, value: FieldStart) -> None:
        self.__field_start = value
from __future__ import annotations
from aspose.words_foss.model.fields.fieldbuilder.blocks.ifieldbuildingblock import IFieldBuildingBlock
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder


class TextFieldBuildingBlock(IFieldBuildingBlock):
    def __init__(self, text: str) -> None:
        self.__text: str = text

    def build_block(self, documentBuilder: DocumentBuilder) -> None:
        documentBuilder.write(self.__text)
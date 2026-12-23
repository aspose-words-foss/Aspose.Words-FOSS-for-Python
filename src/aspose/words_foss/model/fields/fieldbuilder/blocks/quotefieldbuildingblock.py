from __future__ import annotations
from aspose.words_foss.model.fields.fieldbuilder.blocks.textfieldbuildingblock import TextFieldBuildingBlock
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldbuilder.blocks.ifieldbuildingblock import IFieldBuildingBlock


class QuoteFieldBuildingBlock(TextFieldBuildingBlock):
    Instance: IFieldBuildingBlock

    def __init__(self) -> None:
        super().__init__("\"")


QuoteFieldBuildingBlock.Instance = QuoteFieldBuildingBlock()
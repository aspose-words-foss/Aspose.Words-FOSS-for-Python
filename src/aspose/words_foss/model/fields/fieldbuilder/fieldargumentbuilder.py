from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.fieldbuilder.blocks.ifieldbuildingblock import IFieldBuildingBlock
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldbuilder.blocks.nodefieldbuildingblock import NodeFieldBuildingBlock
    from aspose.words_foss.model.fields.fieldbuilder.blocks.textfieldbuildingblock import TextFieldBuildingBlock
else:
    NodeFieldBuildingBlock = _lazy_import(globals(), 'NodeFieldBuildingBlock', 'aspose.words_foss.model.fields.fieldbuilder.blocks.nodefieldbuildingblock', 'NodeFieldBuildingBlock')
    TextFieldBuildingBlock = _lazy_import(globals(), 'TextFieldBuildingBlock', 'aspose.words_foss.model.fields.fieldbuilder.blocks.textfieldbuildingblock', 'TextFieldBuildingBlock')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.fieldbuilder.fieldbuilder import FieldBuilder
    from aspose.words_foss.model.text.inline import Inline


class FieldArgumentBuilder(IFieldBuildingBlock):
    def __init__(self) -> None:
        self.__building_blocks: list[IFieldBuildingBlock] = []

    def add_field(self, fieldBuilder: "FieldBuilder") -> "FieldArgumentBuilder":
        self.__building_blocks.append(fieldBuilder)
        return self

    def add_node(self, node: "Inline") -> "FieldArgumentBuilder":
        self.__building_blocks.append(NodeFieldBuildingBlock(node))
        return self

    def add_text(self, text: str) -> "FieldArgumentBuilder":
        self.__building_blocks.append(TextFieldBuildingBlock(text))
        return self

    def build_block(self, documentBuilder: "DocumentBuilder") -> None:
        for building_block in self.__building_blocks:
            building_block.build_block(documentBuilder)


from inspect import getattr_static as _static

FieldArgumentBuilder.add_field = _api.keywords(_static(FieldArgumentBuilder, 'add_field'), False, [['fieldBuilder']])

from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.saveinfo import SaveInfo
else:
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')

if TYPE_CHECKING:
    from aspose.words_foss.model.validation.documentvalidator import DocumentValidator


class EQFieldConverter:
    def __init__(self, validator: "DocumentValidator", saveInfo: SaveInfo) -> None:
        self.__save_info: SaveInfo = saveInfo
        self.__validator: "DocumentValidator" = validator
        self.__temp_nodes: list[Node] = []

    def convert(self, field: Field) -> None:
        if field.start.field_type != FieldType.FieldEquation:
            return

        save_format = self.__save_info.save_format
        if save_format in (
            SaveFormat.Html,
            SaveFormat.Mhtml,
            SaveFormat.Epub,
            SaveFormat.Azw3,
            SaveFormat.Mobi,
        ):
            self.insert_temp_node(self.get_fake_result_node(field), field.end)

    @staticmethod
    def get_fake_result_node(field: Field) -> Node:
        # Fake result of an EQ field is NodeRange of a single node (normally, OfficeMath).
        fake_result = field.get_fake_result()
        return fake_result.start.node

    def insert_temp_node(self, node: Node, refNode: Node) -> None:
        # WORDSNET-22406 In case an EQ field has no content we just skip it. We don't insert fake empty run, because
        # it will be removed from the model by the document validator and this will lead to an exception later when we'll
        # try to revert changes and remove the fake run.
        if isinstance(node, Run) and node.text == "":
            return

        refNode.insert_next(node)
        self.__temp_nodes.append(node)
        node.accept(self.__validator)

    def revert(self) -> None:
        for node in self.__temp_nodes:
            node.remove()
from __future__ import annotations

from typing import overload

from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
    from aspose.words_foss.model.fields.fields.numbering.fieldnumutil import FieldNumUtil
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    FieldExtractor = _lazy_import(globals(), 'FieldExtractor', 'aspose.words_foss.model.fields.fieldextractor', 'FieldExtractor')
    FieldNumUtil = _lazy_import(globals(), 'FieldNumUtil', 'aspose.words_foss.model.fields.fields.numbering.fieldnumutil', 'FieldNumUtil')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')


class FieldUnlinker:
    def __init__(self, document: Document) -> None:
        self.__document: Document = document
        self.__fields: list[Field] = []
        self.__list_labels_updated: bool = False

    def add_field(self, field: Field) -> None:
        self.__fields.append(field)

    @staticmethod
    def unlink_field(field: Field) -> None:
        document = field.fetch_document()
        unlinker = FieldUnlinker(document)
        unlinker.add_field(field)
        unlinker.unlink_collected()

    @overload
    @staticmethod
    def unlink_fields(node: Node, /) -> None: ...

    @overload
    @staticmethod
    def unlink_fields(range: NodeRange, /) -> None: ...

    @overload
    @staticmethod
    def unlink_fields(self) -> None: ...

    @staticmethod
    def unlink_fields(node: Node | NodeRange = ..., /) -> None:
        if node is ...:
            raise TypeError("unlink_fields() needs a Node or a NodeRange")
        if isinstance(node, NodeRange):
            document = node.document.fetch_document()
        else:
            document = node.fetch_document()
        unlinker = FieldUnlinker(document)
        for field in FieldExtractor.extract_to_collection(node):
            unlinker.add_field(field)
        unlinker.unlink_collected()

    def unlink_collected(self) -> None:
        for field in self.__fields:
            self.update_list_label_if_needed(field)
            field.unlink_core()

    def update_list_label_if_needed(self, field: Field) -> None:
        if self.__list_labels_updated:
            return
        if not FieldNumUtil.is_field_num(field.type_):
            return
        self.__document.update_list_labels()
        self.__list_labels_updated = True
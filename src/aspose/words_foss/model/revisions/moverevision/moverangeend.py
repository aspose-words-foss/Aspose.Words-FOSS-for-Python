from __future__ import annotations
from aspose.words_foss.model.nodes.idisplaceablebycustomxml import IDisplaceableByCustomXml
from aspose.words_foss.model.text.inodewithannotationid import INodeWithAnnotationId
from aspose.words_foss.model.nodes.node import Node
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import comment
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.document.documentbase import DocumentBase
else:
    comment = _lazy_import(globals(), 'comment', 'aspose.words_foss.model.text', 'comment')


class MoveRangeEnd(Node, INodeWithAnnotationId, IDisplaceableByCustomXml):
    def __init__(self, doc: DocumentBase, id: int, displacedBy: DisplacedByType) -> None:
        super().__init__(doc)
        self.id = id
        self.displaced_by = displacedBy

    @property
    def displaced_by(self) -> DisplacedByType:
        return self.__displaced_by

    @displaced_by.setter
    def displaced_by(self, value: DisplacedByType) -> None:
        self.__displaced_by = value

    @property
    def displaced_by_custom_xml(self) -> DisplacedByType:
        return self.displaced_by

    @displaced_by_custom_xml.setter
    def displaced_by_custom_xml(self, value: DisplacedByType) -> None:
        self.displaced_by = value

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    @property
    def id_internal(self) -> int:
        return self.id

    @id_internal.setter
    def id_internal(self, value: int) -> None:
        self.id = value

    @property
    def parent_id_internal(self) -> int:
        return comment.Comment.NoParent

    @parent_id_internal.setter
    def parent_id_internal(self, value: int) -> None:
        pass
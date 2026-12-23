from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.nodes.idisplaceablebycustomxml import IDisplaceableByCustomXml
from aspose.words_foss.model.text.inodewithannotationid import INodeWithAnnotationId
from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
else:
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart


class EditableRangeEnd(Node, IDisplaceableByCustomXml, INodeWithAnnotationId):
    @overload
    def __init__(self, doc: 'DocumentBase', /) -> None: ...

    @overload
    def __init__(self, doc: 'DocumentBase', id: int, /) -> None: ...

    def __init__(self, doc: 'DocumentBase', id: int = ..., /) -> None:
        super().__init__(doc)
        self.__id: int = 0
        self.__displaced_by: DisplacedByType = DisplacedByType.Unspecified
        if id is not ...:
            self.__id = id

    def accept(self, visitor: 'DocumentVisitor') -> bool:
        return self.visitor_action_to_bool(visitor.visit_editable_range_end(self))

    @property
    def displaced_by(self) -> DisplacedByType:
        return self.__displaced_by

    @displaced_by.setter
    def displaced_by(self, value: DisplacedByType) -> None:
        self.__displaced_by = value

    @property
    def displaced_by_custom_xml(self) -> DisplacedByType:
        return self.__displaced_by

    @displaced_by_custom_xml.setter
    def displaced_by_custom_xml(self, value: DisplacedByType) -> None:
        self.__displaced_by = value

    @property
    def editable_range_start(self) -> 'EditableRangeStart':
        from aspose.words_foss.model.editableranges.editablerangefinder import EditableRangeFinder

        return EditableRangeFinder.find_editable_range_start(self.document, self.id)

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
        self.__id = value

    @property
    def node_type(self) -> NodeType:
        return NodeType.EditableRangeEnd

    @property
    def parent_id_internal(self) -> int:
        return Comment.NoParent

    @parent_id_internal.setter
    def parent_id_internal(self, value: int) -> None:
        pass


from inspect import getattr_static as _static

EditableRangeEnd.__init__ = _api.keywords(_static(EditableRangeEnd, '__init__'), False, [['doc'], ['doc', 'id']])

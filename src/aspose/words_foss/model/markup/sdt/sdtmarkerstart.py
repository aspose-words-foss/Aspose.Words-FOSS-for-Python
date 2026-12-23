from __future__ import annotations
from typing import overload

from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import NotImplementedException
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
else:
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')


class SdtMarkerStart(Node, ITrackableNode):
    __should_not_be_called_message: str = "Should not be called."

    def __init__(self, doc: DocumentBase, sdt: StructuredDocumentTag) -> None:
        super().__init__(doc)
        self.__internal_sdt: StructuredDocumentTag = sdt
        self.__insert_revision: EditRevision = None
        self.__delete_revision: EditRevision = None

    def accept(self, visitor: DocumentVisitor) -> bool:
        return True

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        lhs = Node.clone(self, isCloneChildren, cloningListener)
        lhs.internal_sdt = self.internal_sdt.clone(isCloneChildren, cloningListener)

        # When the document is cloned, the original ids are preserved so that
        # range links between range start and range end are not lost.
        lhs.internal_sdt.set_id_explicitly(self.internal_sdt.id)

        return lhs

    @property
    def delete_revision(self) -> EditRevision:
        return self.__delete_revision

    @delete_revision.setter
    def delete_revision(self, value: EditRevision) -> None:
        self.__delete_revision = value

    @property
    def insert_revision(self) -> EditRevision:
        return self.__insert_revision

    @insert_revision.setter
    def insert_revision(self, value: EditRevision) -> None:
        self.__insert_revision = value

    @property
    def internal_sdt(self) -> StructuredDocumentTag:
        # Ensure that the encapsulated node belongs to the same document.
        if self.__internal_sdt is not None:
            self.__internal_sdt.set_document(self.document)

        return self.__internal_sdt

    @internal_sdt.setter
    def internal_sdt(self, value: StructuredDocumentTag) -> None:
        self.__internal_sdt = value

    @property
    def move_from_revision(self) -> MoveRevision:
        raise NotImplementedException(self.__should_not_be_called_message)

    @move_from_revision.setter
    def move_from_revision(self, value: MoveRevision) -> None:
        raise NotImplementedException(self.__should_not_be_called_message)

    @property
    def move_to_revision(self) -> MoveRevision:
        raise NotImplementedException(self.__should_not_be_called_message)

    @move_to_revision.setter
    def move_to_revision(self, value: MoveRevision) -> None:
        raise NotImplementedException(self.__should_not_be_called_message)

    @property
    def node_type(self) -> NodeType:
        return NodeType.System

    def remove_move_revisions(self) -> None:
        raise NotImplementedException(self.__should_not_be_called_message)
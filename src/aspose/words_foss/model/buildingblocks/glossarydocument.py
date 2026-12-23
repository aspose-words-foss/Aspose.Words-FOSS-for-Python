from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.documentbase import DocumentBase
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
    from aspose.words_foss.model.buildingblocks.buildingblockcollection import BuildingBlockCollection
    from aspose.words_foss.model.buildingblocks.buildingblockgallery import BuildingBlockGallery
    from aspose.words_foss.model.fonts.documentfontprovider import DocumentFontProvider
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.suspendedrevisiontypes import SuspendedRevisionTypes
    from aspose.words_foss.model.themes.theme import Theme
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    BuildingBlockCollection = _lazy_import(globals(), 'BuildingBlockCollection', 'aspose.words_foss.model.buildingblocks.buildingblockcollection', 'BuildingBlockCollection')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')


class GlossaryDocument(DocumentBase):
    def __init__(self) -> None:
        super().__init__()
        self.__main_document: 'Document' = None
        self.__building_blocks_cache: BuildingBlockCollection = None

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_glossary_document_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_glossary_document_start(self)

    @property
    def building_blocks(self) -> BuildingBlockCollection:
        if self.__building_blocks_cache is None:
            self.__building_blocks_cache = BuildingBlockCollection(self)
        return self.__building_blocks_cache

    def can_insert(self, newChild: Node) -> bool:
        return newChild.node_type == NodeType.BuildingBlock

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        lhs = DocumentBase.clone(self, isCloneChildren, cloningListener)
        # Facade objects are reset to null.
        lhs.__building_blocks_cache = None
        lhs.__main_document = None
        return lhs

    @property
    def first_building_block(self) -> BuildingBlock:
        return self.get_child(NodeType.BuildingBlock, 0, False)

    @property
    def font_provider(self) -> DocumentFontProvider:
        doc = self.__main_document
        return doc.font_provider if doc is not None else None

    def get_building_block(self, gallery: BuildingBlockGallery, category: str, name: str) -> BuildingBlock:
        for block in self:
            if block.gallery == gallery and (category is None or block.category == category) and block.name == name:
                return block
        return None

    def get_theme_internal(self) -> Theme:
        return None

    @property
    def is_move_revisions_tracked(self) -> bool:
        return False

    @property
    def is_track_revisions_enabled(self) -> bool:
        # Do not track changes in glossary.
        return False

    @property
    def last_building_block(self) -> BuildingBlock:
        return self.get_child(NodeType.BuildingBlock, -1, False)

    @property
    def main_document(self) -> 'Document':
        return self.__main_document

    @main_document.setter
    def main_document(self, value: 'Document') -> None:
        self.__main_document = value

    @property
    def node_type(self) -> NodeType:
        return NodeType.GlossaryDocument

    def resume_track_revisions(self, revisionTypes: SuspendedRevisionTypes) -> None:
        # Do not track changes in glossary.
        pass

    def suspend_track_revisions(self, revisionTypes: SuspendedRevisionTypes) -> None:
        # Do not track changes in glossary.
        pass


from inspect import getattr_static as _static

GlossaryDocument.clone = _api.keywords(_static(GlossaryDocument, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])

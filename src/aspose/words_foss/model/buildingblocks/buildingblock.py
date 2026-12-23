from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.buildingblocks.buildingblockbehavior import BuildingBlockBehavior
    from aspose.words_foss.model.buildingblocks.buildingblockgallery import BuildingBlockGallery
    from aspose.words_foss.model.buildingblocks.buildingblocktype import BuildingBlockType
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.sections.sectioncollection import SectionCollection
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BuildingBlockBehavior = _lazy_import(globals(), 'BuildingBlockBehavior', 'aspose.words_foss.model.buildingblocks.buildingblockbehavior', 'BuildingBlockBehavior')
    BuildingBlockGallery = _lazy_import(globals(), 'BuildingBlockGallery', 'aspose.words_foss.model.buildingblocks.buildingblockgallery', 'BuildingBlockGallery')
    BuildingBlockType = _lazy_import(globals(), 'BuildingBlockType', 'aspose.words_foss.model.buildingblocks.buildingblocktype', 'BuildingBlockType')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    SectionCollection = _lazy_import(globals(), 'SectionCollection', 'aspose.words_foss.model.sections.sectioncollection', 'SectionCollection')


class BuildingBlock(CompositeNode):
    def __init__(self, glossaryDoc: 'GlossaryDocument') -> None:
        CompositeNode.__init__(self, glossaryDoc)
        self.__name = "(Empty Name)"
        self.__decorated = False
        self.__guid = "00000000-0000-0000-0000-000000000000"
        self.__description = ""
        self.__gallery = BuildingBlockGallery.Default
        self.__category = "(Empty Category)"
        self.__behavior = BuildingBlockBehavior.Default
        self.__style = ""
        self.__type = BuildingBlockType.Default
        self.__sections_cache = None

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_building_block_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_building_block_start(self)

    @property
    def behavior(self) -> BuildingBlockBehavior:
        return self.__behavior

    @behavior.setter
    def behavior(self, value: BuildingBlockBehavior) -> None:
        self.__behavior = value

    def can_insert(self, newChild: Node) -> bool:
        return newChild.node_type == NodeType.Section

    @property
    def category(self) -> str:
        return self.__category

    @category.setter
    def category(self, value: str) -> None:
        argumentutil.check_has_chars(value, "category")
        self.__category = value

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...

    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        lhs = CompositeNode.clone(self, isCloneChildren, cloningListener)
        # Facade objects are reset to null.
        lhs.__sections_cache = None
        return lhs

    @property
    def decorated(self) -> bool:
        return self.__decorated

    @decorated.setter
    def decorated(self, value: bool) -> None:
        self.__decorated = value

    @property
    def description(self) -> str:
        return self.__description

    @description.setter
    def description(self, value: str) -> None:
        argumentutil.check_not_null(value, "description")
        self.__description = value

    @property
    def first_section(self) -> 'Section':
        return self.get_child(NodeType.Section, 0, False)

    @property
    def gallery(self) -> BuildingBlockGallery:
        return self.__gallery

    @gallery.setter
    def gallery(self, value: BuildingBlockGallery) -> None:
        self.__gallery = value

    @property
    def guid(self) -> str:
        return self.__guid

    @guid.setter
    def guid(self, value: str) -> None:
        self.__guid = value

    @property
    def last_section(self) -> 'Section':
        return self.get_child(NodeType.Section, -1, False)

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        argumentutil.check_has_chars(value, "name")
        self.__name = value

    @property
    def node_type(self) -> NodeType:
        return NodeType.BuildingBlock

    @property
    def sections(self) -> SectionCollection:
        if self.__sections_cache is None:
            self.__sections_cache = SectionCollection(self)
        return self.__sections_cache

    def set_category_safe(self, category: str) -> None:
        if stringutil.has_chars(category):
            self.__category = category

    def set_name_safe(self, name: str) -> None:
        if stringutil.has_chars(name):
            self.__name = name

    @property
    def style(self) -> str:
        return self.__style

    @style.setter
    def style(self, value: str) -> None:
        argumentutil.check_not_null(value, "style")
        self.__style = value

    @property
    def type_(self) -> BuildingBlockType:
        return self.__type

    @type_.setter
    def type_(self, value: BuildingBlockType) -> None:
        self.__type = value

    type = type_


from inspect import getattr_static as _static

BuildingBlock.__init__ = _api.keywords(_static(BuildingBlock, '__init__'), False, [['glossaryDoc']])
BuildingBlock.clone = _api.keywords(_static(BuildingBlock, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])

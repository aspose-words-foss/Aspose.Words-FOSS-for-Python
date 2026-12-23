from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.markup.imarkupnode import IMarkupNode
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.markup.customxmlpropertycollection import CustomXmlPropertyCollection
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodeutil import is_inline_level_node
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    CustomXmlPropertyCollection = _lazy_import(globals(), 'CustomXmlPropertyCollection', 'aspose.words_foss.model.markup.customxmlpropertycollection', 'CustomXmlPropertyCollection')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    is_inline_level_node = _lazy_import(globals(), 'is_inline_level_node', 'aspose.words_foss.model.nodes.nodeutil', 'is_inline_level_node')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.document.visitoraction import VisitorAction


class SmartTag(CompositeNode, IMarkupNode):
    def __init__(self, doc: DocumentBase) -> None:
        super().__init__(doc)
        self.__element: str = ""
        self.__uri: str = ""
        self.__properties: CustomXmlPropertyCollection = CustomXmlPropertyCollection()

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_smart_tag_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_smart_tag_start(self)

    def can_insert(self, newChild: Node) -> bool:
        return is_inline_level_node(newChild)

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        lhs = CompositeNode.clone(self, isCloneChildren, cloningListener)
        lhs.__properties = self.__properties.clone()

        # Don't need to clone name and uri because they are strings (immutable).

        return lhs

    @property
    def element(self) -> str:
        return self.__element

    @element.setter
    def element(self, value: str) -> None:
        argumentutil.check_not_null(value, "Element")
        self.__element = value

    @property
    def level_i_markup_node(self) -> MarkupLevel:
        return MarkupLevel.Inline

    @property
    def node_type(self) -> NodeType:
        return NodeType.SmartTag

    @property
    def properties(self) -> CustomXmlPropertyCollection:
        return self.__properties

    def swap(self, rhs: SmartTag) -> None:
        temp_element = self.__element
        self.__element = rhs.__element
        rhs.__element = temp_element

        temp_uri = self.__uri
        self.__uri = rhs.__uri
        rhs.__uri = temp_uri

        temp_properties = self.__properties
        self.__properties = rhs.__properties
        rhs.__properties = temp_properties

    @overload
    def to_string(self) -> str: ...
    @overload
    def to_string(self, saveFormat: SaveFormat, /) -> str: ...
    @overload
    def to_string(self, saveOptions: SaveOptions, /) -> str: ...
    def to_string(self, saveFormat: SaveFormat | SaveOptions = ..., /) -> str:
        if saveFormat is not ...:
            return Node.to_string(self, saveFormat)
        return f"{Node.to_string(self)} {self.element}"

    def __str__(self) -> str:
        return self.to_string()

    @property
    def uri(self) -> str:
        return self.__uri

    @uri.setter
    def uri(self, value: str) -> None:
        argumentutil.check_not_null(value, "Uri")
        self.__uri = value


from inspect import getattr_static as _static

SmartTag.clone = _api.keywords(_static(SmartTag, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
SmartTag.to_string = _api.keywords(_static(SmartTag, 'to_string'), False, [[], ['saveFormat'], ['saveOptions']])

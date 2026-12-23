from __future__ import annotations
from typing import overload

from aspose.words_foss.model.fields.fields.indexandtables.indexandtablesentryattributemodifier import IndexAndTablesEntryAttributeModifier
from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.styles.stylecollection import StyleCollection


class ToaEntryAttributeModifier(IndexAndTablesEntryAttributeModifier, INodeModifier):
    def __init__(self, styles: StyleCollection, clearDirectFormatting: bool) -> None:
        IndexAndTablesEntryAttributeModifier.__init__(self, StyleIdentifier.TableOfAuthorities, styles)
        self.__clear_direct_formatting: bool = clearDirectFormatting

    def is_extra_direct_attribute(self, directAttrKey: int, directAttrValue: object, sourceInline: Inline) -> bool:
        return (
            self.__clear_direct_formatting
            or IndexAndTablesEntryAttributeModifier.is_extra_direct_attribute(self, directAttrKey, directAttrValue, sourceInline)
            or IndexAndTablesEntryAttributeModifier.is_minor_h_ansi_theme_font_attr(directAttrKey, directAttrValue)
        )

    @overload
    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def modify(self, referenceNode: Node, nodeToModify: Node, /) -> Node: ...
    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool = ..., cloningListener: INodeCloningListener = ..., /) -> Node:
        return IndexAndTablesEntryAttributeModifier.modify(self, referenceNode, nodeToModify)

    def modify_inline_node(self, sourceInline: Inline, modifiedInline: Inline) -> None:
        self.strip_extra_direct_attributes(sourceInline, modifiedInline)
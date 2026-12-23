from __future__ import annotations
from typing import overload

from aspose.words_foss.model.fields.fields.indexandtables.indexandtablesentryattributemodifier import IndexAndTablesEntryAttributeModifier
from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')


class IndexEntryAttributeModifier(IndexAndTablesEntryAttributeModifier, INodeModifier):
    def __init__(self, styleId: StyleIdentifier, styles: StyleCollection) -> None:
        super().__init__(styleId, styles)

    def is_extra_direct_attribute(self, directAttrKey: int, directAttrValue: object, sourceInline: Inline) -> bool:
        return (
            IndexEntryAttributeModifier.is_index_extra_direct_attribute(directAttrKey)
            or IndexAndTablesEntryAttributeModifier.is_extra_direct_attribute(self, directAttrKey, directAttrValue, sourceInline)
            or IndexAndTablesEntryAttributeModifier.is_minor_h_ansi_theme_font_attr(directAttrKey, directAttrValue)
        )

    @staticmethod
    def is_index_extra_direct_attribute(key: int) -> bool:
        return key == fontattr.Hidden

    @overload
    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def modify(self, referenceNode: Node, nodeToModify: Node, /) -> Node: ...
    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool = ..., cloningListener: INodeCloningListener = ..., /) -> Node:
        return IndexAndTablesEntryAttributeModifier.modify(self, referenceNode, nodeToModify)

    def modify_inline_node(self, sourceInline: Inline, modifiedInline: Inline) -> None:
        self.strip_extra_direct_attributes(sourceInline, modifiedInline)
from __future__ import annotations
from typing import overload
from aspose.words_foss.model.fields.fields.indexandtables.indexandtablesentryattributemodifier import IndexAndTablesEntryAttributeModifier
from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    ShapeBase = _lazy_import(globals(), 'ShapeBase', 'aspose.words_foss.model.drawing.shapebase', 'ShapeBase')


class TocHyperlinkEntryAttributeModifier(IndexAndTablesEntryAttributeModifier, INodeModifier):
    def __init__(self, tocStyleId: StyleIdentifier, styles: StyleCollection) -> None:
        IndexAndTablesEntryAttributeModifier.__init__(self, tocStyleId, styles)

    @staticmethod
    def extract_font(node: Node) -> Font:
        if isinstance(node, Inline):
            return node.font
        if isinstance(node, ShapeBase) and node.is_top_level and node.fallback_shape is not None:
            return node.font
        return None

    def get_attribute_from_default_style(self, attrKey: int) -> object:
        default_style = self.get_style(StyleIdentifier.DefaultParagraphFont)
        if default_style is None:
            return None
        return default_style.get_font_attr(attrKey, self.has_default_attribute_value(attrKey))

    def get_style(self, styleIdentifier: StyleIdentifier) -> Style:
        entry_style = self.entry_style
        if entry_style is None:
            return None
        return entry_style.styles.get_by_sti(styleIdentifier, True)

    @staticmethod
    def has_default_attribute_value(attrKey: int) -> bool:
        # Revision keys and internal keys
        if attrKey in (
            revisionattr.FormatRevision,
            revisionattr.InsertRevision,
            revisionattr.DeleteRevision,
            revisionattr.MoveFromRevision,
            revisionattr.MoveToRevision,
            fontattr.Sys_Symbol,
        ):
            return False
        return True

    def is_defined_via_style(self, attrKey: int, sourceInline: Inline) -> bool:
        hyperlink_style = self.get_style(StyleIdentifier.Hyperlink)
        return (
            self.style_attr_value_differs_from_default(hyperlink_style, attrKey, sourceInline)
            or self.style_attr_value_differs_from_default(self.entry_style, attrKey, sourceInline)
        )

    def is_extra_direct_attribute(self, directAttrKey: int, directAttrValue: object, sourceInline: Inline) -> bool:
        return (
            self.is_specific_hyperlink_attribute(directAttrKey)
            or IndexAndTablesEntryAttributeModifier.is_extra_direct_attribute(
                self, directAttrKey, directAttrValue, sourceInline)
            or self.is_defined_via_style(directAttrKey, sourceInline)
            or self.is_minor_h_ansi_theme_font_attr(directAttrKey, directAttrValue)
        )

    @staticmethod
    def is_specific_hyperlink_attribute(attrKey: int) -> bool:
        # Normally, color and underline are defined by Hyperlink style.
        # Word strips them regardless of the value.
        # And it even does not matter if they are really defined in Hyperlink style.
        return attrKey in (
            fontattr.Color,
            fontattr.ThemeColor,
            fontattr.ThemeShade,
            fontattr.ThemeTint,
            fontattr.Underline,
        )

    @overload
    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def modify(self, referenceNode: Node, nodeToModify: Node, /) -> Node: ...
    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool = ..., cloningListener: INodeCloningListener = ..., /) -> Node:
        if modifyChildren is ...:
            # The two-argument call resolves to the inherited Modify(Node, Node).
            return IndexAndTablesEntryAttributeModifier.modify(self, referenceNode, nodeToModify)

        modified_node = IndexAndTablesEntryAttributeModifier.modify(self, referenceNode, nodeToModify)
        if not self.set_hyperlink_style(modified_node):
            for node in NodeRange(modified_node, modified_node):
                self.set_hyperlink_style(node)

        return modified_node

    def modify_inline_node(self, sourceInline: Inline, modifiedInline: Inline) -> None:
        self.strip_extra_direct_attributes(sourceInline, modifiedInline)

    @staticmethod
    def set_hyperlink_style(node: Node) -> bool:
        font = TocHyperlinkEntryAttributeModifier.extract_font(node)
        if font is None:
            return False

        # It's interesting that font attributes defined by Hyperlink style are ignored by MS Word in TOC.
        # "Reveal formatting" shows these attributes, but the text does not get them.
        # This Word behavior breaks if character style other than Hyperlink is used, even if it is just cloned from Hyperlink.
        font.style_identifier = StyleIdentifier.Hyperlink
        return True

    def style_attr_value_differs_from_default(self, style: Style, attrKey: int, sourceInline: Inline) -> bool:
        if style is None:
            return False

        attr_value = style.get_font_attr(attrKey, False)
        if attr_value is None:
            # It's not defined. Hence, does not differ from default.
            return False
        elif isinstance(attr_value, AttrBoolEx):
            # Always clear direct toggle attributes if they are defined in the TOC or HyperLink style.
            return True
        else:
            # Otherwise, compare with the default value and inline value.
            default_attr_value = self.get_attribute_from_default_style(attrKey)
            if attr_value == default_attr_value:
                # WORDSNET-10392 Clear direct attribute only if inline attribute equals to style attribute.
                inline_attr_value = sourceInline.run_pr.fetch_attr(attrKey)
                return attr_value == inline_attr_value

            return False
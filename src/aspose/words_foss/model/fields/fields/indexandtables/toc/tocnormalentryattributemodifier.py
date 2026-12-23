from __future__ import annotations
from typing import overload

from aspose.words_foss.model.fields.fields.indexandtables.indexandtablesentryattributemodifier import IndexAndTablesEntryAttributeModifier
from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
else:
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    NodeEnumerator = _lazy_import(globals(), 'NodeEnumerator', 'aspose.words_foss.model.nodes.navigation.nodeenumerator', 'NodeEnumerator')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')


class TocNormalEntryAttributeModifier(IndexAndTablesEntryAttributeModifier, INodeModifier):
    def __init__(self, tocStyleId: StyleIdentifier, styles: StyleCollection, copyCharStyleAttributes: bool) -> None:
        super().__init__(tocStyleId, styles)
        self.__copy_char_style_attributes: bool = copyCharStyleAttributes

    def add_direct_attributes_for_char_style(self, sourceInline: Inline, modifiedInline: Inline) -> None:
        if not self.__copy_char_style_attributes:
            return

        if self.entry_style is None:
            return

        char_style_pr = sourceInline.character_style.get_expanded_run_pr(RunPrExpandFlags.Normal)
        source_run_pr = sourceInline.run_pr
        modified_run_pr = modifiedInline.run_pr

        for attr_idx in range(char_style_pr.count):
            char_style_attr_key = char_style_pr.get_key(attr_idx)
            char_style_attr_value = char_style_pr[char_style_attr_key]

            if self.is_stripped_uncoditionally(char_style_attr_key):
                continue

            is_handled_by_keeping_direct_formatting = source_run_pr[char_style_attr_key] is not None
            if is_handled_by_keeping_direct_formatting:
                continue

            # Add a direct formatting so that entry formatting in TOC
            # matches source entry formatting via character style.
            if isinstance(char_style_attr_value, AttrBoolEx):
                # If the toggle is turned off via character style it does not differ from the case when it is not set at all.
                # Ignore toggled off AttrBoolEx.
                # It is assumed that all AttrBoolEx'es are False by default.
                attr_toggled_on = (char_style_attr_value == AttrBoolEx.True_)
                if attr_toggled_on and not self.resolved_attr_value_matches_paragraph_style(char_style_attr_key, sourceInline):
                    # For toggle attributes, add a toggle to TOC paragraph style value.
                    # Resolved value from the source won't work.
                    modified_run_pr.add(char_style_attr_key, AttrBoolEx.Toggle)
            elif not self.resolved_attr_value_matches_paragraph_style(char_style_attr_key, sourceInline):
                # For normal attributes, just add the attribute value to keep formatting set by character style in TOC.
                modified_run_pr.add(char_style_attr_key, char_style_attr_value)

    @overload
    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def modify(self, referenceNode: Node, nodeToModify: Node, /) -> Node: ...
    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool = ..., cloningListener: INodeCloningListener = ..., /) -> Node:
        return IndexAndTablesEntryAttributeModifier.modify(self, referenceNode, nodeToModify)

    def modify_inline_node(self, sourceInline: Inline, modifiedInline: Inline) -> None:
        self.strip_extra_direct_attributes(sourceInline, modifiedInline)
        self.add_direct_attributes_for_char_style(sourceInline, modifiedInline)

    @overload
    @staticmethod
    def strip_inline_font_attrs_for_toc(node: Node, /) -> None: ...
    @overload
    @staticmethod
    def strip_inline_font_attrs_for_toc(self, strippingRange: NodeRange, /) -> None: ...
    def strip_inline_font_attrs_for_toc(self, node: Node | NodeRange = ..., /) -> None:
        if not isinstance(self, TocNormalEntryAttributeModifier):
            # Static overload: self is the node to strip.
            target = self
            stripper = TocNormalEntryAttributeModifier(
                StyleIdentifier.DefaultParagraphFont,
                target.document.styles,
                True)
            stripper.strip_inline_font_attrs_for_toc(NodeRange(target, target))
            return

        # Instance overload: self is the stripper, node is the NodeRange.
        strippingRange = node
        stripping_enumerator = NodeEnumerator(strippingRange)
        while stripping_enumerator.move_to_next_node():
            current_node = stripping_enumerator.current_node
            if isinstance(current_node, Inline):
                self.strip_extra_direct_attributes(current_node, current_node)
from __future__ import annotations

from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import enumutilpal
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
else:
    enumutilpal = _lazy_import(globals(), 'enumutilpal', 'aspose.foundation.base', 'enumutilpal')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')


class IndexAndTablesEntryAttributeModifier:
    __keep_this_attribute: int = -1

    def __init__(self, styleId: StyleIdentifier, styles: StyleCollection) -> None:
        self.__entry_style = styles.get_by_sti(styleId, True)

    @staticmethod
    def accept_revisions(node: Inline) -> None:
        node.run_pr.accept_format_revision()
        node.run_pr.remove(revisionattr.InsertRevision)

    @staticmethod
    def direct_attr_duplicates_inherited_value(directAttrKey: int, directAttribute: object, sourceInline: Inline) -> bool:
        inherited_attribute = inlinehelper.fetch_inherited_attr(sourceInline, directAttrKey)
        return enumutilpal.enum_or_int_equals(directAttribute, inherited_attribute)

    @property
    def entry_style(self) -> Style:
        return self.__entry_style

    def is_extra_direct_attribute(self, directAttrKey: int, directAttrValue: object, sourceInline: Inline) -> bool:
        return (
            self.is_stripped_uncoditionally(directAttrKey)
            or self.direct_attr_duplicates_inherited_value(directAttrKey, directAttrValue, sourceInline)
            or self.is_extra_toggle_attribute(directAttrKey, directAttrValue, sourceInline)
        )

    def is_extra_toggle_attribute(self, directAttrKey: int, directAttrValue: object, sourceInline: Inline) -> bool:
        # Check toggle attributes only.
        if not isinstance(directAttrValue, AttrBoolEx):
            return False

        # DM: Oddly enough, Word seems to clear a direct toggle attribute when copying to TOC...
        # ...if the same attribute is set via character style.
        # It looks like this happens regardless of the actual resolved attribute value for the source or destination run.
        # I cannot explain it logically. Just trying to reproduce it.
        resolved_char_style_attr = sourceInline.character_style.get_font_attr(directAttrKey, False)
        is_toggled_on_via_char_style = resolved_char_style_attr == AttrBoolEx.True_

        return is_toggled_on_via_char_style or self.resolved_attr_value_matches_paragraph_style(directAttrKey, sourceInline)

    @overload
    @staticmethod
    def is_minor_h_ansi_theme_font_attr(attrKey: int, attrValue: object, /) -> bool: ...
    @overload
    @staticmethod
    def is_minor_h_ansi_theme_font_attr(attrValue: object, /) -> bool: ...
    @staticmethod
    def is_minor_h_ansi_theme_font_attr(attrKey: int | object, attrValue: object = ..., /) -> bool:
        if attrValue is ...:
            # One-argument form: attrKey is the attribute value itself.
            font_name = attrKey
            if not isinstance(font_name, ComplexFontName):
                return False
            if not font_name.is_theme_font:
                return False
            return font_name.theme_font_core == ThemeFontCore.MinorHAnsi

        # Two-argument form: only the ascii and other names carry a minor hAnsi theme font.
        if attrKey == fontattr.NameAscii or attrKey == fontattr.NameOther:
            return IndexAndTablesEntryAttributeModifier.is_minor_h_ansi_theme_font_attr(attrValue)

        # MS Word doesn't strip `cstheme` and `eastAsiaTheme` attrs. Let's declare it explicitly.
        return False

    @staticmethod
    def is_stripped_uncoditionally(attrKey: int) -> bool:
        # It seems like font size specified directly is always ignored when building an INDEX, TOC or TOA.
        return (
            attrKey == fontattr.Size
            or attrKey == fontattr.SizeBi
            # WORDSNET-25674 TOC items inherit style formatting after update fields.
            or attrKey == fontattr.Istd
        )

    def list_extra_direct_attributes(self, inline: Inline) -> list[int]:
        run_pr = inline.run_pr

        # Something like List would be cleaner, but I don't like boxing/un-boxing in this case.
        # It's a pity we can't use generics.
        direct_attributes: list[int] = [0] * run_pr.count

        for attr_idx in range(run_pr.count):
            direct_attr_key = run_pr.get_key(attr_idx)
            direct_attr_value = run_pr.get_direct_attr(direct_attr_key)

            # We could place all attributes to delete in the beginning of the array without gaps.
            # But I don't think it is worth complicating the logic.
            direct_attributes[attr_idx] = (
                direct_attr_key
                if self.is_extra_direct_attribute(direct_attr_key, direct_attr_value, inline)
                else self.__keep_this_attribute
            )

        return direct_attributes

    def modify(self, referenceNode: Node, nodeToModify: Node) -> Node:

        if not self.__modify_node_pair(referenceNode, nodeToModify):
            # WORDSNET-18798 modify SDT nested inline nodes.
            if referenceNode.node_type == NodeType.StructuredDocumentTag:
                reference_range: NodeEnumerator = NodeRange(referenceNode, referenceNode).get_enumerator()
                modified_range: NodeEnumerator = NodeRange(nodeToModify, nodeToModify).get_enumerator()

                while reference_range.move_to_next_node() and modified_range.move_to_next_node():
                    self.__modify_node_pair(reference_range.current_node, modified_range.current_node)

        return nodeToModify

    @overload
    def modify_inline_node(self, sourceInline: Inline, modifiedInline: Inline, /) -> None: ...
    @overload
    def modify_inline_node(self, referenceNode: Node, nodeToModify: Node, /) -> bool: ...
    def modify_inline_node(self, sourceInline: Inline | Node, modifiedInline: Inline | Node, /) -> None | bool:
        # The Node overload: a pair that is not two inline nodes is left alone.
        if not isinstance(sourceInline, Inline) or not isinstance(modifiedInline, Inline):
            return False

        # The Inline overload is abstract: a derived class processes inline nodes.
        raise NotImplementedError

    def __modify_node_pair(self, referenceNode: Node, nodeToModify: Node) -> bool:
        reference_inline = referenceNode if isinstance(referenceNode, Inline) else None
        modified_inline = nodeToModify if isinstance(nodeToModify, Inline) else None
        if reference_inline is None or modified_inline is None:
            return False

        # Derived classes process nodes differently for different field types.
        self.accept_revisions(modified_inline)
        self.modify_inline_node(reference_inline, modified_inline)
        return True

    @staticmethod
    def remove_list_of_attrs(attrCollection: AttrCollection, attrsToRemove: list[int]) -> None:
        # Remove duplicated attributes.
        for attr in attrsToRemove:
            if attr != IndexAndTablesEntryAttributeModifier.__keep_this_attribute:
                attrCollection.remove(attr)

    def resolved_attr_value_matches_paragraph_style(self, attrKey: int, sourceInline: Inline) -> bool:
        if self.__entry_style is None:
            return False

        # That will be the attribute value in the INDEX, TOC or TOA in the absence of direct formatting.
        resolved_paragraph_style_attr = self.__entry_style.get_font_attr(attrKey, True)

        # This is the resolved attribute value of the source node.
        resolved_source_attr = sourceInline.font.fetch_attr(attrKey)

        # Do not add direct formatting in INDEX, TOC or TOA if the resolved attributes match without it.
        return resolved_source_attr == resolved_paragraph_style_attr

    def strip_extra_direct_attributes(self, sourceInline: Inline, modifiedInline: Inline) -> None:
        extra_direct_attributes = self.list_extra_direct_attributes(sourceInline)
        self.remove_list_of_attrs(modifiedInline.run_pr, extra_direct_attributes)
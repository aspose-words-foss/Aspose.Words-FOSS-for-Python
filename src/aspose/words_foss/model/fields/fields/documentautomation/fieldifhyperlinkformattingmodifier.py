from __future__ import annotations

from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.fields.fieldcharcounter import FieldCharCounter
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    FieldCharCounter = _lazy_import(globals(), 'FieldCharCounter', 'aspose.words_foss.model.fields.fieldcharcounter', 'FieldCharCounter')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')


class FieldIfHyperlinkFormattingModifier(INodeModifier):

    def __init__(self, document: Document) -> None:
        super().__init__()
        self.__field_char_counter: FieldCharCounter = FieldCharCounter()
        self.__document: Document = document
        self.__not_hyperlink_specific_attributes: RunPr | None = None

    def add_not_hyperlink_specific_attributes(self, runPr: RunPr) -> None:
        attributes = self.not_hyperlink_specific_attributes
        for key in attributes.get_keys():
            if runPr.contains_key(key):
                runPr.remove(key)
            else:
                runPr.add(key, attributes[key])

    def is_hyperlink_field_result(self) -> bool:
        return (
            self.__field_char_counter.is_in_field_result
            and self.__field_char_counter.current_field.field_type == FieldType.FieldHyperlink
        )

    @staticmethod
    def is_specific_hyperlink_attribute(attrKey: int) -> bool:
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
    def modify(self, node: Node, modifyChildren: bool, /) -> None: ...
    def modify(self, referenceNode: Node, nodeToModify: Node | bool, modifyChildren: bool = ..., cloningListener: INodeCloningListener = ..., /) -> Node | None:
        if isinstance(nodeToModify, bool):
            node = referenceNode
            modify_children = nodeToModify
            self.__field_char_counter.visit_node(node)
            self.modify_hyperlink_field_result(node)
            if not modify_children or not node.is_composite:
                return None
            for child in node:
                self.modify(child, True)
            return None
        self.modify(nodeToModify, modifyChildren)
        return nodeToModify

    def modify_hyperlink_field_result(self, node: Node) -> None:
        if not isinstance(node, Inline):
            return
        if not self.is_hyperlink_field_result():
            return
        self.remove_hyperlink_specific_attributes(node.run_pr)
        self.add_not_hyperlink_specific_attributes(node.run_pr)
        node.run_pr.remove(fontattr.Istd)

    @property
    def not_hyperlink_specific_attributes(self) -> RunPr:
        if self.__not_hyperlink_specific_attributes is None:
            hyperlink_style = self.__document.styles.get_by_sti(StyleIdentifier.Hyperlink, False)
            if hyperlink_style is not None:
                self.__not_hyperlink_specific_attributes = hyperlink_style.get_expanded_run_pr(RunPrExpandFlags.Normal)
                for key in self.__not_hyperlink_specific_attributes.get_keys():
                    if FieldIfHyperlinkFormattingModifier.is_specific_hyperlink_attribute(key):
                        self.__not_hyperlink_specific_attributes.remove(key)
            else:
                self.__not_hyperlink_specific_attributes = RunPr()
        return self.__not_hyperlink_specific_attributes

    @staticmethod
    def remove_hyperlink_specific_attributes(runPr: RunPr) -> None:
        for key in runPr.get_keys():
            if FieldIfHyperlinkFormattingModifier.is_specific_hyperlink_attribute(key):
                runPr.remove(key)
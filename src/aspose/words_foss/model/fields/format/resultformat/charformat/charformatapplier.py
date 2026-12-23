from __future__ import annotations
from aspose.words_foss.model.fields.format.resultformat.charformat.defaultformatapplier import DefaultFormatApplier
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.model.nodes import nodeutil
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')


class CharFormatApplier(DefaultFormatApplier):
    def __init__(self, formattingSource: Inline) -> None:
        super().__init__(formattingSource.get_expanded_run_pr(RunPrExpandFlags.Normal), [fontattr.Bidi])

    def adjust_paragraph_break_run_pr(self, original: RunPr, owner: Node) -> RunPr:
        result = self.adjust_run_pr(original, owner)
        original.mirror_to(result, fontattr.RsidR, fontattr.RsidRPr)
        return result

    def adjust_run_pr(self, original: RunPr, owner: Node) -> RunPr:
        result = super().adjust_run_pr(original, owner)

        # Since the source formatting contains expanded values we may not need some of them
        # if the result node inherits the same values. Remove duplicated ones.
        inherited_attrs = CharFormatApplier.get_inherited_run_pr_attrs(owner)
        result.remove_equals(inherited_attrs)

        return result

    def apply_format_core(self, result: NodeRange) -> None:
        super().apply_format_core(result)

        start = nodeutil.get_ancestor_or_self(result.start.node, NodeType.Paragraph)
        if not isinstance(start, Paragraph):
            return

        end = nodeutil.get_ancestor_or_self(result.end.node, NodeType.Paragraph)
        if start is end:
            return

        for node in result:
            if node.node_type != NodeType.Paragraph:
                continue

            paragraph = node
            previous_paragraph = paragraph.previous_sibling_of_type(NodeType.Paragraph)
            if previous_paragraph is not None:
                previous_paragraph.paragraph_break_run_pr = self.adjust_paragraph_break_run_pr(
                    previous_paragraph.paragraph_break_run_pr,
                    previous_paragraph)

    @staticmethod
    def get_inherited_run_pr_attrs(source: Node) -> RunPr:
        inherited_formatting_flag = RunPrExpandFlags.NoDirectFormatting

        node_type = source.node_type
        if node_type == NodeType.Paragraph:
            paragraph = source
            inherited_attrs = paragraph.get_expanded_paragraph_break_run_pr(inherited_formatting_flag)
        elif node_type in (NodeType.Run, NodeType.Shape, NodeType.SpecialChar):
            inline = source
            inherited_attrs = inline.get_expanded_run_pr_i_inline(inherited_formatting_flag)
        elif node_type == NodeType.StructuredDocumentTag:
            sdt = source
            inherited_attrs = RunPr()
            inlinehelper.expand_run_pr(
                sdt.document,
                sdt.get_ancestor(NodeType.Paragraph),
                sdt.contents_run_pr,
                inherited_attrs,
                inherited_formatting_flag)
        else:
            raise ArgumentOutOfRangeException()

        # The style identifier itself is not an inherited attribute.
        inherited_attrs.remove(fontattr.Istd)

        return inherited_attrs
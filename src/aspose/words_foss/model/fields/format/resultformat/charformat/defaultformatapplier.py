from __future__ import annotations

from typing import overload

from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.text.runpr import RunPr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')


class DefaultFormatApplier(IFieldResultFormatApplier):
    @overload
    def __init__(self, formattingSource: Inline, /) -> None: ...
    @overload
    def __init__(self, formattingSourceRunPr: RunPr, ignoredAttributes: list[int], /) -> None: ...
    def __init__(self, formattingSource: Inline | RunPr, ignoredAttributes: list[int] = ..., /) -> None:
        if ignoredAttributes is Ellipsis:
            DefaultFormatApplier.__init__(
                self,
                formattingSource.run_pr,
                [fontattr.Bidi, fontattr.Hidden],
            )
            return
        self.__formatting_source_run_pr: RunPr = formattingSource
        self.__ignored_attributes: list[int] = ignoredAttributes

    def adjust_run_pr(self, original: RunPr, owner: Node) -> RunPr:
        source_clone: RunPr = attrcollectionextension.clone(self.__formatting_source_run_pr)
        original.mirror_to(source_clone, *self.__ignored_attributes)
        return source_clone

    def apply_format(self, result: NodeRange) -> None:
        self.apply_format_core(result)

    def apply_format_core(self, result: NodeRange) -> None:
        for node in result:
            node_type = node.node_type
            if node_type in (NodeType.Run, NodeType.Shape, NodeType.SpecialChar):
                inline: IInline = node
                inline.run_pr_i_inline = self.adjust_run_pr(inline.run_pr_i_inline, node)
            elif node_type == NodeType.StructuredDocumentTag:
                sdt: StructuredDocumentTag = node
                sdt.contents_run_pr = self.adjust_run_pr(sdt.contents_run_pr, node)
            else:
                # Do nothing.
                pass
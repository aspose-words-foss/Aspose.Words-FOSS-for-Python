from __future__ import annotations
from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.format.resultformat.mergeformat.oldresultenumerator import OldResultEnumerator
    from aspose.words_foss.model.fields.format.resultformat.mergeformat.newresultenumerator import NewResultEnumerator
else:
    OldResultEnumerator = _lazy_import(globals(), 'OldResultEnumerator', 'aspose.words_foss.model.fields.format.resultformat.mergeformat.oldresultenumerator', 'OldResultEnumerator')
    NewResultEnumerator = _lazy_import(globals(), 'NewResultEnumerator', 'aspose.words_foss.model.fields.format.resultformat.mergeformat.newresultenumerator', 'NewResultEnumerator')


class MergeFormatApplier(IFieldResultFormatApplier):
    def __init__(self, oldResultNodes: list[Node], oldStartParagraph: Paragraph, oldEndParagraph: Paragraph) -> None:
        self.__old_result_nodes: list[Node] = oldResultNodes
        self.__old_start_paragraph: Paragraph = oldStartParagraph
        self.__old_end_paragraph: Paragraph = oldEndParagraph

    def apply_format(self, result: NodeRange) -> None:
        old_result_enumerator = OldResultEnumerator(self.__old_result_nodes, self.__old_start_paragraph)

        new_result_start_paragraph = result.start.node.get_ancestor(NodeType.Paragraph)
        new_result_end_paragraph = result.end.node.get_ancestor(NodeType.Paragraph)

        NewResultEnumerator.merge_format(
            result,
            new_result_start_paragraph,
            new_result_end_paragraph,
            old_result_enumerator,
            self.__old_end_paragraph,
        )
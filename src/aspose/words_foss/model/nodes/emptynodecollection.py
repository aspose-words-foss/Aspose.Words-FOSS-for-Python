from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.emptycompositenode import EmptyCompositeNode
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
else:
    EmptyCompositeNode = _lazy_import(globals(), 'EmptyCompositeNode', 'aspose.words_foss.model.nodes.emptycompositenode', 'EmptyCompositeNode')


def create_empty() -> NodeCollection:
    return EmptyCompositeNode().get_child_nodes(NodeType.Any, False)
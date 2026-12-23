from __future__ import annotations
from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.commentidsregenerator import CommentIdsRegenerator
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
else:
    CommentIdsRegenerator = _lazy_import(globals(), 'CommentIdsRegenerator', 'aspose.words_foss.model.text.commentidsregenerator', 'CommentIdsRegenerator')


class CommentIdsRegeneratorNodeModifier(INodeModifier):
    def __init__(self) -> None:
        super().__init__()
        self.__comment_ids_regenerator: CommentIdsRegenerator = CommentIdsRegenerator()

    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool, cloningListener: INodeCloningListener) -> Node:
        self.__comment_ids_regenerator.regenerate_comment_ids(nodeToModify)
        return nodeToModify
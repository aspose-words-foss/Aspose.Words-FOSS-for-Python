from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.manipulation.inodecopierlistener import INodeCopierListener

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange


class CompositeNodeCopierListener(INodeCopierListener):
    def __init__(self) -> None:
        super().__init__()
        self.__listeners: list[INodeCopierListener] = []

    def add(self, listener: INodeCopierListener) -> None:
        self.__listeners.append(listener)

    def notify_node_cloned(self, source: 'Node', clone: 'Node') -> None:
        for listener in self.__listeners:
            listener.notify_node_cloned(source, clone)

    def notify_node_range_copied(self, sourceRange: 'NodeRange', insertedRange: 'NodeRange') -> None:
        for listener in self.__listeners:
            listener.notify_node_range_copied(sourceRange, insertedRange)

    def remove(self, listener: INodeCopierListener) -> None:
        if listener in self.__listeners:
            self.__listeners.remove(listener)
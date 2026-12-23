from __future__ import annotations

from enum import IntEnum
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.nodes.inodechangingcallback import INodeChangingCallback
    from aspose.words_foss.model.nodes.nodechangingargs import NodeChangingArgs
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class NodeChangingCallbackChain:
    class ChainItem:
        def __init__(self, callback: INodeChangingCallback) -> None:
            self.__callback: INodeChangingCallback = callback
            self.__next_chain_item: NodeChangingCallbackChain.ChainItem = None

        @property
        def callback(self) -> INodeChangingCallback:
            return self.__callback

        @property
        def next_chain_item(self) -> NodeChangingCallbackChain.ChainItem:
            return self.__next_chain_item

        @next_chain_item.setter
        def next_chain_item(self, value: NodeChangingCallbackChain.ChainItem) -> None:
            self.__next_chain_item = value

    class NodeState(IntEnum):
        Inserting = 0
        Inserted = 1
        Removing = 2
        Removed = 3

        @classmethod
        def _missing_(cls, value):
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    def __init__(self) -> None:
        self.__user_callback: INodeChangingCallback = None
        self.__root_chain_item: NodeChangingCallbackChain.ChainItem = None

    def add_internal_callback(self, callback: INodeChangingCallback) -> None:

        chain_item_to_add = NodeChangingCallbackChain.ChainItem(callback)
        if self.__root_chain_item is None:
            self.__root_chain_item = chain_item_to_add
            return

        chain_item = self.__root_chain_item
        while chain_item.next_chain_item is not None:
            chain_item = chain_item.next_chain_item

        chain_item.next_chain_item = chain_item_to_add

    @property
    def is_empty(self) -> bool:
        return (self.__root_chain_item is None) and (self.__user_callback is None)

    @overload
    def node_changing(self, nodeState: NodeChangingCallbackChain.NodeState, args: NodeChangingArgs, /) -> None: ...
    @overload
    def node_changing(callback: INodeChangingCallback, nodeState: NodeChangingCallbackChain.NodeState, args: NodeChangingArgs, /) -> None: ...
    def node_changing(self, nodeState: NodeChangingCallbackChain.NodeState | INodeChangingCallback, args: NodeChangingArgs | NodeChangingCallbackChain.NodeState, args_3: NodeChangingArgs = ..., /) -> None:
        if isinstance(self, NodeChangingCallbackChain):
            # Instance form: NodeChanging(NodeState nodeState, NodeChangingArgs args).

            # 1. Invoke internal callbacks.
            next_chain_item = None
            chain_item = self.__root_chain_item
            while chain_item is not None:
                next_chain_item = chain_item.next_chain_item
                NodeChangingCallbackChain.node_changing(chain_item.callback, nodeState, args)
                chain_item = next_chain_item

            # 2. Invoke a user callback if any.
            if self.__user_callback is not None:
                NodeChangingCallbackChain.node_changing(self.__user_callback, nodeState, args)
            return

        # Static form: NodeChanging(INodeChangingCallback callback, NodeState nodeState, NodeChangingArgs args).
        callback = self
        if nodeState == NodeChangingCallbackChain.NodeState.Inserting:
            callback.node_inserting(args)
        elif nodeState == NodeChangingCallbackChain.NodeState.Inserted:
            callback.node_inserted(args)
        elif nodeState == NodeChangingCallbackChain.NodeState.Removing:
            callback.node_removing(args)
        elif nodeState == NodeChangingCallbackChain.NodeState.Removed:
            callback.node_removed(args)
        else:
            raise ArgumentOutOfRangeException("nodeState")

    def node_inserted(self, args: NodeChangingArgs) -> None:
        self.node_changing(NodeChangingCallbackChain.NodeState.Inserted, args)

    def node_inserting(self, args: NodeChangingArgs) -> None:
        self.node_changing(NodeChangingCallbackChain.NodeState.Inserting, args)

    def node_removed(self, args: NodeChangingArgs) -> None:
        self.node_changing(NodeChangingCallbackChain.NodeState.Removed, args)

    def node_removing(self, args: NodeChangingArgs) -> None:
        self.node_changing(NodeChangingCallbackChain.NodeState.Removing, args)

    def remove_internal_callback(self, callback: INodeChangingCallback) -> bool:

        last_chain_item = None
        chain_item = self.__root_chain_item
        while chain_item is not None:
            if chain_item.callback is callback:
                if chain_item is self.__root_chain_item:
                    self.__root_chain_item = chain_item.next_chain_item
                else:
                    last_chain_item.next_chain_item = chain_item.next_chain_item

                chain_item.next_chain_item = None
                return True

            last_chain_item = chain_item
            chain_item = chain_item.next_chain_item

        return False

    @property
    def user_callback(self) -> INodeChangingCallback:
        return self.__user_callback

    @user_callback.setter
    def user_callback(self, value: INodeChangingCallback) -> None:
        self.__user_callback = value
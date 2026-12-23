from __future__ import annotations

from abc import abstractmethod
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nodes.nodechangingargs import NodeChangingArgs
    from aspose.words_foss.model.nodes.nodechangingaction import NodeChangingAction
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NodeChangingArgs = _lazy_import(globals(), 'NodeChangingArgs', 'aspose.words_foss.model.nodes.nodechangingargs', 'NodeChangingArgs')
    NodeChangingAction = _lazy_import(globals(), 'NodeChangingAction', 'aspose.words_foss.model.nodes.nodechangingaction', 'NodeChangingAction')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.inodechangingcallback import INodeChangingCallback
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.suspendedrevisiontypes import SuspendedRevisionTypes


class DocumentBase_partial_part_1:
    def add_internal_node_changing_callback(self, callback: INodeChangingCallback) -> None:
        self._DocumentBase__node_changing_callback_chain.add_internal_callback(callback)

    def after_event(self, args: NodeChangingArgs) -> None:
        chain = self._DocumentBase__node_changing_callback_chain
        if chain.is_empty:
            return
        if args.action == NodeChangingAction.Insert:
            chain.node_inserted(args)
        elif args.action == NodeChangingAction.Remove:
            chain.node_removed(args)
        else:
            raise InvalidOperationException("Unknown node changed action.")

    def before_event(self, args: NodeChangingArgs) -> None:
        chain = self._DocumentBase__node_changing_callback_chain
        if chain.is_empty:
            return
        if args.action == NodeChangingAction.Insert:
            chain.node_inserting(args)
        elif args.action == NodeChangingAction.Remove:
            chain.node_removing(args)
        else:
            raise InvalidOperationException("Unknown node changed action.")

    def internal_event(self, node: Node, oldParent: Node, newParent: Node, action: NodeChangingAction) -> NodeChangingArgs:
        # Indicate the document was modified by the user.
        self._DocumentBase__tree_change_count += 1
        if not self._DocumentBase__node_changing_callback_chain.is_empty:
            return NodeChangingArgs(node, oldParent, newParent, action)
        return None

    @property
    def is_mapped_custom_xml_update_suspended(self) -> bool:
        return self._DocumentBase__suspend_mapped_custom_xml_update > 0

    @property
    @abstractmethod
    def is_move_revisions_tracked(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_track_revisions_enabled(self) -> bool:
        raise NotImplementedError

    def mark_changed(self) -> None:
        self._DocumentBase__tree_change_count += 1

    @property
    def node_changing_callback(self) -> INodeChangingCallback:
        return self._DocumentBase__node_changing_callback_chain.user_callback

    @node_changing_callback.setter
    def node_changing_callback(self, value: INodeChangingCallback) -> None:
        self._DocumentBase__node_changing_callback_chain.user_callback = value

    def remove_internal_node_changing_callback(self, callback: INodeChangingCallback) -> bool:
        return self._DocumentBase__node_changing_callback_chain.remove_internal_callback(callback)

    def resume_mapped_custom_xml_update(self) -> None:
        self._DocumentBase__suspend_mapped_custom_xml_update -= 1

    @abstractmethod
    def resume_track_revisions(self, revisionTypes: SuspendedRevisionTypes) -> None:
        raise NotImplementedError

    def suspend_mapped_custom_xml_update(self) -> None:
        self._DocumentBase__suspend_mapped_custom_xml_update += 1

    @abstractmethod
    def suspend_track_revisions(self, revisionTypes: SuspendedRevisionTypes) -> None:
        raise NotImplementedError

    @property
    def tree_change_count(self) -> int:
        return self._DocumentBase__tree_change_count
from __future__ import annotations

from typing import TYPE_CHECKING, overload

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.manipulation.inodecopierlistener import INodeCopierListener
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.nodes.manipulation.ifieldremoverfilter import IFieldRemoverFilter
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
    from aspose.words_foss.model.nodes.manipulation.nodecopieroptions import NodeCopierOptions
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange


class NodeCopier_partial_part_2:
    @overload
    @staticmethod
    def copy(sourceRange: NodeRange, referenceNode: Node, /) -> None: ...
    @overload
    @staticmethod
    def copy(sourceRange: NodeRange, referenceNode: Node, modifier: INodeModifier, /) -> None: ...
    @overload
    @staticmethod
    def copy(sourceRange: NodeRange, referenceNode: Node, nodeCloningListener: INodeCloningListener, /) -> None: ...
    @overload
    @staticmethod
    def copy(sourceRange: NodeRange, referenceNode: Node, modifier: INodeModifier, nodeCloningListener: INodeCloningListener, /) -> None: ...
    @overload
    @staticmethod
    def copy(sourceRange: NodeRange, referenceNode: Node, modifier: INodeModifier, nodeCloningListener: INodeCloningListener, options: NodeCopierOptions, /) -> None: ...
    @overload
    @staticmethod
    def copy(self) -> None: ...
    @staticmethod
    def copy(sourceRange: NodeRange = ..., referenceNode: Node = ..., modifier: INodeModifier | INodeCloningListener = ..., nodeCloningListener: INodeCloningListener = ..., options: NodeCopierOptions = ..., /) -> None:
        from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier

        if isinstance(sourceRange, NodeCopier):
            # The instance overload (C# Copy()), reached as NodeCopier.copy(copier).
            copier = sourceRange
            copier.copy_start_node_ancestors()
            copier.traverse()
            return

        from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
        from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
        from aspose.words_foss.model.nodes.manipulation.nodecopieroptions import NodeCopierOptions

        # A third argument that is a listener and not a modifier is the listener.
        if nodeCloningListener is ... and modifier is not ... and isinstance(modifier, INodeCloningListener) and not isinstance(modifier, INodeModifier):
            nodeCloningListener = modifier
            modifier = ...
        if modifier is ...:
            modifier = None
        if nodeCloningListener is ...:
            nodeCloningListener = None
        if options is ...:
            options = NodeCopierOptions.SkipCrossStructureAnnotations | NodeCopierOptions.CloneNode

        if sourceRange.is_void:
            return

        from aspose.words_foss.model.nodes.navigation.noderange import NodeRange

        # In most cases, source range itself will work.
        copier_range = sourceRange

        # This is a workaround for copying ranges ending on a composite node when the ending composite node is included.
        is_ending_composite_node_included = sourceRange.end.node.is_composite and sourceRange.end.is_end
        if is_ending_composite_node_included:
            from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument

            # Move to the start of the next node on the same level or higher.
            # This works for the last node as well (the move is OK to fail).
            new_end = sourceRange.end.clone()

            root = None

            if isinstance(sourceRange.end.node.document, GlossaryDocument):
                root = NodeCopier.get_ancestor_below_building_block(sourceRange.end.node)

            new_end.move(root, True, False, False, False, False)

            copier_range = NodeRange(sourceRange.start, new_end)

        with NodeCopier(copier_range, referenceNode, modifier, nodeCloningListener, options) as copier:
            NodeCopier.copy(copier)

    @overload
    @staticmethod
    def copy_without_fields(sourceRange: NodeRange, referenceNode: Node, modifier: INodeModifier, nodeCopierListener: INodeCopierListener, removeFwrFields: bool, /) -> NodeRange: ...
    @overload
    @staticmethod
    def copy_without_fields(sourceRange: NodeRange, referenceNode: Node, modifier: INodeModifier, nodeCopierListener: INodeCopierListener, removeFwrFields: bool, options: NodeCopierOptions, /) -> NodeRange: ...
    @overload
    @staticmethod
    def copy_without_fields(sourceRange: NodeRange, referenceNode: Node, modifier: INodeModifier, nodeCopierListener: INodeCopierListener, fieldRemoverFilter: IFieldRemoverFilter, /) -> NodeRange: ...
    @overload
    @staticmethod
    def copy_without_fields(sourceRange: NodeRange, referenceNode: Node, modifier: INodeModifier, nodeCopierListener: INodeCopierListener, fieldRemoverFilter: IFieldRemoverFilter, options: NodeCopierOptions, /) -> NodeRange: ...
    @staticmethod
    def copy_without_fields(sourceRange: NodeRange, referenceNode: Node, modifier: INodeModifier, nodeCopierListener: INodeCopierListener, removeFwrFields: bool | IFieldRemoverFilter, options: NodeCopierOptions = ..., /) -> NodeRange:
        from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
        from aspose.words_foss.model.nodes.manipulation.fieldremover import FieldRemover
        from aspose.words_foss.model.nodes.manipulation.fieldremoverdefaultfilter import FieldRemoverDefaultFilter
        from aspose.words_foss.model.nodes.manipulation.fieldremoverretainfwrfieldsfilter import FieldRemoverRetainFwrFieldsFilter
        from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
        from aspose.words_foss.model.nodes.manipulation.nodecopieroptions import NodeCopierOptions
        from aspose.words_foss.model.nodes.navigation.noderange import NodeRange

        if isinstance(removeFwrFields, bool):
            field_remover_filter = FieldRemoverDefaultFilter.Instance if removeFwrFields else FieldRemoverRetainFwrFieldsFilter.Instance
        else:
            field_remover_filter = removeFwrFields
        if options is ...:
            options = NodeCopierOptions.SkipCrossStructureAnnotations | NodeCopierOptions.CloneNode

        before_inserted_range = DocumentPosition.create_position_before(referenceNode)
        before_inserted_range.move(None, False, False, False, False, False)

        NodeCopier.copy(sourceRange, referenceNode, modifier, nodeCopierListener, options)

        inserted_range_end = DocumentPosition.create_position_before(referenceNode)

        inserted_range = NodeRange(before_inserted_range, inserted_range_end)

        if nodeCopierListener is not None:
            nodeCopierListener.notify_node_range_copied(sourceRange, inserted_range)

        return FieldRemover.replace_fields_with_results(inserted_range, field_remover_filter)
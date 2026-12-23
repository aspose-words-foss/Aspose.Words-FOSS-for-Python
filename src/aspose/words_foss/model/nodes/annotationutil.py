from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.nodes.idisplaceablebycustomxml import IDisplaceableByCustomXml
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.nodeutil import is_cross_structure_annotation
    from aspose.words_foss.model.nodes.rangebound import RangeBound
else:
    CompositeNode = _lazy_import(globals(), 'CompositeNode', 'aspose.words_foss.model.nodes.compositenode', 'CompositeNode')
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    IDisplaceableByCustomXml = _lazy_import(globals(), 'IDisplaceableByCustomXml', 'aspose.words_foss.model.nodes.idisplaceablebycustomxml', 'IDisplaceableByCustomXml')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    is_cross_structure_annotation = _lazy_import(globals(), 'is_cross_structure_annotation', 'aspose.words_foss.model.nodes.nodeutil', 'is_cross_structure_annotation')
    RangeBound = _lazy_import(globals(), 'RangeBound', 'aspose.words_foss.model.nodes.rangebound', 'RangeBound')


def get_annotation_range_bound(annotation: Node, forRangeStart: bool) -> RangeBound:
    displaceable_annotation = (
        annotation if isinstance(annotation, IDisplaceableByCustomXml) else None
    )
    if displaceable_annotation is None:
        return RangeBound(annotation, False)

    displaced = displaceable_annotation.displaced_by_custom_xml
    if displaced == DisplacedByType.Next:
        return get_bound_by_next_sdt(annotation, forRangeStart)
    if displaced == DisplacedByType.Prev:
        return get_bound_by_previous_sdt(annotation, forRangeStart)
    return RangeBound(annotation, False)


def get_bound(sdtNode: Node, forRangeStart: bool, forSdtStart: bool, annotation: Node, node: Node) -> RangeBound:
    if node is None or (
        is_cross_structure_annotation(node)
        and node.parent_node is annotation.parent_node
        and (
            (node.next_non_annotation_sibling is annotation.next_non_annotation_sibling)
            if forRangeStart
            else (node.previous_non_annotation_sibling is annotation.previous_non_annotation_sibling)
        )
    ):
        node = annotation

    # Displaced annotation is intended at inline level. Composite is treated as a paragraph break char.
    # Depending on it, include or not composite node.
    include_node = node is not annotation and (
        (forSdtStart or node.is_composite)
        if forRangeStart
        else (not forSdtStart and (not node.is_composite or node.has_child_nodes))
    )
    return RangeBound(node, include_node, sdtNode, annotation)


def get_bound_by_next_sdt(annotation: Node, forRangeStart: bool) -> RangeBound:
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag

    # If the displaced annotation is located before an SDT, or inside one, the SDT is searched for
    # in the next nodes; otherwise the annotation is treated as invalid.
    is_start_of_sdt = True  # i.e. before SDT
    sdt = annotation.next_non_annotation_sibling
    if not isinstance(sdt, StructuredDocumentTag):
        sdt = None

    if sdt is None:
        sdt_range = get_sdt_range_node(annotation.next_sibling, True)
        if sdt_range is not None:
            return get_bound(
                sdt_range,
                forRangeStart,
                sdt_range.node_type == NodeType.StructuredDocumentTagRangeStart,
                annotation,
                sdt_range.next_sibling,
            )

    if sdt is None:
        sdt = annotation.get_ancestor(NodeType.StructuredDocumentTag)
        is_start_of_sdt = sdt is None

    if sdt is None:
        dp = DocumentPosition(annotation)
        while dp.move(annotation.document, True, True, False, False, False):
            if dp.node.node_type == NodeType.StructuredDocumentTag:
                sdt = dp.node
                break

    if sdt is not None:
        return get_bound_by_sdt(sdt, forRangeStart, is_start_of_sdt, annotation)
    return None


def get_bound_by_previous_sdt(annotation: Node, forRangeStart: bool) -> RangeBound:
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag

    # If the displaced annotation is located after an SDT, or directly inside one, the SDT is
    # searched for backwards; otherwise the real position is through one char of the reached node.
    is_start_of_sdt = False  # i.e. first child of SDT
    sdt = annotation.previous_non_annotation_sibling
    if not isinstance(sdt, StructuredDocumentTag):
        sdt = None

    if sdt is None:
        sdt_range = get_sdt_range_node(annotation.previous_sibling, False)
        if sdt_range is not None:
            return get_bound(
                sdt_range,
                forRangeStart,
                sdt_range.node_type == NodeType.StructuredDocumentTagRangeStart,
                annotation,
                sdt_range.previous_sibling,
            )

    parent = annotation.parent_node
    if sdt is None and parent is not None and parent.node_type == NodeType.StructuredDocumentTag:
        sdt = parent
        is_start_of_sdt = True

    if sdt is None:
        dp = DocumentPosition(annotation)
        while dp.move(annotation.document, False, True, False, False, False):
            node = dp.node
            if node.node_type == NodeType.StructuredDocumentTag:
                sdt = node
                break

            composite = node if isinstance(node, CompositeNode) else None
            if composite is not None and composite.get_end_text() != "":
                if composite.last_child is not None:
                    return RangeBound(composite.last_child, not forRangeStart)
                return RangeBound(composite, forRangeStart)
            elif isinstance(node, Inline):
                # C# Length counts UTF-16 code units: one unit is two bytes of UTF-16.
                text_units_bytes = len(node.get_text().encode("utf-16-le", "surrogatepass"))
                is_before_node = text_units_bytes == 2
                return RangeBound(node, is_before_node if forRangeStart else not is_before_node)

    if sdt is not None:
        return get_bound_by_sdt(sdt, forRangeStart, is_start_of_sdt, annotation)
    return None


def get_bound_by_sdt(sdt: "StructuredDocumentTag", forRangeStart: bool, forSdtStart: bool, annotation: Node) -> RangeBound:
    node = get_deepest_child(sdt, forSdtStart)
    return get_bound(sdt, forRangeStart, forSdtStart, annotation, node)


def get_deepest_child(node: CompositeNode, isGettingFirst: bool) -> Node:
    while True:
        child_non_annotation = (
            node.first_non_annotation_child if isGettingFirst else node.last_non_annotation_child
        )
        if child_non_annotation is None:
            if node.has_child_nodes:
                return node.first_child if isGettingFirst else node.last_child
            return node

        if child_non_annotation.is_composite and child_non_annotation.node_level != NodeLevel.Inline:
            node = child_non_annotation
        else:
            return node.first_child if isGettingFirst else node.last_child


def get_sdt_range_node(node: Node, inForwardDirection: bool) -> Node:
    sdt_range = None

    while node is not None and is_cross_structure_annotation(node):
        if (
            node.node_type == NodeType.StructuredDocumentTagRangeStart
            or node.node_type == NodeType.StructuredDocumentTagRangeEnd
        ):
            sdt_range = node

        node = node.next_sibling if inForwardDirection else node.previous_sibling

    return sdt_range
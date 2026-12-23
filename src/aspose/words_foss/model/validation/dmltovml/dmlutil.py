from __future__ import annotations
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.nodeutil import insert_shape_at_compatible_tree_level
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    insert_shape_at_compatible_tree_level = _lazy_import(globals(), 'insert_shape_at_compatible_tree_level', 'aspose.words_foss.model.nodes.nodeutil', 'insert_shape_at_compatible_tree_level')


def need_dml_fallback(dml: ShapeBase) -> bool:
    return dml.is_top_level and (dml.dml_node.dml_node_type == DmlNodeType.ChartEx)


def need_fallback(dml: ShapeBase, compliance: OoxmlComplianceCore) -> bool:
    if not dml.is_top_level:
        return False

    dml_type = dml.dml_node.dml_node_type

    if dml_type == DmlNodeType.ChartEx:  # A chartEx shape needs DML picture fallback.
        return True

    if compliance == OoxmlComplianceCore.IsoStrict:  # ISO Strict does not support VML shapes.
        return False

    # Graphic frame can not be top level, so missed here.
    return (dml_type == DmlNodeType.WordprocessingShape
            or dml_type == DmlNodeType.WordprocessingGroupShape
            or dml_type == DmlNodeType.WordprocessingCanvas
            or dml_type == DmlNodeType.ContentPart)


def replace_dml_with_fall_back(dml: ShapeBase, visitor: DocumentVisitor) -> bool:
    fallback_shape = dml.fallback_shape

    if fallback_shape is None:
        return False

    # WORDSNET-6729 We need to preserve run properties that were on the original DrawingML node, assign them onto the fallback VML shape.
    fallback_shape.run_pr = dml.run_pr

    # andrnosk: WORDSNET-9723 Mimic MS Word behavior and set drawingML z-order to fallback shape.
    fallback_shape.z_order = dml.z_order

    # WORDSNET-12083 Copy hyperlink from DML when it is replaced by Fallback.
    if dml.has_hyperlink and not fallback_shape.has_hyperlink:
        fallback_shape.h_ref = dml.h_ref

    insert_shape_at_compatible_tree_level(fallback_shape, dml)

    fallback_shape.accept(visitor)
    dml.remove()

    return True
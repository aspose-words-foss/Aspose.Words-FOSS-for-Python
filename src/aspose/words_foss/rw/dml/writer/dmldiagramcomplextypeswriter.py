from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlanimlevel import DmlAnimLevel
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlanimone import DmlAnimOne
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlcolortransformcategory import DmlColorTransformCategory
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmldiagramdirection import DmlDiagramDirection
    from aspose.words_foss.rw.dml.dmldiagramenum import anim_level_to_dml
    from aspose.words_foss.rw.dml.dmldiagramenum import anim_one_to_dml
    from aspose.words_foss.rw.dml.dmldiagramenum import direction_to_dml
    from aspose.words_foss.rw.dml.dmldiagramenum import hier_branch_style_to_dml
    from aspose.words_foss.rw.dml.dmldiagramenum import resize_handles_to_dml
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramstring import DmlDiagramString
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlhierbranchstyle import DmlHierBranchStyle
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmllayoutvariableattr import DmlLayoutVariableAttr
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmllayoutvariablepropertyset import DmlLayoutVariablePropertySet
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlresizehandles import DmlResizeHandles
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
else:
    DmlAnimLevel = _lazy_import(globals(), 'DmlAnimLevel', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlanimlevel', 'DmlAnimLevel')
    DmlAnimOne = _lazy_import(globals(), 'DmlAnimOne', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlanimone', 'DmlAnimOne')
    DmlDiagramDirection = _lazy_import(globals(), 'DmlDiagramDirection', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmldiagramdirection', 'DmlDiagramDirection')
    anim_level_to_dml = _lazy_import(globals(), 'anim_level_to_dml', 'aspose.words_foss.rw.dml.dmldiagramenum', 'anim_level_to_dml')
    anim_one_to_dml = _lazy_import(globals(), 'anim_one_to_dml', 'aspose.words_foss.rw.dml.dmldiagramenum', 'anim_one_to_dml')
    direction_to_dml = _lazy_import(globals(), 'direction_to_dml', 'aspose.words_foss.rw.dml.dmldiagramenum', 'direction_to_dml')
    hier_branch_style_to_dml = _lazy_import(globals(), 'hier_branch_style_to_dml', 'aspose.words_foss.rw.dml.dmldiagramenum', 'hier_branch_style_to_dml')
    resize_handles_to_dml = _lazy_import(globals(), 'resize_handles_to_dml', 'aspose.words_foss.rw.dml.dmldiagramenum', 'resize_handles_to_dml')
    DmlHierBranchStyle = _lazy_import(globals(), 'DmlHierBranchStyle', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlhierbranchstyle', 'DmlHierBranchStyle')
    DmlLayoutVariableAttr = _lazy_import(globals(), 'DmlLayoutVariableAttr', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmllayoutvariableattr', 'DmlLayoutVariableAttr')
    DmlResizeHandles = _lazy_import(globals(), 'DmlResizeHandles', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlresizehandles', 'DmlResizeHandles')


def write_category_list(categories: list[DmlColorTransformCategory], writer: DocxDocumentWriterBase) -> None:
    if not categories:
        return

    builder = writer.current_builder
    builder.start_element("dgm:catLst")

    for category in categories:
        builder.write_element_with_attributes("dgm:cat", "type", category.category_type, "pri", category.priority)

    builder.end_element("dgm:catLst")


def write_layout_variable_attribute(id: DmlLayoutVariableAttr, props: DmlLayoutVariablePropertySet, builder: DocxBuilder, prefix: str) -> None:
    val = props.get_direct_property(id)
    if val is None:
        return

    if id == DmlLayoutVariableAttr.OrgChart:
        builder.write_element_with_attributes(f"{prefix}:orgChart", "val", val)
    elif id == DmlLayoutVariableAttr.ChildMax:
        builder.write_element_with_attributes(f"{prefix}:chMax", "val", val.value)
    elif id == DmlLayoutVariableAttr.ChildPref:
        builder.write_element_with_attributes(f"{prefix}:chPref", "val", val.value)
    elif id == DmlLayoutVariableAttr.BulletEnabled:
        builder.write_element_with_attributes(f"{prefix}:bulletEnabled", "val", val)
    elif id == DmlLayoutVariableAttr.Direction:
        builder.write_element_with_attributes(
            f"{prefix}:dir", "val", direction_to_dml(DmlDiagramDirection(val))
        )
    elif id == DmlLayoutVariableAttr.HierBranchStyle:
        builder.write_element_with_attributes(
            f"{prefix}:hierBranch", "val", hier_branch_style_to_dml(DmlHierBranchStyle(val))
        )
    elif id == DmlLayoutVariableAttr.AnimOne:
        builder.write_element_with_attributes(
            f"{prefix}:animOne", "val", anim_one_to_dml(DmlAnimOne(val))
        )
    elif id == DmlLayoutVariableAttr.AnimLevel:
        builder.write_element_with_attributes(
            f"{prefix}:animLvl", "val", anim_level_to_dml(DmlAnimLevel(val))
        )
    elif id == DmlLayoutVariableAttr.ResizeHandles:
        builder.write_element_with_attributes(
            f"{prefix}:resizeHandles", "val", resize_handles_to_dml(DmlResizeHandles(val))
        )


def write_layout_variables(tagName: str, layoutPrSet: DmlLayoutVariablePropertySet, writer: DocxDocumentWriterBase) -> None:
    if layoutPrSet is None:
        return

    builder = writer.current_builder
    prefix = tagName.split(":")[0]

    builder.start_element(tagName)

    write_layout_variable_attribute(DmlLayoutVariableAttr.OrgChart, layoutPrSet, builder, prefix)
    write_layout_variable_attribute(DmlLayoutVariableAttr.ChildMax, layoutPrSet, builder, prefix)
    write_layout_variable_attribute(DmlLayoutVariableAttr.ChildPref, layoutPrSet, builder, prefix)
    write_layout_variable_attribute(DmlLayoutVariableAttr.BulletEnabled, layoutPrSet, builder, prefix)
    write_layout_variable_attribute(DmlLayoutVariableAttr.Direction, layoutPrSet, builder, prefix)
    write_layout_variable_attribute(DmlLayoutVariableAttr.HierBranchStyle, layoutPrSet, builder, prefix)
    write_layout_variable_attribute(DmlLayoutVariableAttr.AnimOne, layoutPrSet, builder, prefix)
    write_layout_variable_attribute(DmlLayoutVariableAttr.AnimLevel, layoutPrSet, builder, prefix)
    write_layout_variable_attribute(DmlLayoutVariableAttr.ResizeHandles, layoutPrSet, builder, prefix)

    builder.end_element(tagName)


def write_strings(tagName: str, dmlDiagramStrings: list[DmlDiagramString], writer: DocxDocumentWriterBase) -> None:
    if not dmlDiagramStrings:
        return

    builder = writer.current_builder
    for s in dmlDiagramStrings:
        builder.start_element(tagName)
        builder.write_attribute("lang", s.language)
        builder.write_attribute_string("val", s.value)
        builder.end_element(tagName)
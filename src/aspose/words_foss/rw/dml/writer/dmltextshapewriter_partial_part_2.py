from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.text.dmlnormalautofitmode import DmlNormalAutoFitMode
    from aspose.words_foss.model.drawing.core.dml.dmlshape import DmlShape
    from aspose.words_foss.model.drawing.core.dml.text.dmlshapeautofitmode import DmlShapeAutoFitMode
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbody import DmlTextBody
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodypropertiesdefaultsids import DmlTextBodyPropertiesDefaultsIds
    from aspose.words_foss.model.drawing.core.dml.text.dmltextcolumnorder import DmlTextColumnOrder
    from aspose.words_foss.model.drawing.core.dml.text.dmltextshapetype import DmlTextShapeType
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.shapetextorientation import ShapeTextOrientation
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.rw.dml.writer.dmltextshapewriter_partial_part_1 import write_dml_text_list_styles
    from aspose.words_foss.rw.dml.writer.dmltextshapewriter_partial_part_1 import write_paragraph
    from aspose.words_foss.rw.dml.writer import dml3dpropertieswriter
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlgeomertywriter
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
else:
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    DmlNormalAutoFitMode = _lazy_import(globals(), 'DmlNormalAutoFitMode', 'aspose.words_foss.model.drawing.core.dml.text.dmlnormalautofitmode', 'DmlNormalAutoFitMode')
    DmlShapeAutoFitMode = _lazy_import(globals(), 'DmlShapeAutoFitMode', 'aspose.words_foss.model.drawing.core.dml.text.dmlshapeautofitmode', 'DmlShapeAutoFitMode')
    DmlTextBodyPropertiesDefaultsIds = _lazy_import(globals(), 'DmlTextBodyPropertiesDefaultsIds', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbodypropertiesdefaultsids', 'DmlTextBodyPropertiesDefaultsIds')
    DmlTextColumnOrder = _lazy_import(globals(), 'DmlTextColumnOrder', 'aspose.words_foss.model.drawing.core.dml.text.dmltextcolumnorder', 'DmlTextColumnOrder')
    DmlTextShapeType = _lazy_import(globals(), 'DmlTextShapeType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextshapetype', 'DmlTextShapeType')
    ShapeTextOrientation = _lazy_import(globals(), 'ShapeTextOrientation', 'aspose.words_foss.model.drawing.shapetextorientation', 'ShapeTextOrientation')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    write_dml_text_list_styles = _lazy_import(globals(), 'write_dml_text_list_styles', 'aspose.words_foss.rw.dml.writer.dmltextshapewriter_partial_part_1', 'write_dml_text_list_styles')
    write_paragraph = _lazy_import(globals(), 'write_paragraph', 'aspose.words_foss.rw.dml.writer.dmltextshapewriter_partial_part_1', 'write_paragraph')
    dml3dpropertieswriter = _lazy_import(globals(), 'dml3dpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dml3dpropertieswriter')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlgeomertywriter = _lazy_import(globals(), 'dmlgeomertywriter', 'aspose.words_foss.rw.dml.writer', 'dmlgeomertywriter')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')


def write(dmlShape: DmlShape, writer: IDmlShapeWriterContext) -> None:
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    builder = writer.builder
    tx_shape = dmlShape.text_shape

    if tx_shape is None:
        return

    node_type = dmlShape.dml_node_type
    if node_type == DmlNodeType.Shape:
        builder.start_element("a:txSp")
        write_dml_shape_text_body("a:txBody", tx_shape.text_body, writer)
        if tx_shape.use_shape_text_rectangle:
            builder.write_empty_element("a:useSpRect")

        builder.end_element("a:txSp")
    elif node_type == DmlNodeType.WordprocessingShape:
        tag_name = "wp:bodyPr" if is_iso_strict else "wps:bodyPr"
        write_dml_text_shape_body_pr(tag_name, tx_shape.text_body.properties, writer)
    else:
        raise ArgumentException("Unexpected Dml node type.")


def write_body_pr_attribute_if_not_null(id: DmlTextBodyPropertiesDefaultsIds, props: DmlTextBodyProperties, builder: NrxXmlBuilder) -> None:
    value = props.get_direct_property(id)

    # MS Word writes the value -60000000 indicating that the default rotation (0) is used.
    # The value can only be used with unspecified or horizontal orientation.
    if value is None and id == DmlTextBodyPropertiesDefaultsIds.Rotation and props.has_default_rotation:
        value = DmlAngle(-60000000 if props.text_orientation == ShapeTextOrientation.Horizontal else 0)

    if value is None:
        return

    if id == DmlTextBodyPropertiesDefaultsIds.Anchor:
        builder.write_attribute("anchor", dmlenum.text_anchoring_type_to_dml(props.anchor))
    elif id == DmlTextBodyPropertiesDefaultsIds.AnchorCenter:
        builder.write_attribute("anchorCtr", value)
    elif id == DmlTextBodyPropertiesDefaultsIds.AreFirstAndLastParagraphsUseSpacing:
        builder.write_attribute("spcFirstLastPara", value)
    elif id == DmlTextBodyPropertiesDefaultsIds.ColumnNumber:
        builder.write_attribute("numCol", value)
    elif id == DmlTextBodyPropertiesDefaultsIds.LeftInset:
        builder.write_attribute("lIns", value)
    elif id == DmlTextBodyPropertiesDefaultsIds.TopInset:
        builder.write_attribute("tIns", value)
    elif id == DmlTextBodyPropertiesDefaultsIds.RightInset:
        builder.write_attribute("rIns", value)
    elif id == DmlTextBodyPropertiesDefaultsIds.BottomInset:
        builder.write_attribute("bIns", value)
    elif id == DmlTextBodyPropertiesDefaultsIds.ColumnOrder:
        builder.write_attribute("rtlCol", props.column_order == DmlTextColumnOrder.RightToLeft)
    elif id == DmlTextBodyPropertiesDefaultsIds.ForceAntiAlias:
        builder.write_attribute("forceAA", value)
    elif id == DmlTextBodyPropertiesDefaultsIds.FromWordArt:
        builder.write_attribute("fromWordArt", value)
    elif id == DmlTextBodyPropertiesDefaultsIds.IsTextUpright:
        builder.write_attribute_if_true("upright", props.is_text_upright)
    elif id == DmlTextBodyPropertiesDefaultsIds.Rotation:
        builder.write_attribute("rot", value.value)
    elif id == DmlTextBodyPropertiesDefaultsIds.SpaceBetweenColumns:
        builder.write_attribute("spcCol", value)
    elif id == DmlTextBodyPropertiesDefaultsIds.TextHorizontalOverflow:
        builder.write_attribute("horzOverflow", dmlenum.text_horizontal_overflow_type_to_dml(props.text_horizontal_overflow))
    elif id == DmlTextBodyPropertiesDefaultsIds.TextVerticalOverflow:
        builder.write_attribute("vertOverflow", dmlenum.text_vertical_overflow_type_to_dml(props.text_vertical_overflow))
    elif id == DmlTextBodyPropertiesDefaultsIds.TextOrientation:
        builder.write_attribute("vert", dmlenum.shape_text_orientation_to_dml(props.text_orientation))
    elif id == DmlTextBodyPropertiesDefaultsIds.TextWrappingType:
        builder.write_attribute("wrap", dmlenum.text_wrapping_type_to_dml(props.text_wrapping_type))
    elif id == DmlTextBodyPropertiesDefaultsIds.UseCompatibleLineSpacing:
        builder.write_attribute("compatLnSpc", value)
    else:
        pass


def write_dml_shape_text_body(rootTagName: str, textBody: DmlTextBody, writer: IDmlShapeWriterContext) -> None:
    if textBody is None:
        return

    builder = writer.builder

    builder.start_element(rootTagName)

    write_dml_text_shape_body_pr("a:bodyPr", textBody.properties, writer)
    write_dml_text_list_styles(textBody.text_list_styles, writer)

    for paragraph in textBody.paragraphs:
        write_paragraph(paragraph, writer)

    builder.end_element(rootTagName)


def write_dml_text_shape_body_pr(tagName: str, props: DmlTextBodyProperties, writer: IDmlShapeWriterContext) -> None:
    builder = writer.builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_element(tagName)

    # The following code writes bodyPr attributes in order specified in Dml scheme.
    # Ms Word uses the same order.
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.Rotation, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.AreFirstAndLastParagraphsUseSpacing, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.TextVerticalOverflow, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.TextHorizontalOverflow, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.TextOrientation, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.TextWrappingType, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.LeftInset, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.TopInset, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.RightInset, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.BottomInset, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.ColumnNumber, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.SpaceBetweenColumns, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.ColumnOrder, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.FromWordArt, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.Anchor, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.AnchorCenter, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.ForceAntiAlias, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.IsTextUpright, props, builder)
    write_body_pr_attribute_if_not_null(DmlTextBodyPropertiesDefaultsIds.UseCompatibleLineSpacing, props, builder)

    if props.preset_text_wrap.text_shape_type != DmlTextShapeType.None_:
        builder.start_element("a:prstTxWarp")
        builder.write_attribute("prst", dmlenum.text_shape_type_to_dml(props.preset_text_wrap.text_shape_type))
        dmlgeomertywriter.write_guides(props.preset_text_wrap.guides.adjustable_values, builder, "a:avLst")
        builder.end_element("a:prstTxWarp")

    # Also "a:noAutofit" might persist, but it is default value and usually is omitted.
    if isinstance(props.auto_fit_mode, DmlShapeAutoFitMode):
        builder.write_empty_element("a:spAutoFit")

    normal_auto_fit = props.auto_fit_mode if isinstance(props.auto_fit_mode, DmlNormalAutoFitMode) else None
    if normal_auto_fit is not None:
        builder.write_element_with_attributes(
            "a:normAutofit",
            "fontScale",
            dmlpercentageutil.to_percent_or_dml_percent(normal_auto_fit.font_scale, is_iso_strict),
            "lnSpcReduction",
            dmlpercentageutil.to_percent_or_dml_percent(normal_auto_fit.line_space_reduction, is_iso_strict))

    dml3dpropertieswriter.write_scene_3_d(props.scene_3_d_properties, writer, False)
    dml3dpropertieswriter.write_shape_3_d(props.shape_3_d_properties, writer, False)

    # Write extLst (Extension List) §20.1.2.2.15
    dmlextensionlistwriter.write(props.extensions, writer)

    # We do not read these child nodes.
    # flatTx (No text in 3D scene) §20.1.5.8
    # prstTxWarp (Preset Text Warp) §20.1.9.19

    builder.end_element(tagName)
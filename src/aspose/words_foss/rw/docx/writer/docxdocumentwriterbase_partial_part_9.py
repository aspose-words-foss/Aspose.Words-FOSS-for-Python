from __future__ import annotations
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.rw.dml.writer import dml3dpropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.rw.dml.writer import dmloutlinewriter
    from aspose.words_foss.rw.dml.writer import dmlshapeeffectswriter
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.vml import vmlshapewriter
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlnulleffect import DmlNullEffect
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    dml3dpropertieswriter = _lazy_import(globals(), 'dml3dpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dml3dpropertieswriter')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    dmloutlinewriter = _lazy_import(globals(), 'dmloutlinewriter', 'aspose.words_foss.rw.dml.writer', 'dmloutlinewriter')
    dmlshapeeffectswriter = _lazy_import(globals(), 'dmlshapeeffectswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapeeffectswriter')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    vmlshapewriter = _lazy_import(globals(), 'vmlshapewriter', 'aspose.words_foss.rw.vml', 'vmlshapewriter')
    DmlNullEffect = _lazy_import(globals(), 'DmlNullEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlnulleffect', 'DmlNullEffect')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class DocxDocumentWriterBase_partial_part_9:
    @property
    def builder(self) -> NrxXmlBuilder:
        return self._DocxDocumentWriterBase__builder

    @property
    def is_docx(self) -> bool:
        return True

    @property
    def is_inside_field(self) -> bool:
        return self._DocxDocumentWriterBase__fields_writer.is_inside_field

    @staticmethod
    def is_null_dml_effect(attr: object) -> bool:
        return (attr is None) or isinstance(attr, DmlNullEffect)

    def visit_group_shape_start(self, groupShape: GroupShape) -> VisitorAction:
        if groupShape.markup_language == ShapeMarkupLanguage.Dml:
            return self.visit_drawing_ml_start(groupShape)

        if groupShape.is_top_level:
            self.write_top_level_shape_start(groupShape)

        vmlshapewriter.write(groupShape, self._DocxDocumentWriterBase__builder, self)

        return VisitorAction.Continue

    def visit_shape_start(self, shape: Shape) -> VisitorAction:
        if shape.markup_language == ShapeMarkupLanguage.Dml:
            dml_shape = shape
            if ((not shape.has_hyperlink)
                    and self._DocxDocumentWriterBase__fields_writer.is_inside_field
                    and self._DocxDocumentWriterBase__fields_writer.is_hyperlink_last_child(shape)):
                dml_shape = self._DocxDocumentWriterBase__fields_writer.get_hyperlink_shape(shape)
            return self.visit_drawing_ml_start(dml_shape)

        # WORDSNET-19075 Write as DML only top level images
        is_need_convert_to_dml = self._DocxDocumentWriterBase__doc.doc_pr.CompatibilityOptions.is_need_convert_to_newer_version
        # WORDSNET-11815 Do not convert shapes to DML when used Ecma376.
        is_need_convert_to_dml &= self.compliance != OoxmlComplianceCore.Ecma376

        # FOSS

        # If the shape is a hyperlinked inline image, then we need to enclose it inside "w:hyperlink" declaration.
        if shape.is_hyperlinked_inline:
            self._DocxDocumentWriterBase__fields_writer.write_hyperlink_start(shape)

        if shape.is_top_level:
            self.write_top_level_shape_start(shape)

        vmlshapewriter.write(shape, self._DocxDocumentWriterBase__builder, self)

        return VisitorAction.Continue

    def write_w_14_attributes(self, writer: INrxWriterContext, runPr: RunPr) -> None:
        from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase


        # Do not write these attrs if customer requests for ECMA386 document.
        if writer.compliance == OoxmlComplianceCore.Ecma376:
            return

        builder = writer.builder

        value = runPr.get_direct_attr(fontattr.EffectGlow)
        if not self.is_null_dml_effect(value):
            dmlshapeeffectswriter.write_glow(value, writer, True)

        value = runPr.get_direct_attr(fontattr.EffectShadow)
        if not self.is_null_dml_effect(value):
            dmlshapeeffectswriter.write_outer_shadow(value, writer, True)

        value = runPr.get_direct_attr(fontattr.EffectReflection)
        if not self.is_null_dml_effect(value):
            dmlshapeeffectswriter.write_reflection(value, writer, True)

        value = runPr.get_direct_attr(fontattr.EffectOutline)
        if not self.is_null_dml_effect(value):
            dmloutlinewriter.write("w14:textOutline", value, writer)

        value = runPr.get_direct_attr(fontattr.EffectFill)
        if not self.is_null_dml_effect(value):
            builder.start_element("w14:textFill")
            dmlfillwriter.write(value, writer, True)
            builder.end_element("w14:textFill")

        value = runPr.get_direct_attr(fontattr.EffectScene3D)
        if not self.is_null_dml_effect(value):
            dml3dpropertieswriter.write_scene_3_d(value, writer, True)

        value = runPr.get_direct_attr(fontattr.EffectProps3D)
        if not self.is_null_dml_effect(value):
            dml3dpropertieswriter.write_shape_3_d(value, writer, True)

        value = runPr.get_direct_attr(fontattr.OpenTypeLigature)
        if value is not None:
            builder.write_val("w14:ligatures", docxenum.ligature_to_xml(value))

        value = runPr.get_direct_attr(fontattr.OpenTypeNumForm)
        if value is not None:
            builder.write_val("w14:numForm", docxenum.num_form_to_xml(value))

        value = runPr.get_direct_attr(fontattr.OpenTypeNumSpacing)
        if value is not None:
            builder.write_val("w14:numSpacing", docxenum.num_spacing_to_xml(value))

        value = runPr.get_direct_attr(fontattr.OpenTypeStylisticSets)
        if value is not None:
            DocxDocumentWriterBase.write_stylistic_sets(builder, value)

        if runPr.contains(fontattr.OpenTypeContextualAlternates):
            builder.write_bool_val_explicit(
                "w14:cntxtAlts",
                bool(runPr.get_direct_attr(fontattr.OpenTypeContextualAlternates)),
            )
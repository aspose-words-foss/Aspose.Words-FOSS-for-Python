from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlcolorwriter
    from aspose.words_foss.rw.dml.writer import dmldiagramcomplextypeswriter
    from aspose.words_foss.rw.dml import dmldiagramenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramcolortransform import DmlDiagramColorTransform
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramcolors import DmlDiagramColors
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlcolortransformationstylelabel import DmlColorTransformationStyleLabel
else:
    dmlcolorwriter = _lazy_import(globals(), 'dmlcolorwriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolorwriter')
    dmldiagramcomplextypeswriter = _lazy_import(globals(), 'dmldiagramcomplextypeswriter', 'aspose.words_foss.rw.dml.writer', 'dmldiagramcomplextypeswriter')
    dmldiagramenum = _lazy_import(globals(), 'dmldiagramenum', 'aspose.words_foss.rw.dml', 'dmldiagramenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')


def write(colorDef: DmlDiagramColorTransform, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_document("dgm:colorsDef")
    builder.write_attribute(
        "xmlns:dgm",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLDiagram, is_iso_strict))
    builder.write_attribute(
        "xmlns:a",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, is_iso_strict))

    builder.write_attribute_if_not_default("uniqueId", colorDef.unique_id, "")
    builder.write_attribute_if_not_default("minVer", colorDef.min_version, "")

    dmldiagramcomplextypeswriter.write_strings("dgm:title", colorDef.titles, writer)
    dmldiagramcomplextypeswriter.write_strings("dgm:desc", colorDef.descriptions, writer)
    dmldiagramcomplextypeswriter.write_category_list(colorDef.categories, writer)
    write_style_labels(colorDef.style_labels, writer)

    dmlextensionlistwriter.write("dgm", colorDef.extensions, writer)

    builder.end_document()


def write_diagram_colors(tagName: str, fillColorList: DmlDiagramColors, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element(tagName)

    builder.write_attribute_if_not_default(
        "meth",
        dmldiagramenum.color_application_method_to_dml(fillColorList.color_application_method),
        "span")
    builder.write_attribute_if_not_default(
        "hueDir",
        dmldiagramenum.hue_direction_to_dml(fillColorList.hue_direction),
        "cw")

    for color in fillColorList.colors:
        dmlcolorwriter.write(color, writer)

    builder.end_element(tagName)


def write_style_labels(styleLabels: list[DmlColorTransformationStyleLabel], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for styleLabel in styleLabels:
        builder.start_element("dgm:styleLbl")
        builder.write_attribute("name", styleLabel.name)

        write_diagram_colors("dgm:fillClrLst", styleLabel.fill_color_list, writer)
        write_diagram_colors("dgm:linClrLst", styleLabel.line_color_list, writer)
        write_diagram_colors("dgm:effectClrLst", styleLabel.effect_color_list, writer)
        write_diagram_colors("dgm:txLinClrLst", styleLabel.text_line_color_list, writer)
        write_diagram_colors("dgm:txFillClrLst", styleLabel.text_fill_color_list, writer)
        write_diagram_colors("dgm:txEffectClrLst", styleLabel.text_effect_color_list, writer)
        dmlextensionlistwriter.write("dgm", styleLabel.extensions, writer)

        builder.end_element("dgm:styleLbl")
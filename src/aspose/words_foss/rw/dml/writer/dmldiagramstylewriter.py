from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dml3dpropertieswriter
    from aspose.words_foss.rw.dml.writer import dmldiagramcomplextypeswriter
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlshapestylewriter
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramstyledefinition import DmlDiagramStyleDefinition
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramtextpr import DmlDiagramTextPr
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlstylelabel import DmlStyleLabel
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
else:
    dml3dpropertieswriter = _lazy_import(globals(), 'dml3dpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dml3dpropertieswriter')
    dmldiagramcomplextypeswriter = _lazy_import(globals(), 'dmldiagramcomplextypeswriter', 'aspose.words_foss.rw.dml.writer', 'dmldiagramcomplextypeswriter')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlshapestylewriter = _lazy_import(globals(), 'dmlshapestylewriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapestylewriter')


def write(styleDef: DmlDiagramStyleDefinition, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_document("dgm:styleDef")
    builder.write_attribute(
        "xmlns:dgm",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLDiagram, is_iso_strict),
    )
    builder.write_attribute(
        "xmlns:a",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, is_iso_strict),
    )

    builder.write_attribute("uniqueId", styleDef.unique_id)
    builder.write_attribute("minVer", styleDef.min_version)

    dmldiagramcomplextypeswriter.write_strings("dgm:title", styleDef.titles, writer)
    dmldiagramcomplextypeswriter.write_strings("dgm:desc", styleDef.descriptions, writer)
    dmldiagramcomplextypeswriter.write_category_list(styleDef.categories, writer)
    dml3dpropertieswriter.write_scene_3_d("dgm", styleDef.scene_3_d, writer, False)
    write_style_labels(styleDef.style_labels, writer)

    dmlextensionlistwriter.write("dgm", styleDef.extensions, writer)

    builder.end_document()


def write_style_labels(dmlStyleLabel: list[DmlStyleLabel], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for style in dmlStyleLabel:
        builder.start_element("dgm:styleLbl")
        builder.write_attribute_string("name", style.name)

        dml3dpropertieswriter.write_scene_3_d("dgm", style.scene_3_d, writer, False)
        dml3dpropertieswriter.write_shape_3_d("dgm", style.shape_3_d, writer, False)
        write_tx_pr(style.text_properties, writer)
        dmlshapestylewriter.write("dgm", style.style, writer)

        dmlextensionlistwriter.write("dgm", style.extensions, writer)

        builder.end_element("dgm:styleLbl")


def write_tx_pr(txPr: DmlDiagramTextPr, writer: DocxDocumentWriterBase) -> None:
    if txPr is None:
        return

    builder = writer.current_builder

    builder.start_element("dgm:txPr")

    if txPr.flat_text is not None:
        builder.write_element_with_attributes("dgm:flatTx", "z", txPr.flat_text.z_coordinate)

    dml3dpropertieswriter.write_shape_3_d("a", txPr.shape_3_d_properties, writer, False)

    builder.end_element("dgm:txPr")
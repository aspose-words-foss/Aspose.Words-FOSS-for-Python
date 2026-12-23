from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlcolorwriter
    from aspose.words_foss.rw.dml.writer import dmlcolormodifierswriter
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml import dmlextensionsnamespace
    from aspose.words_foss.model.nrx import docxnamespace
    from aspose.words_foss.model.nrx import docxnamespaces
    from aspose.words_foss.model.saving import ooxmlcompliancecore
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstyle import DmlChartColorStyle
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstylevariation import DmlChartColorStyleVariation
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
else:
    dmlcolorwriter = _lazy_import(globals(), 'dmlcolorwriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolorwriter')
    dmlcolormodifierswriter = _lazy_import(globals(), 'dmlcolormodifierswriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolormodifierswriter')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlextensionsnamespace = _lazy_import(globals(), 'dmlextensionsnamespace', 'aspose.words_foss.rw.dml', 'dmlextensionsnamespace')
    docxnamespace = _lazy_import(globals(), 'docxnamespace', 'aspose.words_foss.model.nrx', 'docxnamespace')
    docxnamespaces = _lazy_import(globals(), 'docxnamespaces', 'aspose.words_foss.model.nrx', 'docxnamespaces')
    ooxmlcompliancecore = _lazy_import(globals(), 'ooxmlcompliancecore', 'aspose.words_foss.model.saving', 'ooxmlcompliancecore')


def write(colorStyle: DmlChartColorStyle, writer: DocxDocumentWriterBase) -> None:
    if colorStyle is None:
        return

    builder = writer.current_builder

    builder.start_element("cs:colorStyle")
    builder.write_attribute("xmlns:cs", dmlextensionsnamespace.ChartStyle)
    builder.write_attribute(
        "xmlns:a",
        docxnamespaces.DocxNamespaces.get_namespace(
            docxnamespace.DocxNamespace.DrawingMLMain,
            writer.compliance == ooxmlcompliancecore.OoxmlComplianceCore.IsoStrict,
        ),
    )

    builder.write_attribute("meth", colorStyle.method)
    builder.write_attribute("id", colorStyle.id)

    if colorStyle.colors is not None:
        for color in colorStyle.colors:
            dmlcolorwriter.write(color, writer)

    if colorStyle.variations is not None:
        for variation in colorStyle.variations:
            write_variation(variation, writer)

    dmlextensionlistwriter.write("cs", colorStyle.extensions, writer)

    builder.end_element("cs:colorStyle")
    builder.flush()


def write_variation(variation: DmlChartColorStyleVariation, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("cs:variation")
    dmlcolormodifierswriter.write("a", variation.color_modifiers, writer)
    builder.end_element("cs:variation")
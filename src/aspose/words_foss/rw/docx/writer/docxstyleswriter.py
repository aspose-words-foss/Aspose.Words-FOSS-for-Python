from __future__ import annotations
from aspose.words_foss.rw.docx.writer.docxstyleswriter_partial_part_2 import write

from typing import TYPE_CHECKING

from aspose.foundation.base.language import Language
from aspose.words_foss.model.styles import styleconvertutil
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.writer.docxstyleswriter_partial_part_1 import write_latent_styles
    from aspose.words_foss.rw.docx.writer.docxstyleswriter_partial_part_1 import write_style
    from aspose.words_foss.rw.docx.writer.docxstyleswriter_partial_part_1 import write_styles
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.rw.nrx.writer import nrxcellprwriter
    from aspose.words_foss.rw.nrx.writer import nrxparaprwriter
    from aspose.words_foss.rw.nrx.writer import nrxrowprwriter
    from aspose.words_foss.rw.nrx.writer.nrxrunprwriterbase import NrxRunPrWriterBase
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    nrxcellprwriter = _lazy_import(globals(), 'nrxcellprwriter', 'aspose.words_foss.rw.nrx.writer', 'nrxcellprwriter')
    nrxparaprwriter = _lazy_import(globals(), 'nrxparaprwriter', 'aspose.words_foss.rw.nrx.writer', 'nrxparaprwriter')
    nrxrowprwriter = _lazy_import(globals(), 'nrxrowprwriter', 'aspose.words_foss.rw.nrx.writer', 'nrxrowprwriter')
    NrxRunPrWriterBase = _lazy_import(globals(), 'NrxRunPrWriterBase', 'aspose.words_foss.rw.nrx.writer.nrxrunprwriterbase', 'NrxRunPrWriterBase')

if TYPE_CHECKING:
    from aspose.words_foss.model.styles.conditionalstyle import ConditionalStyle
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.text.runpr import RunPr


def remove_invariant_locale(runPr: RunPr, key: int) -> None:
    if runPr.contains_key(key) and int(runPr[key]) == int(Language.InvariantCulture):
        runPr.remove(key)


def write_conditional_style(conditionalStyle: ConditionalStyle, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    builder.start_element("w:tblStylePr")
    builder.write_attribute(
        "w:type",
        styleconvertutil.table_style_override_type_to_xml(conditionalStyle.override_type),
    )

    if conditionalStyle.has_paragraph_formatting:
        nrxparaprwriter.write(conditionalStyle.para_pr, writer)
    # RK Passing conditionalStyle.RunPr as an attr source for resolving BoolEx values is probably
    # not correct here, but I do not have proper support for resolving values for table styles yet.
    if conditionalStyle.has_run_formatting:
        NrxRunPrWriterBase.write_for_styles(conditionalStyle.run_pr, conditionalStyle.run_pr, writer)
    if conditionalStyle.has_table_formatting or conditionalStyle.has_cell_formatting:  # mimic MS Word
        nrxrowprwriter.write(conditionalStyle.table_pr, True, True, writer)
    if conditionalStyle.has_row_formatting:
        nrxrowprwriter.write(conditionalStyle.row_pr, False, True, writer)
    if conditionalStyle.has_cell_formatting:
        nrxcellprwriter.write(conditionalStyle.cell_pr, writer)

    builder.end_element()  # w:tblStylePr


def write_doc_defaults(writer: DocxDocumentWriterBase) -> None:
    styles = writer.document.styles
    builder = writer.current_builder

    builder.start_element("w:docDefaults")

    builder.start_element("w:rPrDefault")

    defaultRunPr = styles.default_run_pr

    remove_invariant_locale(defaultRunPr, fontattr.LocaleIdFarEast)
    remove_invariant_locale(defaultRunPr, fontattr.LocaleIdBi)

    NrxRunPrWriterBase.write_for_styles(defaultRunPr, defaultRunPr, writer)
    builder.end_element()  # w:rPrDefault

    builder.start_element("w:pPrDefault")
    nrxparaprwriter.write(styles.default_para_pr, writer)
    builder.end_element()  # w:pPrDefault

    builder.end_element()  # w:docDefaults
from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.math.mathlinebreak import MathLineBreak
    from aspose.words_foss.model.math.mathscript import MathScript
    from aspose.words_foss.model.math.mathstyle import MathStyle
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.text.runpr import RunPr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    MathScript = _lazy_import(globals(), 'MathScript', 'aspose.words_foss.model.math.mathscript', 'MathScript')
    MathStyle = _lazy_import(globals(), 'MathStyle', 'aspose.words_foss.model.math.mathstyle', 'MathStyle')


class NrxRunPrWriterBase_partial_part_2:
    def is_write_math_pr(self, writer: INrxWriterContext) -> bool:
        raise NotImplementedError

    def write_for_nodes(self, runPr: RunPr, attrSource: IRunAttrSource, writePPrElementStart: bool, writer: INrxWriterContext) -> bool:
        from aspose.words_foss.rw.nrx.writer.nrxrunprwriterbase import NrxRunPrWriterBase

        builder = writer.builder

        if runPr.is_math_run_pr and self.is_write_math_pr(writer):
            self.write_math_pr(writer, runPr)

        if runPr.format_revision is not None:
            # Calculate and write the AfterChanges attribute collection.
            after_changes = attrcollectionextension.clone(runPr)
            after_changes.accept_format_revision()
            # Force writing w:rPr always here because we need it to contain w:rPrChange that we always write below.
            NrxRunPrWriterBase.write_start(after_changes, attrSource, True, writePPrElementStart, True, writer, False)

            # Write the BeforeChanges attribute collection.
            builder.write_revision_start(runPr.format_revision, "w:rPrChange", writer.get_next_annotation_id())
            if NrxRunPrWriterBase.write_start(runPr, attrSource, True, False, False, writer, True):
                builder.end_element("w:rPr")
            builder.write_revision_end()  # w:rPrChange

            builder.end_element("w:rPr")
            return True
        elif NrxRunPrWriterBase.write_start(runPr, attrSource, True, writePPrElementStart, False, writer, False):
            builder.end_element("w:rPr")
            return True
        else:
            return False

    @staticmethod
    def write_for_styles(runPr: RunPr, attrSource: IRunAttrSource, writer: INrxWriterContext) -> None:
        from aspose.words_foss.rw.nrx.writer.nrxrunprwriterbase import NrxRunPrWriterBase

        if runPr is None:
            return

        if runPr.format_revision is not None:
            # Calculate and write the AfterChanges attribute collection.
            after_changes = attrcollectionextension.clone(runPr)
            after_changes.accept_format_revision()
            # Force writing w:rPr always here because we need it to contain w:rPrChange that we always write below.
            NrxRunPrWriterBase.write_start(after_changes, attrSource, False, False, True, writer, False)

            # Write the BeforeChanges attribute collection.
            # It seems that Word uses 0 as Id for style revisions.
            writer.builder.write_revision_start(runPr.format_revision, "w:rPrChange", 0)
            if NrxRunPrWriterBase.write_start(runPr, attrSource, False, False, False, writer, True):
                writer.builder.end_element("w:rPr")
            writer.builder.write_revision_end()  # w:rPrChange

            writer.builder.end_element("w:rPr")
        elif NrxRunPrWriterBase.write_start(runPr, attrSource, False, False, False, writer, False):
            writer.builder.end_element("w:rPr")

    def write_math_line_break(self, mathLineBreak: MathLineBreak, builder: NrxXmlBuilder) -> None:
        raise NotImplementedError

    def write_math_pr(self, writer: INrxWriterContext, runPr: RunPr) -> None:
        builder = writer.builder
        if runPr.count > 0:  # we have at least one non-default pr in m:rPr, so lets write it.
            builder.start_element("m:rPr")
            builder.write_val_if_true("m:lit", runPr.math_is_literal)
            builder.write_val_if_true("m:nor", runPr.math_is_normal_text)

            math_script = runPr.math_script
            if math_script != MathScript.Default:
                builder.write_val("m:scr", docxenum.math_script_type_to_docx(math_script))

            math_style = runPr.math_style
            if math_style != MathStyle.Default:
                builder.write_val("m:sty", docxenum.math_style_type_to_docx(math_style))

            if runPr.math_line_break is not None:
                self.write_math_line_break(runPr.math_line_break, builder)

            builder.write_val_if_true("m:aln", runPr.math_is_alignment_point)

            builder.end_element("m:rPr")
from __future__ import annotations
from aspose.words_foss.model.text import run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.nrx import nrxrunenum
    from aspose.foundation.base import localeconverter
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
    from aspose.words_foss.model.text.rubychunkcollection import RubyChunkCollection
    from aspose.words_foss.model.text.runpr import RunPr
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    nrxrunenum = _lazy_import(globals(), 'nrxrunenum', 'aspose.words_foss.model.nrx', 'nrxrunenum')
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')


class NrxRunWriter:
    def write_inline(self, inline: Inline) -> None:
        raise NotImplementedError

    def write_ruby(self, writer: INrxWriterContext, inline: Inline) -> None:
        ruby = inline.run_pr[fontattr.Ruby]
        self.write_run_start(inline)

        builder = writer.builder
        builder.start_element("w:ruby")

        builder.start_element("w:rubyPr")

        # WORDSNET-18692 Preserve element writing order as described in the ECMA-376 spec.
        builder.write_val("w:rubyAlign", nrxrunenum.ruby_alignment_to_xml(ruby.Alignment))
        builder.write_val("w:hps", ruby.TopSize)
        builder.write_val("w:hpsRaise", ruby.Distance)
        builder.write_val("w:hpsBaseText", ruby.BaseSize)

        lid_tag = (
            localeconverter.locale_to_docx_tag(int(ruby.Language))
            if writer.is_docx
            else localeconverter.locale_to_wml_tag(int(ruby.Language))
        )

        builder.write_val("w:lid", lid_tag)

        builder.end_element("w:rubyPr")

        builder.start_element("w:rt")
        self.write_ruby_chunks(writer, ruby.top)
        builder.end_element("w:rt")

        builder.start_element("w:rubyBase")
        self.write_ruby_chunks(writer, ruby.base)
        builder.end_element("w:rubyBase")

        builder.end_element("w:ruby")
        self.write_run_end(inline.run_pr)

    def write_ruby_chunks(self, writer: INrxWriterContext, chunks: RubyChunkCollection) -> None:
        for ruby_chunk in chunks:
            top_run = run.Run(writer.document, ruby_chunk.Text, ruby_chunk.RunPr)
            self.write_inline(top_run)

    def write_run_end(self, runPr: RunPr) -> None:
        raise NotImplementedError

    def write_run_start(self, inline: Inline) -> None:
        raise NotImplementedError
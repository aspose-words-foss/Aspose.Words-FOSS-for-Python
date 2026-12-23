from __future__ import annotations
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi.bidilevellist import BidiLevelList
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.reader.htmlbiditextarranger import HtmlBidiTextArranger
    from aspose.words_foss.model.text.rubyalignment import RubyAlignment
    from aspose.words_foss.model.text.runpr import RunPr
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    HtmlBidiTextArranger = _lazy_import(globals(), 'HtmlBidiTextArranger', 'aspose.words_foss.rw.html.reader.htmlbiditextarranger', 'HtmlBidiTextArranger')
    RubyAlignment = _lazy_import(globals(), 'RubyAlignment', 'aspose.words_foss.model.text.rubyalignment', 'RubyAlignment')


class HtmlRubyReader:
    def __init__(self, builder: DocumentBuilder, rubyElementDeclarations: CssDeclarationCollection, textIsInVisualOrder: bool) -> None:

        self.__builder: DocumentBuilder = builder

        self.__bidi_text_arranger: HtmlBidiTextArranger = HtmlBidiTextArranger(self.__builder, textIsInVisualOrder, False)
        self.__is_writing_top_text: bool = False

        from aspose.words_foss.model.text.ruby import Ruby
        self.__current_ruby: 'Ruby' = Ruby()
        alignment = rubyElementDeclarations.get_identifier("ruby-align")
        if alignment == "left":
            self.__current_ruby.Alignment = RubyAlignment.Left
        elif alignment in ("auto", "center", "line-edge"):
            self.__current_ruby.Alignment = RubyAlignment.Center
        elif alignment == "right":
            self.__current_ruby.Alignment = RubyAlignment.Right
        elif alignment == "distribute-letter":
            self.__current_ruby.Alignment = RubyAlignment.DistributeLetter
        else:
            self.__current_ruby.Alignment = RubyAlignment.DistributeSpace

    def collapse_whitespace_after_text(self) -> bool:
        return self.__bidi_text_arranger.collapse_whitespace_after_text()

    def flush(self) -> None:
        if self.__current_ruby.base.count > 0 and self.__current_ruby.top.count > 0:
            run = Run(self.__builder.document, "", self.__builder.get_run_pr_copy())
            run.run_pr.set_attr(fontattr.Ruby, self.__current_ruby)
            self.__builder.insert_node(run)
        else:
            self.__bidi_text_arranger.rearrange_and_write_text()

    @property
    def is_empty(self) -> bool:
        return self.__bidi_text_arranger.is_empty

    @property
    def is_writing_top_text(self) -> bool:
        return self.__is_writing_top_text

    @is_writing_top_text.setter
    def is_writing_top_text(self, value: bool) -> None:
        self.__is_writing_top_text = value

    def write_text(self, text: str, runPr: RunPr, activeBidiLevels: BidiLevelList, dontCollapseLastSpace: bool) -> None:
        from aspose.words_foss.model.text.rubychunk import RubyChunk

        if self.__is_writing_top_text:
            top_chunk = RubyChunk()
            top_chunk.Text = text
            top_chunk.RunPr = runPr

            self.__current_ruby.top.add(top_chunk)
            self.__current_ruby.TopSize = runPr.size
        else:
            base_chunk = RubyChunk()
            base_chunk.Text = text
            base_chunk.RunPr = runPr

            self.__current_ruby.base.add(base_chunk)
            self.__current_ruby.BaseSize = runPr.size

            self.__current_ruby.Distance = runPr.size

        self.__bidi_text_arranger.append(text, runPr, activeBidiLevels, dontCollapseLastSpace, None)
from __future__ import annotations
from aspose.words_foss.rw.markdown.writer.markdownemphasiswriterbase import MarkdownEmphasisWriterBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.rw.txt.writer.txtcontentlines import TxtContentLines
    from aspose.words_foss.rw.markdown.strikethroughinlineblock import StrikethroughInlineBlock
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import inlinehelper
else:
    StrikethroughInlineBlock = _lazy_import(globals(), 'StrikethroughInlineBlock', 'aspose.words_foss.rw.markdown.strikethroughinlineblock', 'StrikethroughInlineBlock')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')


class MarkdownStrikeThroughWriter(MarkdownEmphasisWriterBase):
    def __init__(self, contentLines: TxtContentLines, src: IRunAttrSource) -> None:
        super().__init__(contentLines)
        self._is_emphasized = (src is not None) and inlinehelper.get_bool(src, fontattr.StrikeThrough)

    @property
    def close_delimiter(self) -> str:
        if self.UseHtmlSyntax:
            return "</s>"
        return StrikethroughInlineBlock.Delimiter

    @property
    def delimiter(self) -> str:
        if self.UseHtmlSyntax:
            return "<s>"
        return StrikethroughInlineBlock.Delimiter

    def get_is_emphasized(self, src: IRunAttrSource) -> bool:
        return (src is not None) and inlinehelper.get_bool(src, fontattr.StrikeThrough)
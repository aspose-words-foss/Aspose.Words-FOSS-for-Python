from __future__ import annotations
from aspose.words_foss.rw.markdown.writer.markdownemphasiswriterbase import MarkdownEmphasisWriterBase
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.rw.txt.writer.txtcontentlines import TxtContentLines
    from aspose.words_foss.rw.markdown.underlineinlineblock import UnderlineInlineBlock
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    UnderlineInlineBlock = _lazy_import(globals(), 'UnderlineInlineBlock', 'aspose.words_foss.rw.markdown.underlineinlineblock', 'UnderlineInlineBlock')


class MarkdownUnderlineWriter(MarkdownEmphasisWriterBase):
    def __init__(self, contentLines: TxtContentLines, src: IRunAttrSource) -> None:
        super().__init__(contentLines)
        self._is_emphasized = (src is not None) and (
            Underline(inlinehelper.fetch_attr(src, fontattr.Underline)) != Underline.None_
        )

    @property
    def close_delimiter(self) -> str:
        return "</u>" if self.UseHtmlSyntax else UnderlineInlineBlock.Delimiter

    @property
    def delimiter(self) -> str:
        return "<u>" if self.UseHtmlSyntax else UnderlineInlineBlock.Delimiter

    def get_is_emphasized(self, src: IRunAttrSource) -> bool:
        return (src is not None) and (
            Underline(inlinehelper.fetch_attr(src, fontattr.Underline)) != Underline.None_
        )
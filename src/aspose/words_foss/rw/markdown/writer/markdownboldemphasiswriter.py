from __future__ import annotations
from aspose.words_foss.rw.markdown.writer.markdownemphasiswriterbase import MarkdownEmphasisWriterBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.rw.markdown.boldinlineblock import BoldInlineBlock
    from aspose.words_foss.rw.markdown.flankingtype import FlankingType
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.rw.txt.writer.txtcontentlines import TxtContentLines
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    BoldInlineBlock = _lazy_import(globals(), 'BoldInlineBlock', 'aspose.words_foss.rw.markdown.boldinlineblock', 'BoldInlineBlock')
    FlankingType = _lazy_import(globals(), 'FlankingType', 'aspose.words_foss.rw.markdown.flankingtype', 'FlankingType')


class MarkdownBoldEmphasisWriter(MarkdownEmphasisWriterBase):
    def __init__(self, contentLines: TxtContentLines, src: IRunAttrSource) -> None:
        super().__init__(contentLines)
        self.__delimiter: str = BoldInlineBlock.AsteriskDelimiter
        self._is_emphasized = (src is not None) and inlinehelper.get_bool(src, fontattr.Bold)

    @property
    def close_delimiter(self) -> str:
        return "</b>" if self.UseHtmlSyntax else self.__delimiter

    @property
    def delimiter(self) -> str:
        return "<b>" if self.UseHtmlSyntax else self.__delimiter

    def get_is_emphasized(self, src: IRunAttrSource) -> bool:
        return (src is not None) and inlinehelper.get_bool(src, fontattr.Bold)

    def switch_to_underscore(self) -> bool:
        # The underscore delimiter cannot be set if flanking of opening delimiter is not strong Left.
        if (self.opening_flanking != FlankingType.Left) or self.UseHtmlSyntax:
            return False

        if self.__delimiter != BoldInlineBlock.UnderscoreDelimiter:
            self.__delimiter = BoldInlineBlock.UnderscoreDelimiter
            self.replace_opening(self.__delimiter)

        return True
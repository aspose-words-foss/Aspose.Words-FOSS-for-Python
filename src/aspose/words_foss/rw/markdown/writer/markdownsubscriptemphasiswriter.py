from __future__ import annotations
from aspose.words_foss.rw.markdown.writer.markdownemphasiswriterbase import MarkdownEmphasisWriterBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.text.runverticalalignment import RunVerticalAlignment
    from aspose.words_foss.rw.txt.writer.txtcontentlines import TxtContentLines
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    RunVerticalAlignment = _lazy_import(globals(), 'RunVerticalAlignment', 'aspose.words_foss.model.text.runverticalalignment', 'RunVerticalAlignment')


class MarkdownSubscriptEmphasisWriter(MarkdownEmphasisWriterBase):
    def __init__(self, contentLines: TxtContentLines, src: IRunAttrSource) -> None:
        super().__init__(contentLines)
        self._is_emphasized = MarkdownSubscriptEmphasisWriter.has_subscript_attr(src)

    @property
    def close_delimiter(self) -> str:
        return "</sub>"

    @property
    def delimiter(self) -> str:
        return "<sub>"

    def get_is_emphasized(self, src: IRunAttrSource) -> bool:
        return MarkdownSubscriptEmphasisWriter.has_subscript_attr(src)

    @staticmethod
    def has_subscript_attr(src: IRunAttrSource) -> bool:
        if src is None:
            return False
        value = src.get_direct_run_attr(fontattr.VerticalAlignment)
        return (value is not None) and (RunVerticalAlignment(value) == RunVerticalAlignment.Subscript)
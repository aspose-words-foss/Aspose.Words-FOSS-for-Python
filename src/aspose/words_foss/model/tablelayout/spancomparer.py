from __future__ import annotations
from dotnet.collections import IComparer
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.tablelayout.spancell import SpanCell


class SpanComparer(IComparer):
    def __init__(self) -> None:
        super().__init__()

    def compare(self, x: SpanCell, y: SpanCell) -> int:
        span1 = x.span
        span2 = y.span

        return (span1 > span2) - (span1 < span2)
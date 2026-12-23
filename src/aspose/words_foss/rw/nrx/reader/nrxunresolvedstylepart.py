from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.styles.style import Style


class NrxUnresolvedStylePart:
    def __init__(self, style: Style) -> None:
        self.Style: Style = style
        self.BasedOn: object = None
        self.Next: object = None
        self.Link: object = None
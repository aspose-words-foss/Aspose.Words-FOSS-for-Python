from __future__ import annotations

import copy

from aspose.foundation.base.language import Language


class ThemeFontLanguages:
    def __init__(self) -> None:
        self.Latin: Language = Language.NoProof
        self.EastAsia: Language = Language.NoProof
        self.Bidi: Language = Language.NoProof

    def clone(self) -> ThemeFontLanguages:
        return copy.copy(self)
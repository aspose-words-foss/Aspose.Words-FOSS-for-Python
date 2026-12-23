from __future__ import annotations

import copy


class DmlAutoFitMode:
    def clone(self) -> DmlAutoFitMode:
        return copy.copy(self)
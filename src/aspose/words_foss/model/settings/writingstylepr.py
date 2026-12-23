from __future__ import annotations

import copy


class WritingStylePr:
    def __init__(self) -> None:
        self.Lang: str = None
        self.VendorId: int = 0
        self.DllVersion: int = 0
        self.NlCheck: bool = False
        self.OptionSet: int = 0

    def clone(self) -> WritingStylePr:
        return copy.copy(self)
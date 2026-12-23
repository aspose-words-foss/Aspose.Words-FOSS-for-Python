from __future__ import annotations

import copy


class DmlChartColorMapOverride:
    def __init__(self) -> None:
        self.Bg1: str = None
        self.Tx1: str = None
        self.Bg2: str = None
        self.Tx2: str = None
        self.Accent1: str = None
        self.Accent2: str = None
        self.Accent3: str = None
        self.Accent4: str = None
        self.Accent5: str = None
        self.Accent6: str = None
        self.Hlink: str = None
        self.FolHlink: str = None

    def clone(self) -> DmlChartColorMapOverride:
        return copy.copy(self)
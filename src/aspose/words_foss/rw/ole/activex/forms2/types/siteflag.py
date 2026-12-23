# generated from process group siteflag
from __future__ import annotations
from enum import IntFlag

class SiteFlag(IntFlag):

    None_ = 0
    TabStop = 1
    Visible = 2
    Default = 4
    Cancel = 8
    Streamed = 16
    AutoSize = 32
    Unused1 = 192
    PreserveHeight = 256
    FitToParent = 512
    Reserved1 = 7168
    SelectChild = 8192
    Unused2 = 245760
    PromoteControls = 262144

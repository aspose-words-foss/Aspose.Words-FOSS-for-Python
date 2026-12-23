# generated from process group designextenderflag
from __future__ import annotations
from enum import IntFlag

class DesignExtenderFlag(IntFlag):

    None_ = 0
    InheritDesign = 1
    Design = 2
    InheritShowToolbox = 4
    ShowToolbox = 8
    InheritShowGrid = 16
    ShowGrid = 32
    InheritSnapToGrid = 64
    SnapToGrid = 128
    InheritGridX = 256
    InheritGridY = 512
    InheritClickControl = 1024
    InheritDblClickControl = 2048
    InheritShowInvisible = 4096
    ShowInvisible = 8192
    InheritShowTooltips = 16384
    ShowTooltips = 32768
    InheritLayoutImmediate = 65536
    LayoutImmediate = 131072

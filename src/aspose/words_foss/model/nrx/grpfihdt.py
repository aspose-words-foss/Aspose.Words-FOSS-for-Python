# generated from process group grpfihdt
from __future__ import annotations
from enum import IntFlag

class GrpfIhdt(IntFlag):

    None_ = 0
    HeaderEven = 1
    HeaderPrimary = 2
    FooterEven = 4
    FooterPrimary = 8
    HeaderFirst = 16
    FooterFirst = 32
    All = 63

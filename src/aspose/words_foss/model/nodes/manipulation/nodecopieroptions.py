# generated from process group nodecopieroptions
from __future__ import annotations
from enum import IntFlag

class NodeCopierOptions(IntFlag):

    None_ = 0
    UseSourceStartAncestorPr = 1
    SkipCrossStructureAnnotations = 2
    CloneNode = 4
    ProcessBoundBlockAnnotationAsInline = 8
    ProlongRangeStartSectionHeadersFooters = 16

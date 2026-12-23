# generated from process group fieldupdatecleanupactions
from __future__ import annotations
from enum import IntFlag

class FieldUpdateCleanupActions(IntFlag):

    None_ = 0
    RemoveFieldCode = 1
    RemoveFieldResult = 2
    RemoveContainingFieldCode = 4
    RemoveContainingParagraphIfEmpty = 8
    RemoveContainingParagraphWithPunctuationMarks = 16

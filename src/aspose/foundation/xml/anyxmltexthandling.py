# generated from process group anyxmltexthandling
from __future__ import annotations
from enum import IntFlag

class AnyXmlTextHandling(IntFlag):

    None_ = 0
    Text = 1
    SignificantWhitespace = 2
    Whitespace = 4
    ProcessingInstruction = 8
    EntityReference = 16

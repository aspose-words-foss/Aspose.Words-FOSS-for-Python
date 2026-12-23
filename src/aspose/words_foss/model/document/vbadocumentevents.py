# generated from process group vbadocumentevents
from __future__ import annotations
from enum import IntFlag

class VbaDocumentEvents(IntFlag):

    New = 1
    Open = 2
    Close = 4
    Sync = 8
    XmlAfterInsert = 16
    XmlBeforeDelete = 32
    ContentControlAfterInsert = 256
    ContentControlBeforeDelete = 512
    ContentControlOnExit = 1024
    ContentControlOnEnter = 2048
    StoreUpdate = 4096
    ContentControlContentUpdate = 8192
    BuildingBlockAfterInsert = 16384

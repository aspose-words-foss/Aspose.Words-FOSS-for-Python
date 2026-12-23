# generated from process group documentvalidatoractions
from __future__ import annotations
from enum import IntFlag

class DocumentValidatorActions(IntFlag):

    None_ = 0
    ExpandTableStyles = 1
    UpdateFontInfo = 2
    ConvertLegacyListFormatting = 8
    NormalizeHorizontalMerge = 32
    ConvertDmlPicturesToVml = 64
    UpdateListLabels = 128
    ExplicitAutoPreferredWidth = 256
    PrepareShapesForRendering = 1024
    WordTableLimits = 2048
    LongBookmarkNames = 4096
    NonMSWordFormat = 201
    Rendering = 1257

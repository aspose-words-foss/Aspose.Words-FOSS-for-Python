# generated from process group warningtype
from __future__ import annotations
from enum import IntFlag
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class WarningType(IntFlag):

    DATA_LOSS_CATEGORY = 255
    DataLossCategory = DATA_LOSS_CATEGORY
    DATA_LOSS = 1
    DataLoss = DATA_LOSS
    MAJOR_FORMATTING_LOSS_CATEGORY = 65280
    MajorFormattingLossCategory = MAJOR_FORMATTING_LOSS_CATEGORY
    MAJOR_FORMATTING_LOSS = 256
    MajorFormattingLoss = MAJOR_FORMATTING_LOSS
    MINOR_FORMATTING_LOSS_CATEGORY = 16711680
    MinorFormattingLossCategory = MINOR_FORMATTING_LOSS_CATEGORY
    MINOR_FORMATTING_LOSS = 65536
    MinorFormattingLoss = MINOR_FORMATTING_LOSS
    FONT_SUBSTITUTION = 131072
    FontSubstitution = FONT_SUBSTITUTION
    FONT_EMBEDDING = 262144
    FontEmbedding = FONT_EMBEDDING
    UNEXPECTED_CONTENT_CATEGORY = 251658240
    UnexpectedContentCategory = UNEXPECTED_CONTENT_CATEGORY
    UNEXPECTED_CONTENT = 16777216
    UnexpectedContent = UNEXPECTED_CONTENT
    HINT = 268435456
    Hint = HINT


WarningType.name = _api.names({'DATA_LOSS': 'DataLoss', 'DATA_LOSS_CATEGORY': 'DataLossCategory', 'FONT_EMBEDDING': 'FontEmbedding', 'FONT_SUBSTITUTION': 'FontSubstitution', 'HINT': 'Hint', 'MAJOR_FORMATTING_LOSS': 'MajorFormattingLoss', 'MAJOR_FORMATTING_LOSS_CATEGORY': 'MajorFormattingLossCategory', 'MINOR_FORMATTING_LOSS': 'MinorFormattingLoss', 'MINOR_FORMATTING_LOSS_CATEGORY': 'MinorFormattingLossCategory', 'UNEXPECTED_CONTENT': 'UnexpectedContent', 'UNEXPECTED_CONTENT_CATEGORY': 'UnexpectedContentCategory'})

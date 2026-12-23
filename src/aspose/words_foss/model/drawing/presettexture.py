# generated from process group presettexture
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class PresetTexture(IntEnum):

    NONE = -1
    None_ = NONE
    BLUE_TISSUE_PAPER = 1
    BlueTissuePaper = BLUE_TISSUE_PAPER
    BOUQUET = 2
    Bouquet = BOUQUET
    BROWN_MARBLE = 3
    BrownMarble = BROWN_MARBLE
    CANVAS = 4
    Canvas = CANVAS
    CORK = 5
    Cork = CORK
    DENIM = 6
    Denim = DENIM
    FISH_FOSSIL = 7
    FishFossil = FISH_FOSSIL
    GRANITE = 8
    Granite = GRANITE
    GREEN_MARBLE = 9
    GreenMarble = GREEN_MARBLE
    MEDIUM_WOOD = 10
    MediumWood = MEDIUM_WOOD
    NEWSPRINT = 11
    Newsprint = NEWSPRINT
    OAK = 12
    Oak = OAK
    PAPER_BAG = 13
    PaperBag = PAPER_BAG
    PAPYRUS = 14
    Papyrus = PAPYRUS
    PARCHMENT = 15
    Parchment = PARCHMENT
    PINK_TISSUE_PAPER = 16
    PinkTissuePaper = PINK_TISSUE_PAPER
    PURPLE_MESH = 17
    PurpleMesh = PURPLE_MESH
    RECYCLED_PAPER = 18
    RecycledPaper = RECYCLED_PAPER
    SAND = 19
    Sand = SAND
    STATIONERY = 20
    Stationery = STATIONERY
    WALNUT = 21
    Walnut = WALNUT
    WATER_DROPLETS = 22
    WaterDroplets = WATER_DROPLETS
    WHITE_MARBLE = 23
    WhiteMarble = WHITE_MARBLE
    WOVEN_MAT = 24
    WovenMat = WOVEN_MAT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


PresetTexture.name = _api.names({'BLUE_TISSUE_PAPER': 'BlueTissuePaper', 'BOUQUET': 'Bouquet', 'BROWN_MARBLE': 'BrownMarble', 'CANVAS': 'Canvas', 'CORK': 'Cork', 'DENIM': 'Denim', 'FISH_FOSSIL': 'FishFossil', 'GRANITE': 'Granite', 'GREEN_MARBLE': 'GreenMarble', 'MEDIUM_WOOD': 'MediumWood', 'NEWSPRINT': 'Newsprint', 'NONE': 'None_', 'OAK': 'Oak', 'PAPER_BAG': 'PaperBag', 'PAPYRUS': 'Papyrus', 'PARCHMENT': 'Parchment', 'PINK_TISSUE_PAPER': 'PinkTissuePaper', 'PURPLE_MESH': 'PurpleMesh', 'RECYCLED_PAPER': 'RecycledPaper', 'SAND': 'Sand', 'STATIONERY': 'Stationery', 'WALNUT': 'Walnut', 'WATER_DROPLETS': 'WaterDroplets', 'WHITE_MARBLE': 'WhiteMarble', 'WOVEN_MAT': 'WovenMat'})

from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.crypto import hashutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.io import streamutil
    from aspose.foundation.skia.system.drawing.drawing2d.hatchstyle import HatchStyle
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.core.fillutil_partial_part_1 import hatch_style_to_pattern_type
    from aspose.words_foss.model.drawing.patterntype import PatternType
    from aspose.words_foss.model.drawing.presettexture import PresetTexture
    from aspose.words_foss.resourceutil import fetch_resource_stream
    from aspose.words_foss.rw.vml.vmlenum import get_hatch_style
else:
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    HatchStyle = _lazy_import(globals(), 'HatchStyle', 'aspose.foundation.skia.system.drawing.drawing2d.hatchstyle', 'HatchStyle')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    hatch_style_to_pattern_type = _lazy_import(globals(), 'hatch_style_to_pattern_type', 'aspose.words_foss.model.drawing.core.fillutil_partial_part_1', 'hatch_style_to_pattern_type')
    PatternType = _lazy_import(globals(), 'PatternType', 'aspose.words_foss.model.drawing.patterntype', 'PatternType')
    PresetTexture = _lazy_import(globals(), 'PresetTexture', 'aspose.words_foss.model.drawing.presettexture', 'PresetTexture')
    fetch_resource_stream = _lazy_import(globals(), 'fetch_resource_stream', 'aspose.words_foss.resourceutil', 'fetch_resource_stream')
    get_hatch_style = _lazy_import(globals(), 'get_hatch_style', 'aspose.words_foss.rw.vml.vmlenum', 'get_hatch_style')


def get_fill_color(presetTexture: PresetTexture) -> DrColor:
    if presetTexture == PresetTexture.BlueTissuePaper:
        return DrColor.from_argb(204, 236, 255)
    if presetTexture == PresetTexture.Bouquet:
        return DrColor.from_argb(204, 204, 255)
    if presetTexture == PresetTexture.BrownMarble:
        return DrColor.from_argb(102, 51, 0)
    if presetTexture == PresetTexture.Canvas:
        return DrColor.from_argb(255, 255, 204)
    if presetTexture == PresetTexture.Cork:
        return DrColor.from_argb(153, 102, 0)
    if presetTexture == PresetTexture.Denim:
        return DrColor.from_argb(102, 153, 255)
    if presetTexture in (PresetTexture.FishFossil, PresetTexture.Oak,
                         PresetTexture.PaperBag, PresetTexture.Papyrus):
        return DrColor.from_argb(255, 204, 153)
    if presetTexture == PresetTexture.Granite:
        return DrColor.from_argb(221, 221, 221)
    if presetTexture == PresetTexture.GreenMarble:
        return DrColor.from_argb(0, 102, 0)
    if presetTexture == PresetTexture.MediumWood:
        return DrColor.from_argb(153, 102, 51)
    if presetTexture == PresetTexture.Newsprint:
        return DrColor.from_argb(248, 248, 248)
    if presetTexture == PresetTexture.Parchment:
        return DrColor.from_argb(255, 255, 204)
    if presetTexture == PresetTexture.PinkTissuePaper:
        return DrColor.from_argb(255, 204, 204)
    if presetTexture == PresetTexture.PurpleMesh:
        return DrColor.from_argb(153, 0, 204)
    if presetTexture == PresetTexture.Sand:
        return DrColor.Silver
    if presetTexture == PresetTexture.Stationery:
        return DrColor.from_argb(255, 255, 204)
    if presetTexture == PresetTexture.Walnut:
        return DrColor.from_argb(102, 51, 0)
    if presetTexture == PresetTexture.WaterDroplets:
        return DrColor.from_argb(204, 255, 255)
    if presetTexture == PresetTexture.WovenMat:
        return DrColor.from_argb(255, 204, 102)
    return None


def get_pattern_bytes(patternName: str) -> list[int]:
    from aspose.words_foss.model.drawing.core import fillutil
    cache = fillutil.resource_bytes_cache()
    data = cache[patternName]
    if data is None or len(data) == 0:
        text = '' if patternName is None else patternName
        data = load_resource(f"Aspose.Words.Resources.Patterns.{text}.png")
        cache[patternName] = data
    return data


def get_pattern_type(binData: list[int]) -> PatternType:
    style = get_hatch_style(binData)
    if (style != HatchStyle.Horizontal and style != HatchStyle.Vertical
            and style != HatchStyle.WideUpwardDiagonal
            and style != HatchStyle.WideDownwardDiagonal
            and style != HatchStyle.BackwardDiagonal
            and style != HatchStyle.ForwardDiagonal
            and style != HatchStyle.DiagonalCross):
        return hatch_style_to_pattern_type(style)
    texture_hash = hashutil.get_sha_512_hash(binData).get_hash_code()
    table = {
        0xa58e7134: PatternType.Horizontal,
        0x865eeb88: PatternType.Vertical,
        0xc23f7cc5: PatternType.DownwardDiagonal,
        0x14226ec2: PatternType.UpwardDiagonal,
        0x23bb9fa8: PatternType.DiagonalCross,
        0x90780831: PatternType.WideUpwardDiagonal,
        0x0b0cc343: PatternType.WideUpwardDiagonal,
        0xe2eb1a93: PatternType.WideDownwardDiagonal,
        0xacde8b53: PatternType.WideDownwardDiagonal,
    }
    return table.get(texture_hash & 0xFFFFFFFF, PatternType.None_)


def get_texture_by_hash(textureHash: int) -> PresetTexture:
    table = {
        0x4b6f30f3: PresetTexture.BlueTissuePaper,
        0x19f95cce: PresetTexture.Bouquet,
        0x6060b43e: PresetTexture.BrownMarble,
        0x749f777e: PresetTexture.Canvas,
        0x7d93c35b: PresetTexture.Cork,
        0x49d6b1d0: PresetTexture.Denim,
        0xc4befeea: PresetTexture.FishFossil,
        0x520dad48: PresetTexture.Granite,
        0x229b9757: PresetTexture.GreenMarble,
        0x706c7a5: PresetTexture.MediumWood,
        0xf7b9214c: PresetTexture.Newsprint,
        0x7193b784: PresetTexture.Oak,
        0xac1bca2c: PresetTexture.PaperBag,
        0x82bdb4e2: PresetTexture.Papyrus,
        0xc64275c1: PresetTexture.Parchment,
        0xe58841fa: PresetTexture.PinkTissuePaper,
        0xa02b859: PresetTexture.PurpleMesh,
        0x514b7f5a: PresetTexture.RecycledPaper,
        0xb28a8bc0: PresetTexture.Sand,
        0x2bb08a79: PresetTexture.Stationery,
        0xfaedf5e7: PresetTexture.Walnut,
        0x7af8100d: PresetTexture.WaterDroplets,
        0xaa54ea96: PresetTexture.WhiteMarble,
        0xd993b560: PresetTexture.WovenMat,
    }
    return table.get(textureHash & 0xFFFFFFFF, PresetTexture.None_)


def get_texture_bytes(textureName: str) -> list[int]:
    from aspose.words_foss.model.drawing.core import fillutil
    cache = fillutil.resource_bytes_cache()
    data = cache[textureName]
    if data is None or len(data) == 0:
        text = '' if textureName is None else textureName
        data = load_resource(f"Aspose.Words.Resources.PresetTextures.{text}.jpeg")
        cache[textureName] = data
    return data


def get_texture_name(presetTexture: PresetTexture) -> str:
    names = {
        PresetTexture.BlueTissuePaper: "BlueTissuePaper",
        PresetTexture.Bouquet: "Bouquet",
        PresetTexture.BrownMarble: "BrownMarble",
        PresetTexture.Canvas: "Canvas",
        PresetTexture.Cork: "Cork",
        PresetTexture.Denim: "Denim",
        PresetTexture.FishFossil: "FishFossil",
        PresetTexture.Granite: "Granite",
        PresetTexture.GreenMarble: "GreenMarble",
        PresetTexture.MediumWood: "MediumWood",
        PresetTexture.Newsprint: "Newsprint",
        PresetTexture.Oak: "Oak",
        PresetTexture.PaperBag: "PaperBag",
        PresetTexture.Papyrus: "Papyrus",
        PresetTexture.Parchment: "Parchment",
        PresetTexture.PinkTissuePaper: "PinkTissuePaper",
        PresetTexture.PurpleMesh: "PurpleMesh",
        PresetTexture.RecycledPaper: "RecycledPaper",
        PresetTexture.Sand: "Sand",
        PresetTexture.Stationery: "Stationery",
        PresetTexture.Walnut: "Walnut",
        PresetTexture.WaterDroplets: "WaterDroplets",
        PresetTexture.WhiteMarble: "WhiteMarble",
        PresetTexture.WovenMat: "WovenMat",
    }
    if presetTexture not in names:
        raise ArgumentOutOfRangeException("presetTexture", "The specified texture is out of range.")
    return names[presetTexture]


def get_texture_title(presetTexture: PresetTexture) -> str:
    titles = {
        PresetTexture.BlueTissuePaper: "Blue tissue paper",
        PresetTexture.Bouquet: "Bouquet",
        PresetTexture.BrownMarble: "Brown marble",
        PresetTexture.Canvas: "Canvas",
        PresetTexture.Cork: "Cork",
        PresetTexture.Denim: "Denim",
        PresetTexture.FishFossil: "Fish fossil",
        PresetTexture.Granite: "Granite",
        PresetTexture.GreenMarble: "Green marble",
        PresetTexture.MediumWood: "Medium wood",
        PresetTexture.Newsprint: "Newsprint",
        PresetTexture.Oak: "Oak",
        PresetTexture.PaperBag: "Paper bag",
        PresetTexture.Papyrus: "Papyrus",
        PresetTexture.Parchment: "Parchment",
        PresetTexture.PinkTissuePaper: "Pink tissue paper",
        PresetTexture.PurpleMesh: "Purple mesh",
        PresetTexture.RecycledPaper: "Recycled paper",
        PresetTexture.Sand: "Sand",
        PresetTexture.Stationery: "Stationery",
        PresetTexture.Walnut: "Walnut",
        PresetTexture.WaterDroplets: "Water droplets",
        PresetTexture.WhiteMarble: "White marble",
        PresetTexture.WovenMat: "Woven mat",
    }
    if presetTexture not in titles:
        raise ArgumentOutOfRangeException("presetTexture", "The specified texture is out of range.")
    return titles[presetTexture]


def load_resource(resourceName: str) -> list[int]:
    try:
        with fetch_resource_stream(resourceName) as stream:
            data = streamutil.copy_stream_to_byte_array(stream)
            return data
    except Exception:
        return []
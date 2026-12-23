from __future__ import annotations

import enum


class TiffTag(enum.IntEnum):
    """BitMiracle.LibTiff.Classic.TiffTag: the TIFF tag codes the port uses, member names as in C#."""

    IMAGEWIDTH = 256
    IMAGELENGTH = 257
    BITSPERSAMPLE = 258
    COMPRESSION = 259
    PHOTOMETRIC = 262
    ORIENTATION = 274
    SAMPLESPERPIXEL = 277
    XRESOLUTION = 282
    YRESOLUTION = 283
    PLANARCONFIG = 284
    GROUP3OPTIONS = 292
    GROUP4OPTIONS = 293
    EXTRASAMPLES = 338

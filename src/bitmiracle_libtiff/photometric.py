import enum


class Photometric(enum.IntEnum):
    """BitMiracle.LibTiff.Classic.Photometric: values of the TIFF Photometric tag (262).

    Only the members the project touches are present; values are the TIFF codes.
    """

    MINISWHITE = 0
    RGB = 2

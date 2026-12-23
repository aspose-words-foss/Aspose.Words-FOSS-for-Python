from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.images.exiforientation import ExifOrientation
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
else:
    ExifOrientation = _lazy_import(globals(), 'ExifOrientation', 'aspose.foundation.images.exiforientation', 'ExifOrientation')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')


def get_flip_orientation(exifOrientation: ExifOrientation) -> FlipOrientation:
    flip = FlipOrientation.None_
    if exifOrientation in (
        ExifOrientation.Mirror,
        ExifOrientation.MirrorHorizontalAndRotate90,
        ExifOrientation.MirrorHorizontalAndRotate270,
    ):
        flip = FlipOrientation.Vertical
    elif exifOrientation == ExifOrientation.MirrorHorizontal:
        flip = FlipOrientation.Horizontal

    return flip


def get_rotation_angle(exifOrientation: ExifOrientation) -> float:
    rotation_ang = 0.0
    if exifOrientation in (
        ExifOrientation.Rotate270,
        ExifOrientation.MirrorHorizontalAndRotate90,
    ):
        rotation_ang = 270.0
    elif exifOrientation in (
        ExifOrientation.Rotate90,
        ExifOrientation.MirrorHorizontalAndRotate270,
    ):
        rotation_ang = 90.0
    elif exifOrientation == ExifOrientation.Rotate:
        rotation_ang = 180.0

    return rotation_ang
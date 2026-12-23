from __future__ import annotations

import copy

from aspose.foundation.base import imageconstants
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.htmlmetafileformat import HtmlMetafileFormat
    from aspose.words_foss.model.saving.iimagesavingcallback import IImageSavingCallback
else:
    HtmlMetafileFormat = _lazy_import(globals(), 'HtmlMetafileFormat', 'aspose.words_foss.model.saving.htmlmetafileformat', 'HtmlMetafileFormat')


def _cast_int32(value: float) -> int:
    if value != value:
        return 0
    if value >= 2147483647:
        return 2147483647
    if value <= -2147483648:
        return -2147483648
    return int(value)


class SaveImageOptions:
    DefaultResolution: int = _cast_int32(imageconstants.StandardResolution)

    def __init__(self) -> None:
        self.MetafileFormat: HtmlMetafileFormat = HtmlMetafileFormat(0)
        self.ScaleImageToShapeSize: bool = False
        self.Resolution: int = SaveImageOptions.DefaultResolution
        self.ToBase64: bool = False
        self.ImageSavingCallback: IImageSavingCallback = None
        self.Scale: float = 1.0
        self.UseAntiAliasing: bool = False
        self.ShapesAsSvg: bool = False

    def clone(self) -> SaveImageOptions:
        return copy.copy(self)
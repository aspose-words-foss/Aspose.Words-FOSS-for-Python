from __future__ import annotations

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.saving import enumconverter
    from aspose.foundation.fonts.truetype.fontfstype import FontFsType
    from aspose.words_foss.model.fonts.fontembeddingusagepermissions import FontEmbeddingUsagePermissions
else:
    enumconverter = _lazy_import(globals(), 'enumconverter', 'aspose.words_foss.model.saving', 'enumconverter')


class FontEmbeddingLicensingRights:
    def __init__(self, embeddingUsagePermissions: FontEmbeddingUsagePermissions, noSubsetting: bool, bitmapEmbeddingOnly: bool) -> None:
        self.__embedding_usage_permissions = embeddingUsagePermissions
        self.__no_subsetting = noSubsetting
        self.__bitmap_embedding_only = bitmapEmbeddingOnly

    @property
    def embedding_usage_permissions(self) -> FontEmbeddingUsagePermissions:
        return self.__embedding_usage_permissions

    @property
    def no_subsetting(self) -> bool:
        return self.__no_subsetting

    @property
    def bitmap_embedding_only(self) -> bool:
        return self.__bitmap_embedding_only

    @staticmethod
    def from_fs_type(fsType: FontFsType) -> FontEmbeddingLicensingRights:
        return FontEmbeddingLicensingRights(
            enumconverter.font_embedding_usage_permissions_from_core(fsType.permissions),
            fsType.no_subsetting,
            fsType.bitmap_embedding_only)


from inspect import getattr_static as _static

FontEmbeddingLicensingRights.__init__ = _api.keywords(_static(FontEmbeddingLicensingRights, '__init__'), False, [['embeddingUsagePermissions', 'noSubsetting', 'bitmapEmbeddingOnly']])

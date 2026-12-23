from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts.truetype.fontfstypepermissions import FontFsTypePermissions
    from aspose.words_foss.model.fonts.fontembeddingusagepermissions import FontEmbeddingUsagePermissions
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    FontFsTypePermissions = _lazy_import(globals(), 'FontFsTypePermissions', 'aspose.foundation.fonts.truetype.fontfstypepermissions', 'FontFsTypePermissions')
    FontEmbeddingUsagePermissions = _lazy_import(globals(), 'FontEmbeddingUsagePermissions', 'aspose.words_foss.model.fonts.fontembeddingusagepermissions', 'FontEmbeddingUsagePermissions')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


def font_embedding_usage_permissions_from_core(value: FontFsTypePermissions) -> FontEmbeddingUsagePermissions:
    if value == FontFsTypePermissions.Editable:
        return FontEmbeddingUsagePermissions.Editable
    if value == FontFsTypePermissions.Installable:
        return FontEmbeddingUsagePermissions.Installable
    if value == FontFsTypePermissions.RestrictedLicense:
        return FontEmbeddingUsagePermissions.RestrictedLicense
    if value == FontFsTypePermissions.PrintAndPreview:
        return FontEmbeddingUsagePermissions.PrintAndPreview
    raise ArgumentOutOfRangeException("value")
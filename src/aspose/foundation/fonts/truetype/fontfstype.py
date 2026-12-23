from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts.truetype import fontfstypepermissions
    from aspose.foundation.fonts.truetype.fontfstypepermissions import FontFsTypePermissions
else:
    fontfstypepermissions = _lazy_import(globals(), 'fontfstypepermissions', 'aspose.foundation.fonts.truetype', 'fontfstypepermissions')


class FontFsType:
    __restricted_license_mask: int = 0x0002
    __preview_and_print_mask: int = 0x0004
    __editable_embedding_mask: int = 0x0008
    __no_subsetting_mask: int = 0x0100
    __bitmap_embedding_only_mask: int = 0x0200

    def __init__(self, value: int) -> None:
        self.__value = value
        self.__permissions = FontFsType.parse_permissions(value)
        self.__no_subsetting = (value & FontFsType.__no_subsetting_mask) != 0
        self.__bitmap_embedding_only = (value & FontFsType.__bitmap_embedding_only_mask) != 0

    @property
    def bitmap_embedding_only(self) -> bool:
        return self.__bitmap_embedding_only

    @property
    def no_subsetting(self) -> bool:
        return self.__no_subsetting

    @staticmethod
    def parse_permissions(fsType: int) -> FontFsTypePermissions:
        # Quote from spec:
        # this version of the OS/2 table makes bits 0 - 3 a set of exclusive bits.
        # in the event that more than one of bits 0 to 3 are set in a given font, then the least-restrictive
        # permission indicated take precedence.
        if (fsType & FontFsType.__editable_embedding_mask) != 0:
            return fontfstypepermissions.FontFsTypePermissions.Editable
        if (fsType & FontFsType.__preview_and_print_mask) != 0:
            return fontfstypepermissions.FontFsTypePermissions.PrintAndPreview
        if (fsType & FontFsType.__restricted_license_mask) != 0:
            return fontfstypepermissions.FontFsTypePermissions.RestrictedLicense
        return fontfstypepermissions.FontFsTypePermissions.Installable

    @property
    def permissions(self) -> FontFsTypePermissions:
        return self.__permissions

    @property
    def value(self) -> int:
        return self.__value
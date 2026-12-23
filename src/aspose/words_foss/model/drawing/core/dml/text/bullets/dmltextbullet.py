from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblip import DmlBlip
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullettype import DmlTextBulletType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DmlTextBulletType = _lazy_import(globals(), 'DmlTextBulletType', 'aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullettype', 'DmlTextBulletType')


class DmlTextBullet:
    def __init__(self) -> None:
        self.__bullet_type: DmlTextBulletType = DmlTextBulletType.None_
        self.__picture_bullet: DmlBlip = None
        self.__bullet_char: str = None
        self.__start_at: int = 1

    @property
    def bullet_char(self) -> str:
        return self.__bullet_char

    @bullet_char.setter
    def bullet_char(self, value: str) -> None:
        if not stringutil.has_chars(value):
            return

        self.__bullet_char = value
        self.__bullet_type = DmlTextBulletType.Char

    @property
    def bullet_type(self) -> DmlTextBulletType:
        return self.__bullet_type

    @bullet_type.setter
    def bullet_type(self, value: DmlTextBulletType) -> None:
        self.__bullet_type = value

    def clone(self) -> DmlTextBullet:
        lhs: DmlTextBullet = copy.copy(self)

        if self.__picture_bullet is not None:
            lhs.__picture_bullet = self.__picture_bullet.clone()

        return lhs

    @property
    def has_bullet(self) -> bool:
        return self.__bullet_type != DmlTextBulletType.None_

    @property
    def is_auto_num_bullet(self) -> bool:
        return self.has_bullet and not self.is_picture_bullet and not self.is_char_bullet

    @property
    def is_char_bullet(self) -> bool:
        return self.__bullet_type == DmlTextBulletType.Char

    @property
    def is_picture_bullet(self) -> bool:
        return self.__bullet_type == DmlTextBulletType.Picture

    @property
    def picture_bullet(self) -> DmlBlip:
        return self.__picture_bullet

    @picture_bullet.setter
    def picture_bullet(self, value: DmlBlip) -> None:
        if value is None:
            return

        self.__picture_bullet = value
        self.__bullet_type = DmlTextBulletType.Picture

    @property
    def start_at(self) -> int:
        return self.__start_at

    @start_at.setter
    def start_at(self, value: int) -> None:
        self.__start_at = value
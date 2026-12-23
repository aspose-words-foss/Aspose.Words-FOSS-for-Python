from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.rw.html.reader.modellist.ihtmlmodellistlevelpropertyvalue import IHtmlModelListLevelPropertyValue

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistlevel import HtmlModelListLevel


class HtmlPictureBulletIdPropertyValue(IHtmlModelListLevelPropertyValue):

    def __init__(self, pictureBulletId: int) -> None:

        self.__picture_bullet_id: int = pictureBulletId

    def can_modify_list_level(self, modelListLevel: HtmlModelListLevel) -> bool:
        return (not modelListLevel.is_picture_bullet_id_set) or (
            self.__picture_bullet_id == modelListLevel.picture_bullet_id
        )

    def modify_list_level(self, modelListLevel: HtmlModelListLevel) -> None:
        if not modelListLevel.is_picture_bullet_id_set:
            modelListLevel.picture_bullet_id = self.__picture_bullet_id
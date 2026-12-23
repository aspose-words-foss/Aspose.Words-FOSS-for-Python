from __future__ import annotations
from aspose.words_foss.rw.html.reader.htmllistitembase import HtmlListItemBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.htmllistlevelid import HtmlListLevelId
    from aspose.words_foss.rw.html.reader.htmlmarkertype import HtmlMarkerType
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellist import HtmlModelList
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistleveltype import HtmlModelListLevelType
else:
    HtmlMarkerType = _lazy_import(globals(), 'HtmlMarkerType', 'aspose.words_foss.rw.html.reader.htmlmarkertype', 'HtmlMarkerType')
    HtmlModelListLevelType = _lazy_import(globals(), 'HtmlModelListLevelType', 'aspose.words_foss.rw.html.reader.modellist.htmlmodellistleveltype', 'HtmlModelListLevelType')


class HtmlPictureBulletListItem(HtmlListItemBase):
    def __init__(self, listLevelId: HtmlListLevelId, pictureBulletId: int, pictureBulletSize: int) -> None:
        super().__init__(listLevelId, HtmlMarkerType.Html, "")

        self.set_list_level_type(HtmlModelListLevelType.PictureBullet)
        self.set_picture_bullet_id(pictureBulletId)

        self.__picture_bullet_size: int = pictureBulletSize

    def post_modify_list(self, modelList: HtmlModelList) -> None:
        modelListLevel = modelList.get_list_level(self.list_level_id.list_level_number)
        modelListLevel.list_level.run_pr.size = self.__picture_bullet_size
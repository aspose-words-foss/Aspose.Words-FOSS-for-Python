from __future__ import annotations
import os

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.objtointdictionary import ObjToIntDictionary
    from aspose.words_foss.rw.htmlcommon.htmlresourceloader import HtmlResourceLoader
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    ObjToIntDictionary = _lazy_import(globals(), 'ObjToIntDictionary', 'aspose.foundation.collections.auto.objtointdictionary', 'ObjToIntDictionary')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class HtmlPictureBulletLoader:

    def __init__(self, document: Document, resourceLoader: HtmlResourceLoader, baseUri: str) -> None:

        self.__document: Document = document
        self.__resource_loader: HtmlResourceLoader = resourceLoader
        self.__base_uri: str = baseUri
        self.__picture_bullet_ids: ObjToIntDictionary[str] = ObjToIntDictionary()

    def get_picture_bullet_id(self, pictureBulletUri: str) -> int:
        if self.__picture_bullet_ids.contains_key(pictureBulletUri):
            return self.__picture_bullet_ids[pictureBulletUri]
        else:
            image_bytes = self.__resource_loader.load_image(self.__base_uri, pictureBulletUri, False)
            if image_bytes is not None:
                picture_bullet = Shape(self.__document, ShapeType.Image)
                picture_bullet.image_data.image_bytes = image_bytes
                picture_bullet.wrap_type = WrapType.Inline

                file_name = os.path.basename(pictureBulletUri)
                dot_index = file_name.rfind(".")
                picture_bullet.title = file_name[:dot_index] if dot_index >= 0 else file_name

                new_picture_bullet_id = self.__document.lists.add_picture_bullet(picture_bullet)
                self.__picture_bullet_ids.add(pictureBulletUri, new_picture_bullet_id)

                image_size = picture_bullet.image_data.image_size
                picture_bullet.set_size_safe(image_size.width_points, image_size.height_points)

                return new_picture_bullet_id

        return -1
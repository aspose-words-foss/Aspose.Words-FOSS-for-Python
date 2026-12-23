from __future__ import annotations
from aspose.words_foss.model.drawing.core.shapeattr import FillImageBytes, ImageBytes, LineImageBytes
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.byteshashtoobjdictionary import BytesHashToObjDictionary
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.crypto import hashutil
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    BytesHashToObjDictionary = _lazy_import(globals(), 'BytesHashToObjDictionary', 'aspose.foundation.collections.auto.byteshashtoobjdictionary', 'BytesHashToObjDictionary')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')


class ShapeImageOptimizer:
    def __init__(self) -> None:
        self.__image_bytes_set: HashSetGeneric[list[int]] = HashSetGeneric()
        self.__image_guid_table: BytesHashToObjDictionary[list[int]] = BytesHashToObjDictionary()

    def remove_image_duplication(self, shape: ShapeBase) -> None:
        self.remove_image_duplication_core(shape, ImageBytes)
        self.remove_image_duplication_core(shape, FillImageBytes)
        self.remove_image_duplication_core(shape, LineImageBytes)

    def remove_image_duplication_core(self, shape: ShapeBase, imageBytesAttr: int) -> None:
        image_bytes = shape.shape_pr.get_direct_attr(imageBytesAttr)
        if image_bytes is None:
            return

        # If new image bytes encountered.
        if not self.__image_bytes_set.contains(image_bytes):
            image_guid = hashutil.get_sha_512_hash(image_bytes)
            cached_bytes = self.__image_guid_table[image_guid]

            if cached_bytes is not None:
                # It is a duplicate image, change it to the first encountered image bytes with this GUID.
                shape.shape_pr.set_attr(imageBytesAttr, cached_bytes)
            else:
                self.__image_bytes_set.add(image_bytes)
                self.__image_guid_table[image_guid] = image_bytes
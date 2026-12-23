from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.formatting.ishapeattrsource import IShapeAttrSource
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')


class Locks:
    def __init__(self, parent: IShapeAttrSource) -> None:
        self.__parent: IShapeAttrSource = parent

    @property
    def adjust_handles_locked(self) -> bool:
        return bool(self.fetch_attr(shapeattr.LockAdjustHandles))

    @adjust_handles_locked.setter
    def adjust_handles_locked(self, value: bool) -> None:
        self.set_attr(shapeattr.LockAdjustHandles, value)

    @property
    def aspect_ratio_locked(self) -> bool:
        return bool(self.fetch_attr(shapeattr.LockAspectRatio))

    @aspect_ratio_locked.setter
    def aspect_ratio_locked(self, value: bool) -> None:
        self.set_attr(shapeattr.LockAspectRatio, value)

    @property
    def cropping_locked(self) -> bool:
        return bool(self.fetch_attr(shapeattr.LockCropping))

    @cropping_locked.setter
    def cropping_locked(self, value: bool) -> None:
        self.set_attr(shapeattr.LockCropping, value)

    def fetch_attr(self, key: int) -> object:
        return self.__parent.fetch_shape_attr(key)

    @property
    def grouping_locked(self) -> bool:
        return bool(self.fetch_attr(shapeattr.LockAgainstGrouping))

    @grouping_locked.setter
    def grouping_locked(self, value: bool) -> None:
        self.set_attr(shapeattr.LockAgainstGrouping, value)

    @property
    def position_locked(self) -> bool:
        return bool(self.fetch_attr(shapeattr.LockPosition))

    @position_locked.setter
    def position_locked(self, value: bool) -> None:
        self.set_attr(shapeattr.LockPosition, value)

    @property
    def rotation_locked(self) -> bool:
        return bool(self.fetch_attr(shapeattr.LockRotation))

    @rotation_locked.setter
    def rotation_locked(self, value: bool) -> None:
        self.set_attr(shapeattr.LockRotation, value)

    @property
    def selection_locked(self) -> bool:
        return bool(self.fetch_attr(shapeattr.LockAgainstSelect))

    @selection_locked.setter
    def selection_locked(self, value: bool) -> None:
        self.set_attr(shapeattr.LockAgainstSelect, value)

    def set_attr(self, key: int, value: object) -> None:
        self.__parent.set_shape_attr(key, value)

    @property
    def shape_type_locked(self) -> bool:
        return bool(self.fetch_attr(shapeattr.LockShapeType))

    @shape_type_locked.setter
    def shape_type_locked(self, value: bool) -> None:
        self.set_attr(shapeattr.LockShapeType, value)

    @property
    def text_locked(self) -> bool:
        return bool(self.fetch_attr(shapeattr.LockText))

    @text_locked.setter
    def text_locked(self, value: bool) -> None:
        self.set_attr(shapeattr.LockText, value)

    @property
    def vertices_locked(self) -> bool:
        return bool(self.fetch_attr(shapeattr.LockVertices))

    @vertices_locked.setter
    def vertices_locked(self, value: bool) -> None:
        self.set_attr(shapeattr.LockVertices, value)
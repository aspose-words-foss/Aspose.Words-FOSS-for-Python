from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')


class VmlLockWriter:
    def __init__(self, builder: NrxXmlBuilder) -> None:
        self.__builder: NrxXmlBuilder = builder
        self.__attr_count: int = 0
        self.__lock_aspect_ratio: str = None
        self.__lock_vertices: str = None
        self.__lock_text: str = None
        self.__lock_shape_type: str = None

    def add_attribute(self, key: int, value: object) -> None:
        if key == shapeattr.LockAspectRatio:
            self.__lock_aspect_ratio = vmlutil.bool_to_vml(value)
            self.__attr_count += 1
        elif key == shapeattr.LockShapeType:
            if value:
                self.__lock_shape_type = vmlutil.bool_to_vml(value, False)
                self.__attr_count += 1
        elif key == shapeattr.LockText:
            if value:
                self.__lock_text = vmlutil.bool_to_vml(value, False)
                self.__attr_count += 1
        elif key == shapeattr.LockVertices:
            if value:
                self.__lock_vertices = vmlutil.bool_to_vml(value, False)
                self.__attr_count += 1
        # LockAdjustHandles, LockAgainstGrouping, LockAgainstSelect,
        # LockCropping, LockPosition, LockRotation and any other key are ignored.

    def write(self) -> None:
        if self.__attr_count <= 0:
            return

        self.__builder.start_element("o:lock")

        self.__builder.write_attribute("v:ext", "edit")
        self.__builder.write_attribute("aspectratio", self.__lock_aspect_ratio)
        self.__builder.write_attribute("verticies", self.__lock_vertices)
        self.__builder.write_attribute("text", self.__lock_text)
        self.__builder.write_attribute("shapetype", self.__lock_shape_type)

        self.__builder.end_element()  # o:lock